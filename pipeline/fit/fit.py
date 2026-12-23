"""PLAN Section 3 (with amendment A8): goodness of fit, fit region and JUNO cuts for every atlas row.

    python3 pipeline/fit/fit.py            # all rows -> models/fit.json, models/FIT.md
    python3 pipeline/fit/fit.py R15 R16    # selected rows (written to /tmp/fitter/partial.json only)

Per row (not paper-fit):
 1. chi^2 = sum of the NuFIT 7.0 1D profiles (nufit.py). Re-minimised over the row's own light-neutrino parameters from
    the paper's admitted benchmark (Nelder-Mead, Powell, Nelder-Mead; then 8 seeded restarts from small perturbations of
    the incumbent, the best kept). Benchmark = paper point if chi^2(paper) - chi^2_min <= 9, else our minimum
    ("re-fitted", PLAN Section 2).
 2. Absolute fit cut at our best fit: each of sin^2 t13, sin^2 t23, delta, Dm21, Dm3l inside its NuFIT 7.0 3 sigma
    range (Delta chi^2 <= 9 from the ordering's own minimum, computed from the same profiles).
 3. Fit region Delta chi^2 <= 9 from the row's own minimum. Extremes of sin^2 t12 and delta, and the bounding box (the
    extremes of each parameter), by constrained optimisation (SLSQP with the constraint 9 - Delta chi^2 >= 0, in
    variables scaled by each parameter's 1D Delta chi^2 = 9 half-width, from several starts; a penalised Nelder-Mead
    run as a cross-check; the best feasible point kept). Delta is unwrapped around its value at the minimum.
 3a. Global step: for every target (each parameter's min and max, sin^2 t12 and delta min and max), seeded
    differential evolution over the optimiser bounds with the constraint Delta chi^2 <= 9, polished locally.
    Cross-starts: every target is re-optimised from every extreme point found for any target, until none widens.
 3b. Refinement: seeded probe points (uniform, in a box enlarged around the bounding box) that fall in the region
    beyond the current extremes are used as extra optimiser starts, repeated until none lies beyond (at most 4 rounds).
 4. 16 Latin-hypercube points: scipy.stats.qmc.LatinHypercube(d = n_par, seed = numpy.random.default_rng(20261223 +
    census index)), drawn in batches of 64 over the bounding box and scanned in order; the first 16 with
    Delta chi^2 <= 9 are kept (cap: 9.6 million draws or one hour per row; fewer than 16 is reported). After the draw the sin^2 t12 and delta extremes are re-optimised from the kept points
    as extra starts (the extremes only widen).
 5. JUNO primary: [min, max] sin^2 t12 over the region overlaps 0.3092 +- 3 x 0.0087; secondary 0.3036 +- 3 x 0.0064;
    pulls at the benchmark and of the interval against both; "status differs" flagged.
Paper-fit rows (R04, R07, R08): the paper's quoted low-scale predictions, one point (no refit, no region, no LHS).
Census index (seed): 0-based position of the row's lead case among all registry cases ordered by the paper order of
models/CENSUS.md Section 1, then registry order within a paper.
"""
import json
import os
import sys
import time
import warnings
import numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rowmodels import RowModel, REG, REPO, PAPER_FIT, CASES, all_rows   # noqa: E402
from nufit import NuFIT, JUNO_PRIMARY, JUNO_SECONDARY, KEYS              # noqa: E402

warnings.filterwarnings('ignore')
NF = NuFIT()
SEED0 = 20261223
CENSUS_PAPERS = ['1812.05620', '1906.02208', '1908.02770', '1910.03460', '2103.02633', '2103.16311', '2107.04042',
                 '2111.05674', '2211.00654', '2212.10666', '2304.05958', '2309.15901', '2312.09010', '2401.17810',
                 '2511.16348', '2601.09598', '2607.07865']
BAD = 1e6
LHS_SECONDS = 4500          # LHS draw cap per row (75 min); fewer than 16 is reported as 'too thin'


def census_index(key):
    keys = list(REG['cases'])
    order = sorted(range(len(keys)), key=lambda i: (CENSUS_PAPERS.index(REG['cases'][keys[i]]['paper']), i))
    return [keys[i] for i in order].index(key)


PERIOD = {'eta': 2.0, 'th': 360.0, 'a1': 360.0, 'a2': 360.0}    # e^{i pi eta}; angles in degrees


def bounds_for(name, v):
    """Optimiser bounds. Periodic parameters: one full period either side of the start for the minimisation, then
    re-centred on the minimum (half a period either side) for the region. Others: wide."""
    if name in PERIOD:
        return (v - PERIOD[name], v + PERIOD[name])
    if name in ('y', 'y1', 'y2', 'y3'):
        w = max(20 * abs(v), 10.0)
        return (v - w, v + w)
    return (v / 1000.0, v * 1000.0) if v > 0 else (v * 1000.0, v / 1000.0)


def s12_of(o):
    return float(np.sin(np.radians(o['t12'])) ** 2)


def wrap(x):
    return ((x + 180.0) % 360.0) - 180.0


class Fitter:
    def __init__(self, rid):
        self.rid = rid
        self.M = RowModel(rid)
        self.names = self.M.names
        self.p0 = np.array([self.M.p0[k] for k in self.names])
        self.lo, self.hi = np.array([bounds_for(k, v) for k, v in zip(self.names, self.p0)]).T
        self.nev = 0
        # Coordinator's ruling on the referee's R13 question: a row is minimised, and its region taken, over points of its
        # own mass ordering only (the ordering of its admitted benchmark); the other ordering belongs to the other row.
        self.order = self.M.obs(self.M.p0)['order']

    def P(self, x):
        return dict(zip(self.names, x))

    def obs(self, x):
        try:
            o = self.M.obs(self.P(x))
            if not np.all(np.isfinite([o['t12'], o['t13'], o['t23'], o['d'], o['dm21'], o['dm31']])):
                return None
            return o
        except Exception:
            return None

    def chi2(self, x):
        self.nev += 1
        x = np.array(x, float)
        for i, k in enumerate(self.names):            # periodic parameters: the model is periodic, so wrap
            if k in PERIOD:
                x[i] = self.lo[i] + (x[i] - self.lo[i]) % PERIOD[k]
        if np.any(x < self.lo) or np.any(x > self.hi):
            return BAD
        o = self.obs(x)
        if o is None or o['order'] != self.order:
            return BAD
        return NF.chi2(o)

    # ------------------------------------------------------------------ minimisation
    def minimise(self):
        x, f = self.p0.copy(), self.chi2(self.p0)
        sc = np.where(self.p0 != 0, np.abs(self.p0) * 0.05, 0.05)
        for m in ('Nelder-Mead', 'Powell', 'Nelder-Mead'):
            opts = dict(maxiter=20000, xatol=1e-10, fatol=1e-10) if m == 'Nelder-Mead' else dict(maxiter=20000, xtol=1e-10, ftol=1e-12)
            if m == 'Nelder-Mead':
                opts['initial_simplex'] = np.vstack([x] + [x + np.eye(len(x))[i] * sc[i] for i in range(len(x))])
            r = minimize(self.chi2, x, method=m, options=opts)
            if r.fun < f:
                x, f = np.array(r.x), float(r.fun)
        rng = np.random.default_rng(1)
        for _ in range(8):
            z = x + rng.normal(0, 1, len(x)) * sc * 0.4
            r = minimize(self.chi2, z, method='Nelder-Mead', options=dict(maxiter=20000, xatol=1e-10, fatol=1e-10))
            r2 = minimize(self.chi2, r.x, method='Powell', options=dict(maxiter=20000, xtol=1e-10, ftol=1e-12))
            for rr in (r, r2):
                if rr.fun < f - 1e-9:
                    x, f = np.array(rr.x), float(rr.fun)
        self.xmin, self.fmin = x, f
        for i, k in enumerate(self.names):              # periodic parameters: re-centre on the minimum
            if k in PERIOD:
                self.lo[i], self.hi[i] = x[i] - PERIOD[k] / 2, x[i] + PERIOD[k] / 2
        return x, f

    # ------------------------------------------------------------------ region
    def halfwidths(self):
        """1D half-widths (Delta chi^2 = 9 along each axis from the minimum), the variable scales."""
        s = []
        for i in range(len(self.xmin)):
            w = []
            for sg in (+1, -1):
                lim = (self.hi[i] - self.xmin[i]) if sg > 0 else (self.xmin[i] - self.lo[i])
                a, b = 0.0, lim
                g = lambda t: self.chi2(self.xmin + sg * t * np.eye(len(self.xmin))[i]) - self.fmin - 9
                if g(b) < 0:
                    w.append(b); continue
                for _ in range(60):
                    m = 0.5 * (a + b)
                    if g(m) < 0:
                        a = m
                    else:
                        b = m
                w.append(a)
            s.append(max(min(w), 1e-9 * max(1.0, abs(self.xmin[i]))))
        self.scale = np.array(s)
        return self.scale

    def dchi2(self, x):
        return self.chi2(x) - self.fmin

    def extreme(self, g, sign, starts):
        """min (sign=+1) or max (sign=-1) of g over Delta chi^2 <= 9. Returns (value, x)."""
        S = self.scale
        X = lambda z: self.xmin + z * S
        best = None
        zlo = (self.lo - self.xmin) / S; zhi = (self.hi - self.xmin) / S
        zb_ = [(max(l, -50.0), min(h, 50.0)) for l, h in zip(zlo, zhi)]

        def consider(z, zfeas):
            """Accept z if feasible; if only slightly infeasible (penalty solutions sit just outside), pull it back by
            bisection along the segment from a feasible point zfeas."""
            nonlocal best
            x = X(z)
            if np.any(x < self.lo - 1e-9 * np.maximum(1, abs(self.lo))) or np.any(x > self.hi + 1e-9 * np.maximum(1, abs(self.hi))):
                return                                   # outside the optimiser bounds (periodic: one period about the minimum)
            dc = self.dchi2(x)
            if dc > 9.0 + 1e-6:
                if dc > 50.0 or self.dchi2(X(zfeas)) > 9.0:
                    return
                t0, t1 = 0.0, 1.0
                for _ in range(60):
                    tm = 0.5 * (t0 + t1)
                    if self.dchi2(X(zfeas + tm * (z - zfeas))) <= 9.0:
                        t0 = tm
                    else:
                        t1 = tm
                x = X(zfeas + t0 * (z - zfeas))
            v = g(x)
            if np.isfinite(v) and (best is None or sign * v < sign * best[0]):
                best = (float(v), x)
        cons = [dict(type='ineq', fun=lambda z: 9.0 - min(self.dchi2(X(z)), 100.0))]
        for x0 in starts:
            z0 = (np.asarray(x0) - self.xmin) / S
            if self.dchi2(X(z0)) <= 9.0:
                consider(z0, z0)
            try:
                r = minimize(lambda z: sign * g(X(z)), z0, method='SLSQP', constraints=cons, bounds=zb_,
                             options=dict(maxiter=200, ftol=1e-12, eps=1e-6))
                if np.all(np.isfinite(r.x)):
                    consider(r.x, z0 if self.dchi2(X(z0)) <= 9.0 else np.zeros(len(S)))
            except Exception:
                pass
        # cross-check / polish: penalised Nelder-Mead from the best point found (or the minimum), with an initial
        # simplex of one scale unit / 4
        zb = np.zeros(len(S)) if best is None else (best[1] - self.xmin) / S

        def pen(z):
            dc = self.dchi2(X(z))
            if dc > BAD / 2:
                return 1e12
            return sign * g(X(z)) / max(abs(g(self.xmin)), 1e-3) + 1e4 * max(0.0, dc - 9.0) ** 2
        simplex = np.vstack([zb] + [zb + 0.25 * np.eye(len(S))[i] for i in range(len(S))])
        r2 = minimize(pen, zb, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-9, fatol=1e-14,
                                                                   initial_simplex=simplex))
        consider(r2.x, zb)
        if best is None:
            best = (float(g(self.xmin)), self.xmin)
        return best

    def g_s12(self, x):
        o = self.obs(x)
        return np.nan if o is None else s12_of(o)

    def g_d(self, x):
        o = self.obs(x)
        return np.nan if o is None else wrap(o['d'] - self.dmin)

    def region(self):
        self.halfwidths()
        n = len(self.xmin)
        self.dmin = self.M.obs(self.P(self.xmin))['d']
        axis_starts = [self.xmin] + [self.xmin + sg * 0.9 * self.scale[i] * np.eye(n)[i] for i in range(n) for sg in (1, -1)]
        box = []
        for i in range(n):
            lo = self.extreme(lambda x, i=i: x[i], +1, axis_starts)
            hi = self.extreme(lambda x, i=i: x[i], -1, axis_starts)
            box.append((lo, hi))
        self.box = box
        bstarts = axis_starts + [b[0][1] for b in box] + [b[1][1] for b in box]
        self.ext = {'s12_min': self.extreme(self.g_s12, +1, bstarts), 's12_max': self.extreme(self.g_s12, -1, bstarts),
                    'd_min': self.extreme(self.g_d, +1, bstarts), 'd_max': self.extreme(self.g_d, -1, bstarts)}
        self.global_search()
        self.cross_starts(rounds=3)
        self.delta_scan()
        self.cross_starts(rounds=3)
        return box

    def delta_scan(self, extra=(), step=5.0):
        """Branch-aware delta search (referee fit_stage_check.md, Section 2). delta is periodic: for every target t on
        a 5-degree grid round the circle, chi^2 + 100 (delta - t)^2 [deg] is minimised (Nelder-Mead in scaled variables)
        from the known region point nearest in delta and from the previous target's solution; every solution inside
        the region is kept. The covering arc of all region points found (the circle minus its largest empty gap) fixes
        the delta reference (its midpoint), and the delta extremes are then re-optimised from the region points near
        both ends of the arc. Returns (n region points, arc start, arc length)."""
        S = self.scale
        X = lambda z: self.xmin + z * S
        pts = [p for p in list(self.all_points()) + list(getattr(self, 'lhs_pts', [])) + list(extra)
               if self.dchi2(p) <= 9.0 + 1e-6]
        ds = [self.obs(p)['d'] for p in pts]
        prev = None
        for t in np.arange(0.0, 360.0, step):
            near = pts[int(np.argmin([abs(wrap(d - t)) for d in ds]))]
            starts = [near] + ([prev] if prev is not None else [])
            best = None
            for x0 in starts:
                def pen(z, t=t):
                    x = X(z)
                    c = self.chi2(x)
                    if c >= BAD / 2:
                        return 1e12
                    return c + 100.0 * wrap(self.obs(x)['d'] - t) ** 2
                z0 = (np.asarray(x0) - self.xmin) / S
                simplex = np.vstack([z0] + [z0 + 0.25 * np.eye(len(S))[i] for i in range(len(S))])
                r = minimize(pen, z0, method='Nelder-Mead', options=dict(maxiter=2000, xatol=1e-7, fatol=1e-9,
                                                                       initial_simplex=simplex))
                if best is None or r.fun < best[0]:
                    best = (r.fun, X(r.x))
            prev = best[1]
            if self.dchi2(best[1]) <= 9.0:
                pts.append(best[1]); ds.append(self.obs(best[1])['d'])
        a = np.sort(np.mod(ds, 360.0))
        gaps = np.diff(np.concatenate([a, [a[0] + 360.0]]))
        k = int(np.argmax(gaps))
        start = a[(k + 1) % len(a)]; length = 360.0 - gaps[k]
        self.dmin = (start + length / 2.0) % 360.0                 # delta reference: midpoint of the covering arc
        self.delta_arc = (float(start), float(length), len(pts))
        lo_end = [p for p, d in zip(pts, ds) if abs(wrap(d - start)) < 10.0]
        hi_end = [p for p, d in zip(pts, ds) if abs(wrap(d - (start + length))) < 10.0]
        self.ext['d_min'] = self.extreme(self.g_d, +1, lo_end[:12] + [self.xmin])
        self.ext['d_max'] = self.extreme(self.g_d, -1, hi_end[:12] + [self.xmin])
        self.scan_pts = pts
        return self.delta_arc

    def de_extreme(self, g, sign, seed):
        """Global step: seeded differential evolution over the optimiser bounds with the constraint Delta chi^2 <= 9,
        then a local constrained polish (extreme()) from its result."""
        from scipy.optimize import differential_evolution, NonlinearConstraint

        def f(x):
            v = g(x)
            return 1e6 if not np.isfinite(v) else sign * v
        nlc = NonlinearConstraint(lambda x: min(self.dchi2(x), 1e4), -np.inf, 9.0)
        r = differential_evolution(f, list(zip(self.lo, self.hi)), constraints=(nlc,), seed=seed, popsize=15,
                                   maxiter=300, tol=1e-10, polish=False, init='latinhypercube')
        starts = [self.xmin] + ([r.x] if self.dchi2(r.x) <= 9.0 + 1e-6 else [])
        return self.extreme(g, sign, starts)

    def global_search(self):
        n = len(self.xmin)
        k = 0
        for i in range(n):
            for sg in (+1, -1):
                k += 1
                v = self.de_extreme(lambda x, i=i: x[i], sg, 1000 + k)
                lo_i, hi_i = self.box[i]
                if sg > 0 and v[0] < lo_i[0]:
                    lo_i = v
                if sg < 0 and v[0] > hi_i[0]:
                    hi_i = v
                self.box[i] = (lo_i, hi_i)
        for key, g, sg in (('s12_min', self.g_s12, +1), ('s12_max', self.g_s12, -1),
                           ('d_min', self.g_d, +1), ('d_max', self.g_d, -1)):
            k += 1
            v = self.de_extreme(g, sg, 1000 + k)
            if sg * v[0] < sg * self.ext[key][0]:
                self.ext[key] = v

    def all_points(self):
        return ([self.xmin] + [b[0][1] for b in self.box] + [b[1][1] for b in self.box] + [v[1] for v in self.ext.values()]
                + list(getattr(self, 'scan_pts', []))[:0])

    def cross_starts(self, rounds=6):
        """Every target re-optimised from every extreme point found so far (all targets), until nothing widens."""
        n = len(self.xmin)
        self.cross_log = []
        for it in range(rounds):
            starts = self.all_points()
            changed = 0
            for i in range(n):
                a = self.extreme(lambda x, i=i: x[i], +1, starts); b = self.extreme(lambda x, i=i: x[i], -1, starts)
                lo_i, hi_i = self.box[i]
                if a[0] < lo_i[0] - 1e-9 * max(1, abs(lo_i[0])):
                    lo_i = a; changed += 1
                if b[0] > hi_i[0] + 1e-9 * max(1, abs(hi_i[0])):
                    hi_i = b; changed += 1
                self.box[i] = (lo_i, hi_i)
            for key, g, sg in (('s12_min', self.g_s12, +1), ('s12_max', self.g_s12, -1),
                               ('d_min', self.g_d, +1), ('d_max', self.g_d, -1)):
                v = self.extreme(g, sg, starts)
                if sg * v[0] < sg * self.ext[key][0] - 1e-9:
                    self.ext[key] = v; changed += 1
            self.cross_log.append(changed)
            if not changed:
                break

    def refine(self, rounds=4, n_probe=6000):
        """Starts for the constrained optimisation from seeded probe points: uniform in a box enlarged around the
        current bounding box; region points beyond the current extremes are used as extra starts, and the extremes
        re-optimised, until no probe point lies beyond them. (The extremes are still optimiser results.)"""
        rng = np.random.default_rng(424242)
        n = len(self.xmin)
        self.refine_log = []
        for it in range(rounds):
            lo = np.array([b[0][0] for b in self.box]); hi = np.array([b[1][0] for b in self.box])
            c = 0.5 * (lo + hi); h = np.maximum(0.75 * (hi - lo), 2.0 * self.scale)
            pts = []
            for _ in range(n_probe):
                x = c + (2 * rng.random(n) - 1) * h
                if self.dchi2(x) <= 9.0:
                    pts.append(x)
            if not pts:
                self.refine_log.append((it, 0, 0)); break
            P = np.array(pts)
            s12 = np.array([self.g_s12(x) for x in P]); dd = np.array([self.g_d(x) for x in P])
            beyond = (np.any(P < lo - 1e-9 * np.maximum(1, abs(lo)), axis=1) | np.any(P > hi + 1e-9 * np.maximum(1, abs(hi)), axis=1)
                      | (s12 < self.ext['s12_min'][0] - 1e-9) | (s12 > self.ext['s12_max'][0] + 1e-9)
                      | (dd < self.ext['d_min'][0] - 1e-9) | (dd > self.ext['d_max'][0] + 1e-9))
            self.refine_log.append((it, len(pts), int(beyond.sum())))
            if not beyond.any():
                break
            # starts: the probe points that are extreme in each target, plus all beyond points (at most 40)
            idx = set(np.where(beyond)[0][:40].tolist())
            for arr in [P[:, i] for i in range(n)] + [s12, dd]:
                idx.add(int(np.nanargmin(arr))); idx.add(int(np.nanargmax(arr)))
            starts = [P[i] for i in sorted(idx)]
            for i in range(n):
                a = self.extreme(lambda x, i=i: x[i], +1, starts); b = self.extreme(lambda x, i=i: x[i], -1, starts)
                lo_i = a if a[0] < self.box[i][0][0] else self.box[i][0]
                hi_i = b if b[0] > self.box[i][1][0] else self.box[i][1]
                self.box[i] = (lo_i, hi_i)
            for key, g, sg in (('s12_min', self.g_s12, +1), ('s12_max', self.g_s12, -1),
                               ('d_min', self.g_d, +1), ('d_max', self.g_d, -1)):
                v = self.extreme(g, sg, starts)
                if sg * v[0] < sg * self.ext[key][0]:
                    self.ext[key] = v
            self.cross_starts(rounds=3)

    def lhs(self, seed):
        n = len(self.xmin)
        lo = np.array([b[0][0] for b in self.box]); hi = np.array([b[1][0] for b in self.box])
        sampler = qmc.LatinHypercube(d=n, seed=np.random.default_rng(seed))
        kept, drawn = [], 0
        t_lhs = time.time()
        while len(kept) < 16 and time.time() - t_lhs < LHS_SECONDS:
            u = sampler.random(64)
            for row in u:
                drawn += 1
                x = lo + row * (hi - lo)
                if self.dchi2(x) <= 9.0:
                    kept.append(x)
                    if len(kept) == 16:
                        break
        self.lhs_pts, self.lhs_drawn = kept, drawn
        # extremes re-optimised from the kept points too (they only widen)
        if kept:
            for key, g, sg in (('s12_min', self.g_s12, +1), ('s12_max', self.g_s12, -1),
                               ('d_min', self.g_d, +1), ('d_max', self.g_d, -1)):
                v = self.extreme(g, sg, kept)
                if sg * v[0] < sg * self.ext[key][0]:
                    self.ext[key] = v
        return kept


# ---------------------------------------------------------------------------------------------- helpers
def point_record(F, x):
    o = F.obs(x)
    Yh, heavy = F.M.build(F.P(x))
    v = NF.vars_from_obs(o)
    return dict(params={k: float(a) for k, a in zip(F.names, x)}, dchi2=float(F.dchi2(x)),
                s12=s12_of(o), s13=float(v['T13']), s23=float(v['T23']), delta=float(o['d']),
                dm21=float(o['dm21'] * 1e-6), dm3l=float((o['dm31'] if o['order'] == 'NO' else o['dm32']) * 1e-6),
                order=o['order'], yhat_sqrt_meV=[np.real(Yh).tolist(), np.imag(Yh).tolist()],
                heavy_relative=None if heavy is None else np.asarray(heavy, float).tolist())


def fitcut(o):
    v = NF.vars_from_obs(o)
    chi, terms = NF.chi2_vars(v, o['order'])
    ins = NF.in_range(v, o['order'])
    return chi, terms, ins, v


def juno(s_lo, s_hi, s_bench):
    out = {}
    for tag, (mu, sg) in (('primary', JUNO_PRIMARY), ('secondary', JUNO_SECONDARY)):
        a, b = mu - 3 * sg, mu + 3 * sg
        ok = (s_hi >= a) and (s_lo <= b)
        if s_lo <= mu <= s_hi:
            pr = 0.0
        else:
            pr = (s_hi - mu) / sg if s_hi < mu else (s_lo - mu) / sg
        out[tag] = dict(pass_=bool(ok), pull_bench=float((s_bench - mu) / sg), pull_region=float(pr),
                        band=[a, b])
    out['status_differs'] = out['primary']['pass_'] != out['secondary']['pass_']
    return out


def paper_fit_obs(rid):
    """The paper's quoted low-scale predictions (one point)."""
    c = CASES[REG['rows'][rid]['lead']]
    q = {x.name: x for x in c.quoted}
    o = dict(order='NO')
    for k in ('s12', 's13', 's23'):
        o['t' + k[1:]] = q[k].target()
    o['d'] = q['d'].target()
    if 'dm21' in q:
        o['dm21'] = q['dm21'].target()
        o['dm31'] = q['dm31'].target() if 'dm31' in q else q['dm3l'].target()
        src = 'quoted splittings'
    elif 'm2' in q:                                             # 2RHN, m1 = 0
        o['dm21'] = q['m2'].target() ** 2; o['dm31'] = q['m3'].target() ** 2
        src = 'Delta m^2 from the quoted m2, m3 (m1 = 0)'
    else:                                                       # 2103.02633: splittings are fit inputs (Eq. 40-41)
        o['dm21'] = float(c.inputs['d21']) * 1e-5 * 1e6; o['dm31'] = float(c.inputs['d31']) * 1e-3 * 1e6
        src = 'Delta m^2 = the paper\'s printed fit inputs (Eqs. 40-41); no other quoted splitting'
    o['dm32'] = o['dm31'] - o['dm21']
    return o, src


def run_row(rid):
    row = REG['rows'][rid]
    t0 = time.time()
    rec = dict(row=rid, lead=row['lead'], status=row['status'], prescreen=row['prescreen'],
               low_predictivity=bool(row['low_predictivity']), n_free_registry=row['n_free'],
               census_index=census_index(row['lead']))
    if rid in PAPER_FIT:
        o, src = paper_fit_obs(rid)
        chi, terms, ins, v = fitcut(o)
        s = s12_of(o)
        rec.update(kind='paper-fit', source_of_point='paper\'s quoted low-scale predictions; ' + src, chi2_min=chi,
                   chi2_terms=terms, refitted=False, fit_cut=all(ins.values()), fit_cut_detail=ins,
                   best=dict(s12=s, s13=v['T13'], s23=v['T23'], delta=o['d'], dm21=o['dm21'] * 1e-6,
                             dm3l=o['dm31'] * 1e-6, order='NO'),
                   s12_range=[s, s], delta_range=[o['d'], o['d']], juno=juno(s, s, s), lhs=None, seed=None)
    else:
        F = Fitter(rid)
        rec['param_names'] = F.names
        rec['element'] = F.M.element_name
        rec['bounds'] = [[float(a), float(b)] for a, b in zip(F.lo, F.hi)]
        f_paper = F.chi2(F.p0)
        F.minimise()
        rec['paper_point'] = point_record(F, F.p0)
        rec['chi2_paper'] = float(f_paper)
        rec['chi2_min'] = F.fmin
        rec['our_min'] = point_record(F, F.xmin)
        dpaper = f_paper - F.fmin
        rec['dchi2_paper'] = float(dpaper)
        rec['refitted'] = bool(dpaper > 9.0)
        bench_x = F.xmin if rec['refitted'] else F.p0
        rec['benchmark'] = point_record(F, bench_x)
        rec['benchmark_is'] = 'our minimum (re-fitted)' if rec['refitted'] else 'paper point'
        o = F.obs(F.xmin)
        chi, terms, ins, v = fitcut(o)
        rec.update(chi2_terms=terms, fit_cut=all(ins.values()), fit_cut_detail=ins)
        F.region()
        F.refine()
        rec['refine_log'] = F.refine_log
        rec['cross_log'] = F.cross_log
        seed = SEED0 + rec['census_index']
        F.lhs(seed)
        e = F.ext
        rec['scales'] = F.scale.tolist()
        rec['bbox'] = [[b[0][0], b[1][0]] for b in F.box]
        rec['full_period'] = [bool(k in PERIOD and (b[1][0] - b[0][0] >= PERIOD[k] * (1 - 1e-6)
                                                    or abs(b[0][0] - lo) < 1e-6 * PERIOD[k] or abs(b[1][0] - hi) < 1e-6 * PERIOD[k]))
                              for k, b, lo, hi in zip(F.names, F.box, F.lo, F.hi)]
        rec['bbox_at_bound'] = [False if k in PERIOD else bool(abs(b[0][0] - lo) < 1e-6 * max(1, abs(lo)) or abs(b[1][0] - hi) < 1e-6 * max(1, abs(hi)))
                                for k, b, lo, hi in zip(F.names, F.box, F.lo, F.hi)]
        rec['s12_range'] = [e['s12_min'][0], e['s12_max'][0]]
        rec['delta_range'] = [(F.dmin + e['d_min'][0]) % 360, (F.dmin + e['d_max'][0]) % 360]
        rec['delta_span'] = e['d_max'][0] - e['d_min'][0]
        rec['delta_full_circle'] = bool(rec['delta_span'] > 350)
        rec['delta_scan'] = dict(arc_start=F.delta_arc[0], arc_length=F.delta_arc[1], n_points=F.delta_arc[2])
        rec['ordering_restricted_to'] = F.order
        rec['extreme_points'] = {k: point_record(F, e[k][1]) for k in ('s12_min', 's12_max', 'd_min', 'd_max')}
        rec['seed'] = seed
        rec['lhs'] = [point_record(F, x) for x in F.lhs_pts]
        rec['lhs_drawn'] = F.lhs_drawn
        rec['juno'] = juno(rec['s12_range'][0], rec['s12_range'][1], rec['benchmark']['s12'])
        rec['n_chi2_evaluations'] = F.nev
        rec['kind'] = 'fitted'
    rec['lean_mode'] = bool((not rec['fit_cut']) or (not rec['juno']['primary']['pass_']) or rec['low_predictivity'])
    reasons = []
    if not rec['fit_cut']:
        reasons.append('fit cut')
    if not rec['juno']['primary']['pass_']:
        reasons.append('JUNO primary')
    if rec['low_predictivity']:
        reasons.append('low predictivity')
    rec['lean_reasons'] = reasons
    rec['seconds'] = time.time() - t0
    return rec


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.ndarray):
        return clean(o.tolist())
    return o


if __name__ == '__main__':
    rows = sys.argv[1:] or all_rows()
    out = {}
    for rid in rows:
        r = run_row(rid)
        out[rid] = clean(r)
        print('%-5s chi2min %8.3f  dpaper %8.3f  refit %-5s  cut %-5s  s12 [%.4f, %.4f]  d [%.1f, %.1f]  JUNO %s/%s  lhs %s/%s  %.0fs' % (
            rid, r['chi2_min'], r.get('dchi2_paper', 0.0), r['refitted'], r['fit_cut'], r['s12_range'][0], r['s12_range'][1],
            r['delta_range'][0], r['delta_range'][1], r['juno']['primary']['pass_'], r['juno']['secondary']['pass_'],
            len(r['lhs']) if r['lhs'] is not None else '-', r.get('lhs_drawn', '-'), r['seconds']), flush=True)
    meta = dict(nufit='NuFIT 7.0 (arXiv:2612.27390), v70.release-TByes-{NO,IO}.txt.xz, 1D projections',
                offset_IO_minus_NO=NF.offset, ranges_3sigma=NF.ranges, juno_primary=JUNO_PRIMARY,
                juno_secondary=JUNO_SECONDARY, seed_base=SEED0)
    path = os.path.join(REPO, 'models', 'fit.json') if not sys.argv[1:] else '/tmp/fitter/partial.json'
    json.dump(clean(dict(meta=meta, rows=out)), open(path, 'w'), indent=1)
    print('wrote', path)
