"""Phase 3 core (PLAN Section 6: bisection in M1; T_RH,min for supersymmetric two-heavy-neutrino rows).

Reuses the phase-2 machinery exactly: pipeline/phase2/spec.py (Yukawa builder, ratio grid, perturbativity on
Y/sin b), pipeline/phase2/run_phase2.py (success rules, ordering verdicts) and the atlas MSSM solver
pipeline/atlas/solvers/mssm_dme.py through atlas.run.eta_mssm.

Per-solve cache: every solve is appended as one JSON line to results/phase3/cache/<row>/solves_<pid>.jsonl
(key: tan b, log10 ratio, log10 M1, z_RH). On restart all lines are read back, so a restart loses at most the
solve that was running.

T_RH (A5 note Section 5.2, /home/claude/a5new/susy_dme/trh.py): instant reheating at T_RH, zero heavy-(s)neutrino
abundance and zero asymmetry at z_RH = M1/T_RH. For given (ratio, M1), eta_B(z_RH) falls as z_RH grows; z_RH with
eta_B = target is found by A5's ladder (z = 0.1, 0.3, 1, 2, 4, 8, 16) and brentq in ln z (xtol 0.03), then
T_RH = M1/z_RH. One extension: the ladder continues to 32 and 64 where A5's stopped at 16 (A5 returned "none" there;
no A5 point reached it). The eta at z = 1e-3 (the solver default) is the phase-2 value where the point is on the
phase-2 grid.
"""
import glob
import json
import os
import signal
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
REPO = os.path.dirname(PIPE)
P2 = os.path.join(PIPE, 'phase2')
if P2 not in sys.path:
    sys.path.insert(0, P2)
import run_phase2 as P2R  # noqa: E402  (sets sys.path for ULYSSES and the pipeline)
import spec  # noqa: E402
import numpy as np  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

TARGET = spec.TARGET            # 6.1e-10 (PLAN Section 6)
RES = 0.05                      # bisection resolution in log10 M1
Z0 = 1e-3                       # solver default z_min (= phase-2 runs)
LADDER = [0.1, 0.3, 1, 2, 4, 8, 16, 32, 64]
POINT_TIMEOUT = P2R.POINT_TIMEOUT
OUT = os.path.join(REPO, 'results', 'phase3')
CACHE = os.path.join(OUT, 'cache')
P2OUT = os.path.join(REPO, 'results', 'phase2')


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout()


def k6(v):
    return '%.6f' % round(float(v), 6)


def kz(z):
    return '%.12g' % float(z)


class Row:
    """One row: phase-2 record, phase-2 eta lookup, and the per-solve cache."""

    def __init__(self, rid):
        self.rid = rid
        self.s = spec.RowSpec(rid)
        self.p2 = json.load(open(os.path.join(P2OUT, rid + '.json')))
        self.p2eta = {}
        for c in self.p2['columns']:
            for p in c['points']:
                if p['perturbative']:
                    self.p2eta[(k6(c['lr']), k6(p['lM1']))] = (p['eta'], p['ymax'])
        self.cdir = os.path.join(CACHE, rid)
        os.makedirs(self.cdir, exist_ok=True)
        self.cache = {}
        for f in glob.glob(os.path.join(self.cdir, 'solves_*.jsonl')):
            for line in open(f):
                try:
                    r = json.loads(line)
                except ValueError:
                    continue            # truncated last line after a kill
                self.cache[(k6(r['tb']), k6(r['lr']), k6(r['lm']), kz(r['z']))] = r
        self._fh = None
        self.nsolve = 0
        self.cpu = 0.0

    def _write(self, rec):
        if self._fh is None:
            self._fh = open(os.path.join(self.cdir, 'solves_%d.jsonl' % os.getpid()), 'a')
        self._fh.write(json.dumps(rec) + '\n'); self._fh.flush(); os.fsync(self._fh.fileno())

    def perturbative(self, h, tb):
        y = float(np.abs(h).max()) / np.sin(np.arctan(tb))
        return bool(y <= 1.0), y

    def eta(self, lr, lm, z=Z0, tb=None):
        """eta_B (None = failed solve) and perturbativity at (log ratio, log M1, z_RH, tan b)."""
        tb = self.s.tanb if tb is None else float(tb)
        if z == Z0 and tb == self.s.tanb and (k6(lr), k6(lm)) in self.p2eta:
            e, y = self.p2eta[(k6(lr), k6(lm))]
            return e, True, y, 'phase2'
        key = (k6(tb), k6(lr), k6(lm), kz(z))
        if key in self.cache:
            r = self.cache[key]
            return r['eta'], r['pert'], r['ymax'], 'cache'
        h, M, names = self.s.yukawa(lr, lm)
        ok, y = self.perturbative(h, tb)
        rec = dict(tb=tb, lr=lr, lm=lm, z=z, pert=ok, ymax=y, eta=None, sec=0.0)
        if ok:
            from atlas.run import eta_mssm
            t = time.time()
            signal.signal(signal.SIGALRM, _alarm)
            signal.alarm(POINT_TIMEOUT)
            try:
                e = eta_mssm(h, M, init=0, tanb=tb, zmin=z)
                rec['eta'] = float(e) if np.isfinite(e) else None
                if not np.isfinite(e):
                    rec['error'] = 'non-finite eta'
            except _Timeout:
                rec['error'] = 'timeout after %d s' % POINT_TIMEOUT
            except Exception as ex:
                rec['error'] = repr(ex)[:300]
            finally:
                signal.alarm(0)
            rec['sec'] = time.time() - t
            self.nsolve += 1; self.cpu += rec['sec']
        self._write(rec)
        self.cache[key] = rec
        return rec['eta'], ok, y, 'solved'

    # ------------------------------------------------------------------ T_RH
    def zfor(self, lr, lm, tb=None, target=TARGET):
        """z_RH with eta_B(z_RH) = target (A5 trh.zfor, ladder extended to 64). Returns (z or None, note)."""
        e0, ok, y, _ = self.eta(lr, lm, Z0, tb)
        if not ok:
            return None, 'non-perturbative'
        if e0 is None:
            return None, 'failed solve at z = 1e-3'
        if e0 < target:
            return None, 'eta(z=1e-3) < target'
        hi = np.log(Z0)
        lz = None
        for z in LADDER:
            e, _, _, _ = self.eta(lr, lm, z, tb)
            if e is None or e < target:
                lz = np.log(z); break
            hi = np.log(z)
        if lz is None:
            return None, 'eta >= target up to z_RH = %g' % LADDER[-1]
        f = lambda l: np.log(max(self.eta(lr, lm, float(np.exp(l)), tb)[0] or 1e-30, 1e-30) / target)
        return float(np.exp(brentq(f, hi, lz, xtol=0.03))), 'ok'

    def trh(self, lr, lm, tb=None, target=TARGET):
        z, note = self.zfor(lr, lm, tb, target)
        return dict(lr=lr, lM1=lm, tb=self.s.tanb if tb is None else tb, z_RH=z,
                    T_RH=(10 ** lm / z) if z else None, note=note)
