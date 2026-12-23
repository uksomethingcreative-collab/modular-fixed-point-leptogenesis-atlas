"""Admission machinery (PLAN Section 2 with A5-A7)."""
import numpy as np
from lib import observables, convention_set, angdiff

def obs_value(o, name):
    if name == 'delta_pi': return o['delta'] / 180.0
    if name == 'rho_deg': return o['rho2']
    if name == 'rho2_pi': return o['rho2'] / 180.0
    if name == 'a21_pi': return ((o['rho2'] - o['rho1']) % 360) / 180.0
    if name == 'a31_pi': return ((-o['rho1']) % 360) / 180.0
    return o[name]

PERIODIC = {'delta': 360.0, 'delta_pi': 2.0, 'rho2_pi': 2.0, 'a21_pi': 2.0, 'a31_pi': 2.0, 'rho_deg': 360.0, 'rho2': 360.0}

def diff(name, a, b):
    if name in PERIODIC:
        P = PERIODIC[name]; return (a - b + P / 2) % P - P / 2
    return a - b

def tol_b(name, val):
    if name in ('t12', 't13', 't23', 'delta', 'rho_deg', 'rho2'): return 0.5
    if name in ('delta_pi', 'rho2_pi', 'a21_pi', 'a31_pi'): return 0.5 / 180
    if name in ('s12', 's13', 's23'):
        th = np.arcsin(np.sqrt(val)); return abs(np.sin(2 * th)) * np.radians(0.5)
    return 0.01 * abs(val)   # masses, mass^2, ratios: 1 %

def admission(build, inputs, quoted, Ul_fn=None, half=0.5, labels_only=None):
    """build(inp) -> (Yhat, M) with m_nu = Yhat diag(1/M) Yhat^T in the paper's (symmetry) basis;
    Ul_fn(inp) -> U_l or None. inputs: {name: (value, unit_of_last_digit)}.
    quoted: {obs_name: (value, unit_of_last_digit)}. Returns per-element results."""
    nominal = {k: v[0] for k, v in inputs.items()}
    def elements(inp):
        Yh, M = build(inp)
        Ul = Ul_fn(inp) if Ul_fn else None
        return [(lab, Yb, M) for lab, Yb in convention_set(Yh, Ul)], Yh, M
    els, Yh, M = elements(nominal)
    labs = [e[0] for e in els]
    obs_nom = [observables(Yb @ np.diag(1 / np.asarray(M)) @ Yb.T) for _, Yb, M in els]
    # (a): one-at-a-time +-half unit, linear sum of max |change|
    a_term = [{q: 0.0 for q in quoted} for _ in els]
    for k, (val, unit) in inputs.items():
        if unit is None or unit == 0: continue
        best = [{q: 0.0 for q in quoted} for _ in els]
        for s in (-1, 1):
            inp = dict(nominal); inp[k] = val + s * half * unit
            els2, _, _ = elements(inp)
            # match elements by label
            d2 = {lab: (Yb, M2) for lab, Yb, M2 in els2}
            for i, lab in enumerate(labs):
                if lab not in d2: continue
                Yb, M2 = d2[lab]
                o2 = observables(Yb @ np.diag(1 / np.asarray(M2)) @ Yb.T)
                for q in quoted:
                    best[i][q] = max(best[i][q], abs(diff(q, obs_value(o2, q), obs_value(obs_nom[i], q))))
        for i in range(len(els)):
            for q in quoted: a_term[i][q] += best[i][q]
    res = []
    for i, lab in enumerate(labs):
        rows = {}; ok = True
        for q, (qv, qunit) in quoted.items():
            pred = obs_value(obs_nom[i], q)
            c = 0.5 * qunit
            tol = max(a_term[i][q] + c, tol_b(q, qv))
            dv = diff(q, pred, qv)
            p = abs(dv) <= tol
            ok &= p
            rows[q] = dict(pred=pred, quoted=qv, diff=dv, tol=tol, a=a_term[i][q], c=c, b=tol_b(q, qv), pass_=bool(p))
        res.append(dict(label=lab, passes=bool(ok), obs=rows, order=obs_nom[i]['order']))
    return res, els

def summarize(res):
    passing = [r['label'] for r in res if r['passes']]
    return passing

def best_element(res):
    """element with smallest max(|diff|/tol)"""
    sc = [max(abs(r['obs'][q]['diff']) / r['obs'][q]['tol'] for q in r['obs']) for r in res]
    i = int(np.argmin(sc)); return res[i], sc[i]
