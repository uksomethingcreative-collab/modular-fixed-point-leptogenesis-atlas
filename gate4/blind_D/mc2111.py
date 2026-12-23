import numpy as np, json
from case2111 import *
from admission import apply_elem
rng = np.random.default_rng(1)
for case in ['IH', 'NH']:
    d = D[case]; p = params(d); half = {k: half3(v) for k, v in p.items() if v != 0}
    Ul, _ = Ul_of(d['Me'])
    # admitted-candidate element: Ul*, P=emt, conj (best above)
    B = np.eye(3)@Ul.conj().conj().T   # Ul* -> B = (Ul*)^dagger
    info = dict(B=B, conj=True)
    o0 = obsfn(apply_elem(build(p), info))
    keys = list(d['q']); mx = {k: [np.inf, -np.inf] for k in keys}
    for n in range(3000):
        q = {k: v+(rng.choice([-1, 1])*half[k] if k in half else 0) for k, v in p.items()}
        o = obsfn(apply_elem(build(q), info))
        for k in keys:
            v = o[k]
            mx[k][0] = min(mx[k][0], v); mx[k][1] = max(mx[k][1], v)
    print(case, {k: (round(o0[k], 6), [round(x, 6) for x in mx[k]], d['q'][k][0]) for k in keys})
