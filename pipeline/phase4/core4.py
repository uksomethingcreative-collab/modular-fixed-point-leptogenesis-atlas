"""Phase 4 core (PLAN Section 7: labels; how systematics are run).

Reuses the phase-2/3 machinery exactly: pipeline/phase2/spec.py (Yukawa builder h = i Yhat diag(M)^(1/2)/174, ratio
grid, M1 grid and cap), the success target 6.1e-10, perturbativity on |Y|/sin b <= 1 (referee ruling (e)), the atlas
MSSM solver pipeline/atlas/solvers/mssm_dme.py through atlas.run.eta_mssm, and the T_RH method of
pipeline/phase3/core.py (A5 note Section 5.2: ladder z = 0.1 ... 64, brentq in ln z, xtol 0.03).

Systematics (each a tag; solver arguments in SYST):
  primary      the phase-3 settings (used for the T_RH baseline at the benchmark T_RH ratio; reads the phase-2 eta and
               the phase-3 solve cache read-only)
  thermal      thermal initial abundance of N and N~ (mssm_dme init=1; at z_RH for T_RH)
  boltzmann    A5's patched ULYSSES 2BE2F/2BE3F for the MSSM, /home/claude/a5new/susy/susy_uls.py (A5 note Section 5),
               with A5's ULYSSES 3.0.2 2BE2F eps_ee fix (a5new/code/uls_fix.py); 2BE2F above (1+tan^2 b) 1e9 GeV,
               2BE3F below, exactly as susy_uls.run. For T_RH the same call with ULYSSES's own zmin = z_RH (run_be).
  tb2, tb30    tan b = 2 and 30 (solver tanb; perturbativity |Y|/sin b at that tan b)
  deco03, deco3  flavour decoherence rates (tau and mu) x 0.3 and x 3: mssm_dme gfac = 8e-3 x 0.3, x 3 (A5's
               mechanism: check/dme_check scales gfac_tau, gfac_mu; mssm_dme has one gfac for both)
  wash43, wash4  sneutrino-era washout factor 4/3 and 4 instead of 2: mssm_dme wfac = 2/3 and 2 (A5's
               susy_dme/wfac_check.py)
  fit:<name>   fit-region point <name> of models/fit.json (s12_min, s12_max, d_min, d_max, lhs00..lhs15); Yhat rebuilt
               from its parameters with pipeline/fit/rowmodels.RowModel.build (checked equal to the stored Yhat)

Per-solve cache: one JSON line per solve in results/phase4/cache/<row>/solves_<pid>.jsonl, key (tag, tan b, log10
ratio, log10 M1, z). Read back on restart (a truncated last line is ignored).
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
P3 = os.path.join(PIPE, 'phase3')
if P3 not in sys.path:
    sys.path.insert(0, P3)
import core as C3  # noqa: E402  (imports phase-2 modules; sets sys.path for ULYSSES and the pipeline)
from core import P2R, spec, np, brentq, TARGET, RES, Z0, LADDER, k6, kz  # noqa: E402
FITDIR = os.path.join(PIPE, 'fit')
if FITDIR not in sys.path:
    sys.path.insert(0, FITDIR)

A5 = '/home/claude/a5new'
BE_FILE = os.path.join(A5, 'susy', 'susy_uls.py')
OUT = os.path.join(REPO, 'results', 'phase4')
CACHE = os.path.join(OUT, 'cache')
P3OUT = os.path.join(REPO, 'results', 'phase3')
FIT = json.load(open(os.path.join(REPO, 'models', 'fit.json')))['rows']
POINT_TIMEOUT = P2R.POINT_TIMEOUT
GFAC0 = 8e-3

SYST = {
    'primary': {},
    'thermal': dict(init=1),
    'boltzmann': dict(be=True),
    'tb2': dict(tanb=2.0),
    'tb30': dict(tanb=30.0),
    'deco03': dict(gfac=GFAC0 * 0.3),
    'deco3': dict(gfac=GFAC0 * 3.0),
    'wash43': dict(wfac=2.0 / 3.0),
    'wash4': dict(wfac=2.0),
}
SYST_LABEL = {
    'thermal': 'treatment', 'boltzmann': 'treatment', 'tb2': 'tan b', 'tb30': 'tan b',
    'deco03': 'decoherence', 'deco3': 'decoherence', 'wash43': 'washout', 'wash4': 'washout',
}
FIT_POINTS = ['s12_min', 's12_max', 'd_min', 'd_max'] + ['lhs%02d' % i for i in range(16)]


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout()


def run_be(h, M, tanb, zmin=Z0, init=0):
    """A5 susy_uls.run (MSSM, model chosen by M1 as there), with ULYSSES's zmin and initial abundance passed through.
    Identical to susy_uls.run(h, M1, M2, susy=True, tanb=tanb) when zmin = 1e-3 and init = 0 (checked in precheck)."""
    if os.path.join(A5, 'susy') not in sys.path:
        sys.path.insert(0, os.path.join(A5, 'susy'))
    import susy_uls as SU
    import ulysses
    M1, M2 = M[0], M[1]
    sb = np.sin(np.arctan(tanb))
    model = '2BE2F' if M1 > (1 + tanb ** 2) * 1e9 else '2BE3F'
    kw = dict(which_param='manual', vev=174.0 * sb, mstar=0.5 * 1e-12 * (1.58 / 1.08) * sb ** 2, gstar=228.75,
              normfact=0.013 * ((8 / 23) / (28 / 79)) * (106.75 / 228.75) * 2, zmin=zmin)
    u = SU.patch(ulysses.selectModel(model, **kw), True)
    u.initial_abundance = init
    hh = h / sb
    p = {'m': -30, 'M1': np.log10(M1), 'M2': np.log10(M2), 'M3': 18.5}
    for i in range(3):
        for j in range(3):
            p['Y%d%d_mag' % (i + 1, j + 1)] = abs(hh[i, j]); p['Y%d%d_phs' % (i + 1, j + 1)] = np.angle(hh[i, j])
    u.setParams(p)
    return float(np.real(u.EtaB)), model


class Row4:
    """One row: benchmark spec, fit-point Yhat, phase-2/3 primary values (read-only), and the phase-4 solve cache."""

    def __init__(self, rid):
        self.rid = rid
        self.s = spec.RowSpec(rid)
        self.tanb = self.s.tanb
        self.p3 = json.load(open(os.path.join(P3OUT, rid + '.json')))
        self._yhat = {}
        # primary values: phase-2 eta (z = 1e-3, row tan b) and phase-3 solve cache (read-only)
        self.prim = {}
        p2 = json.load(open(os.path.join(C3.P2OUT, rid + '.json')))
        for c in p2['columns']:
            for p in c['points']:
                if p['perturbative']:
                    self.prim[(k6(self.tanb), k6(c['lr']), k6(p['lM1']), kz(Z0))] = dict(eta=p['eta'], pert=True, ymax=p['ymax'])
        for f in glob.glob(os.path.join(C3.CACHE, rid, 'solves_*.jsonl')):
            for line in open(f):
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                self.prim.setdefault((k6(r['tb']), k6(r['lr']), k6(r['lm']), kz(r['z'])), r)
        self.cdir = os.path.join(CACHE, rid)
        os.makedirs(self.cdir, exist_ok=True)
        self.cache = {}
        for f in glob.glob(os.path.join(self.cdir, 'solves_*.jsonl')):
            for line in open(f):
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                self.cache[(r['tag'], k6(r['tb']), k6(r['lr']), k6(r['lm']), kz(r['z']))] = r
        self._fh = None
        self.nsolve = 0
        self.cpu = 0.0

    # ------------------------------------------------------------------ inputs
    def yhat(self, tag):
        """Yhat (sqrt(GeV), columns = named states) for a tag: benchmark, or the rebuilt fit-region point."""
        if not tag.startswith('fit:'):
            return self.s.yhat_named
        if tag not in self._yhat:
            from rowmodels import RowModel, _uc
            name = tag[4:]
            f = FIT[self.rid]
            p = f['extreme_points'][name] if not name.startswith('lhs') else f['lhs'][int(name[3:])]
            Y, _ = RowModel(self.rid).build(p['params'])
            stored = _uc(p['yhat_sqrt_meV'])
            dev = float(np.abs(Y - stored).max() / np.abs(stored).max())
            if dev > 1e-9:
                raise RuntimeError('%s %s: rebuilt Yhat differs from fit.json by %g' % (self.rid, name, dev))
            self._yhat[tag] = np.asarray(Y, complex) * 1e-6
        return self._yhat[tag]

    def yukawa(self, tag, lr, lm):
        """spec.RowSpec.yukawa with the tag's Yhat (free-ratio rows; Yhat independent of the ratio)."""
        assert self.s.kind == 'free', self.rid
        M1 = 10 ** lm
        x = 10 ** lr
        Mn = np.array([M1, M1 * x]) if x > 1 else np.array([M1 / x, M1])
        idx = np.argsort(Mn)
        Ms = Mn[idx]
        Y = self.yhat(tag)[:, idx] @ np.diag(np.sqrt(Ms)) / spec.V
        h = np.zeros((3, 3), complex); h[:, :2] = 1j * Y
        return h, tuple(float(m) for m in Ms)

    def tb_of(self, tag):
        return float(SYST.get(tag, {}).get('tanb', self.tanb))

    def _write(self, rec):
        if self._fh is None:
            self._fh = open(os.path.join(self.cdir, 'solves_%d.jsonl' % os.getpid()), 'a')
        self._fh.write(json.dumps(rec) + '\n'); self._fh.flush(); os.fsync(self._fh.fileno())

    # ------------------------------------------------------------------ eta
    def eta(self, tag, lr, lm, z=Z0):
        """(eta_B or None for a failed solve, perturbative, |Y|max/sin b, source)."""
        tb = self.tb_of(tag)
        lr = round(float(lr), 6); lm = round(float(lm), 6)
        if tag == 'primary':
            r = self.prim.get((k6(tb), k6(lr), k6(lm), kz(z)))
            if r is not None:
                return r['eta'], r['pert'], r['ymax'], 'phase2/3'
        key = (tag, k6(tb), k6(lr), k6(lm), kz(z))
        if key in self.cache:
            r = self.cache[key]
            return r['eta'], r['pert'], r['ymax'], 'cache'
        sy = SYST['primary'] if tag.startswith('fit:') else SYST[tag]
        h, M = self.yukawa(tag, lr, lm)
        y = float(np.abs(h).max()) / np.sin(np.arctan(tb))
        ok = bool(y <= 1.0)
        rec = dict(tag=tag, tb=tb, lr=lr, lm=lm, z=z, pert=ok, ymax=y, eta=None, sec=0.0)
        if ok:
            t = time.time()
            signal.signal(signal.SIGALRM, _alarm)
            signal.alarm(POINT_TIMEOUT)
            try:
                if sy.get('be'):
                    e, model = run_be(h, M, tb, zmin=z)
                    rec['model'] = model
                else:
                    from atlas.run import eta_mssm
                    kw = {k: v for k, v in sy.items() if k in ('wfac', 'gfac')}
                    init = sy.get('init', 0)
                    e = eta_mssm(h, M, init=init, tanb=tb, zmin=z, **kw)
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

    # ------------------------------------------------------------------ T_RH (phase-3 method, per tag)
    def zfor(self, tag, lr, lm, target=TARGET):
        e0, ok, y, _ = self.eta(tag, lr, lm, Z0)
        if not ok:
            return None, 'non-perturbative'
        if e0 is None:
            return None, 'failed solve at z = 1e-3'
        if e0 < target:
            return None, 'eta(z=1e-3) < target'
        hi = np.log(Z0)
        lz = None
        for z in LADDER:
            e, _, _, _ = self.eta(tag, lr, lm, z)
            if e is None or e < target:
                lz = np.log(z); break
            hi = np.log(z)
        if lz is None:
            return None, 'eta >= target up to z_RH = %g' % LADDER[-1]
        f = lambda l: np.log(max(self.eta(tag, lr, lm, float(np.exp(l)))[0] or 1e-30, 1e-30) / target)
        return float(np.exp(brentq(f, hi, lz, xtol=0.03))), 'ok'

    def trh(self, tag, lr, lm):
        lm = round(float(lm), 6)
        z, note = self.zfor(tag, lr, lm)
        return dict(lr=lr, lM1=lm, z_RH=z, T_RH=(10 ** lm / z) if z else None, note=note)
