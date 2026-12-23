"""Phase 2 (PLAN Section 6, coarse grid at the benchmark): row specifications.

For every row to run (registry: Admitted and not zero at tree level, plus the convention-ambiguous rows), this
module gives the benchmark Yhat and the scan directions:

  * benchmark Yhat: models/fit.json 'benchmark' (the paper's point, or our minimum when "re-fitted"); for the
    paper-fit rows (no re-fit, R04, R07) the registry Yhat (the paper's point);
  * free 2RHN rows: x = M_2nd/M_1st of the row's named states (heavy_names, e.g. x = M_sol/M_atm), log10 x from -3
    to 3 in steps of 0.25, excluding |x - 1| < 0.1; Yhat independent of x (Y = Yhat diag(M)^(1/2) / v);
  * R07 (2103.16311): natural-range M_sol/M_atm in [1e-3, 1e-1], Yhat independent of it;
  * R11 (1906.02208, G3): natural-range Dirac-coupling ratio g = g_A/g_B in [0.1, 10] (R10); Yhat and the heavy-mass
    ratio are rebuilt at every g from the benchmark (re-fitted) light-sector parameters, with registry.py's own
    builder (_g3_yhat). Mass ratios within |x - 1| < 0.1 are excluded.

The matrix passed to the solvers is h = i Y in the SM normalisation (v = 174 GeV), exactly as registry.yukawa.
"""
import json
import os
import numpy as np

from atlas.registry import ROWS, _g3_yhat, _uc, _c, V

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
FIT = json.load(open(os.path.join(REPO, 'models', 'fit.json')))['rows']

# PLAN Section 10 order: G7 (X-XIV), G1, G2-G6, G9-G11, G8
G7_XXIV = ['R24', 'R25', 'R26', 'R27', 'R28']
G1 = ['R01', 'R02', 'R03', 'R04', 'R05', 'R06', 'R07']
G2_G6 = ['R11', 'R14']
G9_G11 = ['R64']
G8 = ['R%02d' % i for i in range(29, 59)] + ['R59a', 'R59b'] + ['R%02d' % i for i in range(60, 64)]
# G7 I-IX (R15-R23) are registry rows to run (they are among the registry's 58), but PLAN Section 10 names only
# G7 (X-XIV) in the order, since I-IX were the gate-1 regression. They are run last, after G8.
G7_IIX = ['R%02d' % i for i in range(15, 24)]
ORDER = G7_XXIV + G1 + G2_G6 + G9_G11 + G8 + G7_IIX
GROUP = {}
for g, lst in (('G7', G7_XXIV + G7_IIX), ('G1', G1), ('G3', ['R11']), ('G5', ['R14']), ('G9', G9_G11), ('G8', G8)):
    for r in lst:
        GROUP[r] = g

TARGET = 6.1e-10
LM1_MIN = 8.0
M_CAP = 2e16
STEP = 0.25


def rows_to_run():
    out = []
    for rid in ORDER:
        r = ROWS[rid]
        assert r.run or r.d.get('run_if_ambiguous'), rid
        out.append(rid)
    extra = [k for k, r in ROWS.items() if (r.run or r.d.get('run_if_ambiguous')) and k not in out]
    assert not extra, extra
    return out


def ratio_grid(lo=-3.0, hi=3.0, step=STEP, exclude_window=True):
    n = int(round((hi - lo) / step))
    g = [round(lo + i * step, 6) for i in range(n + 1)]
    return [l for l in g if abs(10 ** l - 1) >= 0.1 or not exclude_window]


class RowSpec:
    def __init__(self, rid):
        self.rid = rid
        self.row = r = ROWS[rid]
        self.f = FIT[rid]
        self.susy = bool(r.susy)
        self.tanb = float(r.tan_beta) if r.susy else None
        self.rhn = r.rhn
        assert self.rhn == 2, 'phase-2 runner written for the 2RHN rows of this registry'
        self.solver = 'MSSM DME (mssm_dme.py, ATLAS changes 1-5), tan b = %g' % self.tanb if self.susy else 'ULYSSES 2DME'
        self.names = list(r.heavy_names)
        self.lean = bool(self.f.get('lean_mode'))
        self.lean_reasons = self.f.get('lean_reasons', [])
        self.status = r.status
        b = self.f.get('benchmark')
        if b is not None:
            self.bench_source = self.f['benchmark_is']
            self.yhat_named = _uc(b['yhat_sqrt_meV']) * 1e-6       # sqrt(GeV), columns = named states
        else:
            self.bench_source = 'paper point (paper-fit row: registry Yhat)'
            self.yhat_named = r.yhat_meV * 1e-6
        self.kind = 'free'
        self.ratio_label = 'log10(M_%s / M_%s)' % (self.names[1].replace('N_', ''), self.names[0].replace('N_', ''))
        self.ratios = ratio_grid()
        if rid == 'R07':
            self.kind = 'natural-range (Yhat independent)'
            self.ratios = ratio_grid(-3.0, -1.0)
        if r.g3 is not None:
            self.kind = 'natural-range g (Yhat rebuilt)'
            self.ratio_label = 'log10 g (g = g_A/g_B, R10)'
            self.ratios = ratio_grid(-1.0, 1.0, exclude_window=False)   # g itself; the mass-ratio exclusion is in column()
            self.g3 = dict(r.g3)
            p = b['params']
            a1, a2, th = np.radians([p['a1'], p['a2'], p['th']])
            cc = np.cos(th) * np.exp(1j * a1); ss = np.sin(th) * np.exp(1j * a2)
            Vm = np.array([[cc, np.conj(ss)], [-ss, np.conj(cc)]])
            X = Vm @ np.diag([p['mu1'] * 1e3, p['mu2'] * 1e3]) @ Vm.T
            self.g3['X'] = _c(X)                             # benchmark (re-fitted) light-sector parameters

    # ------------------------------------------------------------------
    def g3_build(self, lg):
        """R11: (Yhat sqrt(GeV) by ascending mass, relative masses ascending, which paper state is lighter)."""
        from atlas.conventions import takagi
        g = 10 ** lg
        Yh, rel = _g3_yhat(self.g3, g)
        G = np.diag([g, 1.0])
        MN = G @ np.linalg.inv(_uc(self.g3['X'])) @ G
        W, _ = takagi(MN)
        lighter = 'N_A' if abs(W[0, 0]) ** 2 >= 0.5 else 'N_B'
        return Yh * 1e-6, rel / rel.min(), lighter

    def column(self, lr):
        """Grid points of one ratio point: list of dicts (lM1, masses by name, ordering label) up to the cap."""
        if self.kind.startswith('natural-range g'):
            Yh, rel, lighter = self.g3_build(lr)
            x = float(rel[1])
            other = 'N_B' if lighter == 'N_A' else 'N_A'
            ordering = 'M_%s < M_%s' % (lighter[2:], other[2:])
            excluded = abs(x - 1) < 0.1
            span = np.log10(x)
        else:
            x = 10 ** lr
            ordering = ('M_%s < M_%s' % (self.names[0][2:], self.names[1][2:])) if x > 1 else \
                       ('M_%s < M_%s' % (self.names[1][2:], self.names[0][2:]))
            excluded = abs(x - 1) < 0.1
            span = abs(lr)
        pts = []
        if excluded:
            return ordering, x, True, pts
        k = 0
        while True:
            lm = LM1_MIN + STEP * k
            if lm + span > np.log10(M_CAP) + 1e-12:
                break
            pts.append(round(lm, 6)); k += 1
        return ordering, x, False, pts

    def yukawa(self, lr, lm1):
        """h = i Y (3 x 3, SM normalisation), sorted masses, names in mass order."""
        M1 = 10 ** lm1
        if self.kind.startswith('natural-range g'):
            Yh, rel, lighter = self.g3_build(lr)
            Ms = M1 * rel
            names = [lighter, 'N_B' if lighter == 'N_A' else 'N_A']
            Y = Yh @ np.diag(np.sqrt(Ms)) / V
        else:
            x = 10 ** lr
            Mn = np.array([M1, M1 * x]) if x > 1 else np.array([M1 / x, M1])   # masses of (names[0], names[1])
            idx = np.argsort(Mn)
            Ms = Mn[idx]
            names = [self.names[i] for i in idx]
            Y = self.yhat_named[:, idx] @ np.diag(np.sqrt(Ms)) / V
        h = np.zeros((3, 3), complex); h[:, :2] = 1j * Y
        return h, tuple(float(m) for m in Ms), tuple(names)

    def perturbative(self, h):
        """|Y_ij| <= 1 for the model's own Yukawa: Y = m_D / v_u for supersymmetric rows (PLAN Section 4, v = v_u)."""
        y = np.abs(h).max()
        if self.susy:
            y = y / np.sin(np.arctan(self.tanb))
        return bool(y <= 1.0), float(y)
