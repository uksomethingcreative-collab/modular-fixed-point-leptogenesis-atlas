"""The single, uniform admission routine (docs/PLAN.md Section 2 as amended by A5-A7; referee/reproducer_rulings.md).

Every case, whatever its group, is handed to `admit()` as a `Case`: a function that rebuilds the scale-normalised
mass-basis Yukawa Yhat (3 x n, sqrt(meV), m_nu = Yhat Yhat^T in meV) in the PAPER's flavour basis from the paper's
printed inputs, the paper's charged-lepton mixing U_l, and the paper's quoted observables as printed strings.

Pre-listed convention set (PLAN Section 2, CONVENTIONS, A5). One element = (P, conj, U_l variant, Y or Y^T):
  * the six charged-lepton permutations P;
  * overall complex conjugation;
  * U_l and, when U_l is complex (A5), U_l*;
  * Y versus Y^T, only where the case declares it meaningful (a square Dirac matrix whose transpose is a different
    model; never for a 3 x 2 Dirac matrix or for a model given as m_nu = sum_k c_k y_k y_k^T);
  * the paper's stated rephasing: no case in the atlas states one beyond unphysical charged-lepton phases.
Reference order (P1): rotate, then conjugate, as a5_lepto.basis() and TwoRHNModel: m -> (B m B^T)^(*), B = P V^dagger
with V = U_l or U_l*.  Equivalently Yhat -> (B Yhat)^(*).

Tolerance (R1, A6): tol = max((a) + (c), (b)), observable by observable:
  (a) the largest change of the observable over the input box (every printed input varied together by +-1/2 unit of
      its last printed digit): the 3^n grid for n <= 6, the 2^n corners plus centre for 7 <= n <= 12, and bounded
      optimisation (L-BFGS-B from sampled corners) for n > 12 (R1: "constrained optimiser where the response is not
      monotone");
  (c) half a unit of the last printed digit of the quoted observable, mapped to the comparison variable;
  (b) 0.5 deg for angles (compared as theta_ij, whatever form is printed) and for delta; 1% for masses, mass ratios,
      m_bb and Sigma (R2). Squared-mass quantities (Delta m^2, and ratios of Delta m^2) are given 2%, the image of 1%
      on a mass (registrar's reading, stated in the registry).
Deciding observables (R2): sin^2 theta_12, sin^2 theta_13, sin^2 theta_23, delta, masses or mass ratios (including
Delta m^2 and heavy-mass ratios if printed as outputs), m_bb, Sigma. Majorana phases and chi^2 are recorded only.
An observable that is identically an input (e.g. 2211.00654's m_ee = m_b) is not an output and is not listed.

A7: an observable that fails under every element is dropped only if the case carries a model-independent relation
for it (`relations`) and the paper's own other printed numbers, varied over their own rounding, contradict the quoted
value by more than max((c), (b)). Dropped observables are recorded; inputs are never changed (R3).

Outcome: 'Admitted' if exactly one element passes, or all passing elements give the same Yhat class
(dedup.same_fit); 'Convention-ambiguous' if the passing elements fall in more than one class; 'Not reproducible' if
none passes.

R5 benchmark: if, at the printed point, the passing element meets some deciding observable only through (a)
(deviation above max((c), (b))), the benchmark is the point of the input box that minimises the largest
deviation / max((c), (b)) over the deciding observables (bounded optimisation, deterministic start). Otherwise the
benchmark is the printed point.
"""
from dataclasses import dataclass, field
from decimal import Decimal
import itertools
import numpy as np
from scipy.optimize import minimize

from .conventions import _ordered_eigensystem
from . import dedup

PERMS = list(itertools.permutations(range(3)))
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)

ANGLE_TOL_DEG = 0.5
MASS_TOL = 0.01
SQMASS_TOL = 0.02          # 1% on a mass is 2% on a squared mass


# ------------------------------------------------------------------------------------------------------------------
# printed numbers
# ------------------------------------------------------------------------------------------------------------------
def half_unit(s):
    """Half a unit of the last printed digit of the number string s ('0.02230' -> 5e-6, '3.79e-21' -> 5e-24)."""
    s = s.strip().lstrip('+-')
    d = Decimal(s)
    return 0.5 * float(Decimal(1).scaleb(d.as_tuple().exponent))


def val(s):
    return float(s)


# ------------------------------------------------------------------------------------------------------------------
# observables of a light mass matrix (meV, charged-lepton mass basis)
# ------------------------------------------------------------------------------------------------------------------
def observables(m, heavy=None):
    """All observables used anywhere in the atlas, from m (meV) after the convention element."""
    w, U, order = _ordered_eigensystem(m)
    s13 = min(abs(U[0, 2]), 1.0); c13 = np.sqrt(1 - s13 ** 2)
    s12 = min(abs(U[0, 1]) / c13, 1.0); s23 = min(abs(U[1, 2]) / c13, 1.0)
    c12, c23 = np.sqrt(1 - s12 ** 2), np.sqrt(1 - s23 ** 2)
    J = np.imag(U[1, 2] * U[0, 1] * np.conj(U[1, 1]) * np.conj(U[0, 2]))
    den = c12 * s12 * c23 * s23 * c13 ** 2 * s13
    sd = J / den if den > 0 else 0.0
    cden = 2 * s12 * s23 * c12 * c23 * s13
    cd = -(abs(U[2, 0]) ** 2 - (s12 * s23) ** 2 - (c12 * c23 * s13) ** 2) / cden if cden > 0 else 1.0
    d = np.degrees(np.arctan2(sd, cd)) % 360
    # Majorana phases (recorded only): PDG alpha21, alpha31 and beta = alpha21 - alpha31 + 2 delta (mod 360)
    D = U.conj().T @ m @ U.conj()
    Uf = U * np.exp(0.5j * np.angle(np.diag(D)))
    a21 = np.degrees(2 * (np.angle(Uf[0, 1]) - np.angle(Uf[0, 0]))) % 360
    a31 = (np.degrees(2 * (np.angle(Uf[0, 2]) - np.angle(Uf[0, 0]))) + 2 * d) % 360
    beta = np.degrees(2 * (np.angle(Uf[0, 1]) - np.angle(Uf[0, 2]))) % 360 - 2 * d
    o = dict(t12=np.degrees(np.arcsin(s12)), t13=np.degrees(np.arcsin(s13)), t23=np.degrees(np.arcsin(s23)), d=d,
             m1=w[0], m2=w[1], m3=w[2], mbb=abs(m[0, 0]), sum=w.sum(), mlight=w.min(), order=order,
             dm21=w[1] ** 2 - w[0] ** 2, dm31=w[2] ** 2 - w[0] ** 2, dm32=w[2] ** 2 - w[1] ** 2,
             a21=a21, a31=a31, beta=beta % 360)
    o['dm3l'] = o['dm31'] if order == 'NO' else o['dm32']
    o['datm'] = abs(o['dm3l'])
    o['alpha'] = o['dm21'] / o['dm3l']
    o['m2m3'] = w[1] / w[2]
    if heavy is not None:
        h = np.sort(np.asarray(heavy, float))
        for k in range(1, len(h)):
            o['H%d1' % (k + 1)] = h[k] / h[0]
    return o


# ------------------------------------------------------------------------------------------------------------------
# quoted observables: printed form -> comparison variable
# ------------------------------------------------------------------------------------------------------------------
# kind: 'angle' (theta_ij in degrees), 'delta' (degrees, circular), 'mass' (relative, 1%), 'sqmass' (relative, 2%),
#       'record' (Majorana phases, chi2: recorded, never decide)
FORMS = {
    # name: (observable key, kind)
    's12': ('t12', 'angle'), 's13': ('t13', 'angle'), 's23': ('t23', 'angle'),
    'd': ('d', 'delta'),
    'm1': ('m1', 'mass'), 'm2': ('m2', 'mass'), 'm3': ('m3', 'mass'), 'mbb': ('mbb', 'mass'), 'sum': ('sum', 'mass'),
    'mlight': ('mlight', 'mass'), 'm2m3': ('m2m3', 'mass'), 'H21': ('H21', 'mass'), 'H31': ('H31', 'mass'),
    'dm21': ('dm21', 'sqmass'), 'dm31': ('dm31', 'sqmass'), 'dm32': ('dm32', 'sqmass'), 'dm3l': ('dm3l', 'sqmass'),
    'datm': ('datm', 'sqmass'), 'alpha': ('alpha', 'sqmass'),
    'beta': ('beta', 'record'), 'a21': ('a21', 'record'), 'a31': ('a31', 'record'), 'a23': ('a23', 'record'),
    'chi2': (None, 'record'),
}


@dataclass
class Quoted:
    """One quoted observable. `name` in FORMS; `s` the printed string; `form` how it is printed:
    angles: 'sin2' | 'deg' | 'sin';  delta and phases: 'pi' | 'deg';  masses: a float unit factor to meV (e.g. 1e3 for
    eV), or for squared masses the factor to meV^2 (e.g. 1e-5 * 1e6 for '7.42' printed in units of 1e-5 eV^2)."""
    name: str
    s: str
    form: object = None

    @property
    def key(self):
        return FORMS[self.name][0]

    @property
    def kind(self):
        return FORMS[self.name][1]

    def target(self, shift=0.0):
        """Quoted value in the comparison variable (shift: added to the printed number, for (c))."""
        x = val(self.s) + shift
        if self.kind == 'angle':
            if self.form == 'deg':
                return x
            if self.form == 'sin2':
                return np.degrees(np.arcsin(np.sqrt(np.clip(x, 0, 1))))
            if self.form == 'sin':
                return np.degrees(np.arcsin(np.clip(x, -1, 1)))
            raise ValueError(self.form)
        if self.kind in ('delta', 'record'):
            if self.form == 'pi':
                return (x * 180.0) % 360
            return x % 360
        return x * float(self.form if self.form is not None else 1.0)

    def c_tol(self):
        """(c): half a unit of the printed digit, in the comparison variable (relative for masses)."""
        h = half_unit(self.s)
        if self.kind == 'angle':
            return abs(self.target(+h) - self.target(-h)) / 2
        if self.kind in ('delta', 'record'):
            return h * (180.0 if self.form == 'pi' else 1.0)
        t = self.target()
        return h * float(self.form if self.form is not None else 1.0) / abs(t) if t != 0 else np.inf

    def b_tol(self):
        return {'angle': ANGLE_TOL_DEG, 'delta': ANGLE_TOL_DEG, 'mass': MASS_TOL, 'sqmass': SQMASS_TOL,
                'record': ANGLE_TOL_DEG}[self.kind]

    def dev(self, o):
        """Deviation of the rebuilt observable dict o from the quoted value, in the comparison variable."""
        x, t = o[self.key], self.target()
        if self.kind in ('delta', 'record'):
            d = abs(x - t) % 360
            return min(d, 360 - d)
        if self.kind == 'angle':
            return abs(x - t)
        return abs(x - t) / abs(t)

    def change(self, o, o0):
        """|obs(o) - obs(o0)| in the comparison variable (for (a)); relative to the quoted value for masses."""
        x, y = o[self.key], o0[self.key]
        if self.kind in ('delta', 'record'):
            d = abs(x - y) % 360
            return min(d, 360 - d)
        if self.kind == 'angle':
            return abs(x - y)
        return abs(x - y) / abs(self.target())


# ------------------------------------------------------------------------------------------------------------------
# the case
# ------------------------------------------------------------------------------------------------------------------
@dataclass
class Case:
    key: str
    group: str
    paper: str
    label: str
    build: object                    # build(p: dict[str, float], transpose: bool) -> (Yhat 3xn sqrt(meV), heavy or None)
    inputs: dict                     # name -> printed string (the (a) box); {} if the case has no printed inputs
    quoted: list                     # [Quoted]
    Ul: np.ndarray = None            # paper's U_l (B = P U_l^dagger); None = identity
    transpose: bool = False          # Y vs Y^T is a meaningful element for this case
    relations: dict = field(default_factory=dict)   # observable name -> f() -> [(lo, hi), ...] implied by the paper (A7)
    meta: dict = field(default_factory=dict)        # rhn, ratio class, labels, susy, tan beta, n_free, ...
    status: str = None               # set by a ruling instead of running (R6, R7, R8, census only)
    status_reason: str = ''
    fixed_inputs: dict = field(default_factory=dict)  # constants passed to build but not varied (exact surds etc.)

    def centre(self):
        p = {k: val(v) for k, v in self.inputs.items()}
        p.update(self.fixed_inputs)
        return p


def elements(case):
    """The pre-listed convention set for this case (list of dicts)."""
    Ul = np.eye(3, dtype=complex) if case.Ul is None else np.asarray(case.Ul, complex)
    ulvs = [('U', Ul)]
    if np.abs(Ul.imag).max() > 1e-12:            # A5: U_l complex -> U_l and U_l* both in the set
        ulvs.append(('U*', Ul.conj()))
    trs = (False, True) if case.transpose else (False,)
    out = []
    for tr in trs:
        for ulv, V in ulvs:
            for perm in PERMS:
                for conj in (False, True):
                    out.append(dict(perm=perm, conj=conj, ul=ulv, transpose=tr, B=np.eye(3)[list(perm)] @ V.conj().T))
    return out


def apply(el, Yh):
    """Yhat in the paper's basis -> Yhat in the charged-lepton mass basis under element el (rotate, then conjugate)."""
    Y = el['B'] @ Yh
    return Y.conj() if el['conj'] else Y


def el_name(el):
    p = 'P' + ''.join(str(i + 1) for i in el['perm'])
    return '%s, %s%s%s' % (p, 'conj' if el['conj'] else 'no conj', ', U_l*' if el['ul'] == 'U*' else '',
                           ', Y^T' if el['transpose'] else '')


def _box_points(case, rng_seed=0):
    names = list(case.inputs)
    n = len(names)
    c = case.centre()
    h = {k: half_unit(case.inputs[k]) for k in names}
    pts = [dict(c)]
    if n == 0:
        return names, pts, 'none'
    if n <= 6:
        for s in itertools.product((-1, 0, 1), repeat=n):
            if any(s):
                p = dict(c); p.update({k: c[k] + si * h[k] for k, si in zip(names, s)}); pts.append(p)
        return names, pts, 'grid 3^%d' % n
    if n <= 12:
        for s in itertools.product((-1, 1), repeat=n):
            p = dict(c); p.update({k: c[k] + si * h[k] for k, si in zip(names, s)}); pts.append(p)
        return names, pts, 'corners 2^%d' % n
    rng = np.random.default_rng(rng_seed)
    for _ in range(400):
        s = rng.choice((-1, 1), n)
        p = dict(c); p.update({k: c[k] + si * h[k] for k, si in zip(names, s)}); pts.append(p)
    return names, pts, 'optimiser (n=%d)' % n


def _safe_build(case, p, tr):
    try:
        return case.build(p, tr)
    except Exception:
        return None


def _evaluate(case, el, built):
    Yh, heavy = built
    m = apply(el, Yh) @ apply(el, Yh).T
    return observables(m, heavy)


def admit(case, verbose=False):
    """Run the uniform admission test. Returns a dict (see the module docstring)."""
    res = dict(key=case.key, group=case.group, paper=case.paper, label=case.label, meta=case.meta)
    if case.status is not None:
        res.update(status=case.status, reason=case.status_reason, passing=[], dropped=[])
        return res
    deciding = [q for q in case.quoted if q.kind != 'record']
    if not deciding:
        res.update(status='Not reproducible', reason='no quoted observable (R6)', passing=[], dropped=[])
        return res
    names, pts, box_mode = _box_points(case)
    els = elements(case)
    trs = sorted({e['transpose'] for e in els})
    built = {tr: [_safe_build(case, p, tr) for p in pts] for tr in trs}
    if built[False][0] is None:
        raise RuntimeError('%s: the printed point does not build' % case.key)

    def scores(el, qs, centre_obs=None):
        """Per-observable (dev, tol, a) for element el, at the centre."""
        b = built[el['transpose']]
        if b[0] is None:
            return None
        o0 = _evaluate(case, el, b[0])
        if case.meta.get('order') and o0['order'] != case.meta['order']:
            pass                                    # ordering is tested through the masses/splittings
        a = {q.name: 0.0 for q in qs}
        for bp in b[1:]:
            if bp is None:
                continue
            o = _evaluate(case, el, bp)
            if o['order'] != o0['order']:
                continue                            # the observables change meaning: corner excluded (as G4)
            for q in qs:
                a[q.name] = max(a[q.name], q.change(o, o0))
        if box_mode.startswith('optimiser'):
            a = _a_by_optimiser(case, el, qs, o0, a)
        out = {}
        for q in qs:
            dev = q.dev(o0); c = q.c_tol(); bb = q.b_tol()
            tol = max(a[q.name] + c, bb)
            out[q.name] = dict(dev=dev, tol=tol, a=a[q.name], c=c, b=bb, rebuilt=o0[q.key], quoted=q.target(),
                               ok=dev <= tol)
        return out, o0

    table = []
    for el in els:
        sc = scores(el, deciding)
        if sc is None:
            continue
        s, o0 = sc
        worst = max(v['dev'] / v['tol'] for v in s.values())
        table.append(dict(el=el, s=s, obs=o0, worst=worst, ok=all(v['ok'] for v in s.values())))

    dropped = []
    if not any(t['ok'] for t in table) and case.relations:
        # A7: an observable failing under the best elements, contradicted by the paper's own numbers, is dropped
        best = min(table, key=lambda t: t['worst'])
        failing = [k for k, v in best['s'].items() if not v['ok']]
        for k in failing:
            if k in case.relations:
                q = next(q for q in deciding if q.name == k)
                ivs = case.relations[k]()             # list of (lo, hi) allowed by the paper's own other numbers
                t = q.target(); tol = max(q.c_tol(), q.b_tol())
                gap = min(((lo - t) / t if t < lo else ((t - hi) / t if t > hi else 0.0)) for lo, hi in ivs)
                if gap > tol:
                    dropped.append(dict(obs=k, quoted=q.s, implied=[tuple(map(float, iv)) for iv in ivs],
                                        gap=float(gap), tol=float(tol), relation=case.meta.get('relation_%s' % k, '')))
        if dropped:
            keep = {d['obs'] for d in dropped}
            for t in table:
                t['s'] = {k: v for k, v in t['s'].items() if k not in keep}
                t['ok'] = all(v['ok'] for v in t['s'].values())
                t['worst'] = max(v['dev'] / v['tol'] for v in t['s'].values())

    passing = [t for t in table if t['ok']]
    # CONVENTIONS: "the chosen element must reproduce the paper's delta itself, not its CP conjugate". If two passing
    # elements give exactly CP-conjugate Yhat (distance(A, B*) <= 1), the one farther from the quoted delta reproduces
    # the conjugate and is excluded.
    excluded_conj = []
    dq = next((q for q in deciding if q.name == 'd'), None)
    if dq is not None and len(passing) > 1:
        ys = [apply(t['el'], built[t['el']['transpose']][0][0]) for t in passing]
        drop = set()
        for i in range(len(passing)):
            for j in range(len(passing)):
                if i < j and distance(ys[i], ys[j].conj()) <= 1:
                    di, dj = passing[i]['s']['d']['dev'], passing[j]['s']['d']['dev']
                    if di != dj:
                        drop.add(j if dj > di else i)
        excluded_conj = [el_name(passing[k]['el']) for k in sorted(drop)]
        passing = [t for k, t in enumerate(passing) if k not in drop]
    res['excluded_cp_conjugate'] = excluded_conj
    res['n_elements'] = len(els)
    res['box'] = box_mode
    res['dropped'] = dropped
    res['table'] = table
    if not passing:
        best = min(table, key=lambda t: t['worst'])
        fails = {k: v for k, v in best['s'].items() if not v['ok']}
        res.update(status='Not reproducible', passing=[], best=el_name(best['el']), best_worst=best['worst'],
                   reason='no element passes; closest %s fails on %s' % (
                       el_name(best['el']), ', '.join('%s (dev %.3g, tol %.3g)' % (k, v['dev'], v['tol'])
                                                      for k, v in fails.items())))
        return res
    # classes of passing elements by Yhat
    yhs = [apply(t['el'], built[t['el']['transpose']][0][0]) for t in passing]
    classes = []
    for i, y in enumerate(yhs):
        for cl in classes:
            if dedup.same_fit(yhs[cl[0]], np.ones(y.shape[1]), y, np.ones(y.shape[1])):
                cl.append(i); break
        else:
            classes.append([i])
    res['passing'] = [el_name(t['el']) for t in passing]
    res['passing_worst'] = [t['worst'] for t in passing]
    res['classes'] = [[el_name(passing[i]['el']) for i in cl] for cl in classes]
    others = [t for t in table if not t['ok']]
    res['runner_up_worst'] = min(t['worst'] for t in others) if others else None
    if len(classes) == 1:
        res['status'] = 'Admitted'
    else:
        res['status'] = 'Convention-ambiguous'
    # one benchmark per Yhat class (a single class when Admitted); R5 applied element by element
    res['class_results'] = []
    for cl in classes:
        chosen = passing[cl[0]]
        needs = [k for k, v in chosen['s'].items() if v['dev'] > max(v['c'], v['b'])]
        p_bench, info = case.centre(), None
        if needs and names:
            p_bench, info = _r5_benchmark(case, chosen['el'], [q for q in deciding if q.name in chosen['s']])
        Yb, heavy = case.build(p_bench, chosen['el']['transpose'])
        Yb = apply(chosen['el'], Yb)
        res['class_results'].append(dict(element=chosen['el'], element_name=el_name(chosen['el']),
                                         members=[el_name(passing[i]['el']) for i in cl], scores=chosen['s'],
                                         r5_needed=needs, r5=info, bench_params=p_bench, yhat=Yb, heavy=heavy,
                                         bench_obs=observables(Yb @ Yb.T, heavy)))
    c0 = res['class_results'][0]
    for k in ('element', 'element_name', 'scores', 'r5_needed', 'r5', 'bench_params', 'yhat', 'heavy', 'bench_obs'):
        res[k] = c0[k]
    return res


def _a_by_optimiser(case, el, qs, o0, a):
    """(a) for many inputs: maximise |obs - obs(centre)| over the box with L-BFGS-B, from the best sampled corner."""
    names = list(case.inputs); c = case.centre()
    h = np.array([half_unit(case.inputs[k]) for k in names])
    x0 = np.array([c[k] for k in names])

    def obs_at(z):
        p = dict(c); p.update(dict(zip(names, x0 + z * h)))
        b = _safe_build(case, p, el['transpose'])
        return None if b is None else _evaluate(case, el, b)
    out = dict(a)
    rng = np.random.default_rng(1)
    for q in qs:
        best = out[q.name]
        for start in [rng.choice((-1.0, 1.0), len(names)) for _ in range(3)]:
            def f(z, q=q):
                o = obs_at(z)
                return 0.0 if (o is None or o['order'] != o0['order']) else -q.change(o, o0)
            r = minimize(f, start, method='L-BFGS-B', bounds=[(-1, 1)] * len(names), options=dict(maxiter=60))
            best = max(best, -r.fun)
        out[q.name] = best
    return out


def _r5_benchmark(case, el, qs):
    """R5: the box point minimising the largest deviation / max((c), (b)) over the deciding observables."""
    names = list(case.inputs); c = case.centre()
    h = np.array([half_unit(case.inputs[k]) for k in names])
    x0 = np.array([c[k] for k in names])

    def f(z):
        p = dict(c); p.update(dict(zip(names, x0 + np.clip(z, -1, 1) * h)))
        b = _safe_build(case, p, el['transpose'])
        if b is None:
            return 1e6
        o = _evaluate(case, el, b)
        return max(q.dev(o) / max(q.c_tol(), q.b_tol()) for q in qs)
    # deterministic search: best of the grid/corners; for n <= 6 also seeded differential evolution over the box;
    # then Nelder-Mead and Powell polishing inside the box
    _, pts, _ = _box_points(case)
    zs = [np.array([(p[k] - c[k]) / hk for k, hk in zip(names, h)]) for p in pts]
    z0 = min(zs, key=f)
    best = (f(z0), z0)
    if len(names) <= 6:
        from scipy.optimize import differential_evolution
        r = differential_evolution(f, [(-1, 1)] * len(names), seed=20261222, maxiter=300, popsize=30, tol=1e-12,
                                   polish=False)
        if r.fun < best[0]:
            best = (r.fun, r.x)
    for method in ('Nelder-Mead', 'Powell'):
        r = minimize(f, best[1], method=method, options=dict(maxiter=4000, xatol=1e-6, fatol=1e-9) if method == 'Nelder-Mead'
                     else dict(maxiter=4000))
        if r.fun < best[0]:
            best = (r.fun, np.clip(r.x, -1, 1))
    p = dict(c); p.update(dict(zip(names, x0 + best[1] * h)))
    return p, dict(objective=best[0], z=dict(zip(names, best[1].round(4).tolist())))


def mirror(Yh):
    """mu <-> tau swap plus CP conjugation (Section 4 never merges these; they are listed as pairs)."""
    return (P23 @ Yh).conj()


def distance(A, B, rtol=0.01, atol_frac=1e-3):
    """Largest deviation / tolerance of the same_fit invariants (<= 1 means same fit), minimised over heavy permutations."""
    A = A[:, ~np.all(np.isclose(A, 0), axis=0)]; B = B[:, ~np.all(np.isclose(B, 0), axis=0)]
    if A.shape != B.shape:
        return np.inf
    fa = dedup._features(A)
    best = np.inf
    for perm in itertools.permutations(range(B.shape[1])):
        fb = dedup._features(B[:, list(perm)])
        r = 0.0
        for x, y in zip(fa, fb):
            tol = np.maximum(rtol * np.abs(x), atol_frac * max(np.abs(x).max(), 1e-300))
            r = max(r, float(np.max(np.abs(x - y) / tol)))
        best = min(best, r)
    return best
