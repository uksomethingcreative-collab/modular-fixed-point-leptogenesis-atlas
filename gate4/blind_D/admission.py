"""Blind D: PLAN Section 2 admission test with A6 tolerance: tol = max((a)+(c), (b))."""
import numpy as np
from common import observables, conv_elements

def wrap(d): return (d+180) % 360 - 180

def b_tol(kind, val, extra=None):
    if kind in ('angle', 'phase'): return 0.5
    if kind == 'sin':  # quoted as sin(theta): 0.5 deg in theta
        return np.cos(np.arcsin(val))*np.radians(0.5)
    if kind == 'sin2':
        th = np.arcsin(np.sqrt(val)); return np.sin(2*th)*np.radians(0.5)
    return 0.01*abs(val)   # mass ratios (and masses, treated alike)

def apply_elem(m, info):
    B = info['B']; mb = B @ m @ B.T
    return mb.conj() if info['conj'] else mb

def admit(build, params, half, quoted, obsfn, Ul=None, buildT=None, drop=()):
    """build(params)->m (paper flavour basis, paper's sign/convention). half: {input: half-unit}.
    quoted: {name: (value, halfunit_of_quote, kind)}. obsfn(m_massbasis)->dict of observables.
    Returns list of elements with pass flags and the per-observable table."""
    m0 = build(params); mT0 = buildT(params) if buildT else None
    out = []
    for lab, mb, info in conv_elements(m0, Ul=Ul, mT=mT0):
        bld = build if info['Y'] == 'Y' else buildT
        o = obsfn(mb)
        a = {k: 0.0 for k in quoted}
        for inp, h in half.items():
            mx = {k: 0.0 for k in quoted}
            for s in (1, -1):
                q = dict(params); q[inp] = params[inp] + s*h
                oo = obsfn(apply_elem(bld(q), info))
                for k in quoted:
                    d = oo[k]-o[k]
                    if quoted[k][2] == 'phase': d = wrap(d)
                    mx[k] = max(mx[k], abs(d))
            for k in quoted: a[k] += mx[k]
        rows = {}; allok = True
        for k, (val, hq, kind) in quoted.items():
            d = o[k]-val
            if kind == 'phase': d = wrap(d)
            tol = max(a[k]+hq, b_tol(kind, val))
            ok = abs(d) <= tol
            if k in drop: ok_used = True
            else: ok_used = ok
            allok &= ok_used
            rows[k] = dict(paper=val, model=float(o[k]), diff=float(d), tol=float(tol), a=float(a[k]), ok=bool(ok),
                           dropped=k in drop)
        out.append(dict(label=lab, P=info['P'], conj=info['conj'], Y=info['Y'], Ul=info['Ul'],
                        ordering=o.get('ordering'), passed=bool(allok), obs=rows))
    return out

def summarize(elems):
    p = [e['label'] for e in elems if e['passed']]
    return p
