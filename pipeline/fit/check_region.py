"""Independent check of the optimised fit-region extremes: uniform sampling in a box 1.5x the optimised bounding box
(seeded); every sampled region point must lie inside the optimised sin^2 t12 and delta ranges and the box.
    python3 pipeline/fit/check_region.py R15 R33 ...      (reads /tmp/fitter/rows/<row>.json)
"""
import json
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit  # noqa: E402

for rid in sys.argv[1:]:
    r = json.load(open('/tmp/fitter/rows/%s.json' % rid))
    if r['kind'] != 'fitted':
        continue
    F = fit.Fitter(rid)
    F.xmin = np.array([r['our_min']['params'][k] for k in F.names]); F.fmin = r['chi2_min']
    box = np.array(r['bbox']); c = box.mean(1); h = (box[:, 1] - box[:, 0]) * 0.75
    rng = np.random.default_rng(7)
    s12, dd, out_box, n = [], [], 0, 0
    dmin = r['our_min']['delta']
    for _ in range(20000):
        x = c + (2 * rng.random(len(c)) - 1) * h
        if F.dchi2(x) <= 9:
            n += 1
            o = F.obs(x)
            s12.append(fit.s12_of(o)); dd.append(fit.wrap(o['d'] - dmin))
            out_box += np.any(x < box[:, 0] - 1e-9) or np.any(x > box[:, 1] + 1e-9)
    lo, hi = r['s12_range']
    dlo = fit.wrap(r['delta_range'][0] - dmin); dhi = dlo + r['delta_span']
    if n:
        print('%s n=%d  s12 sampled [%.5f, %.5f] vs opt [%.5f, %.5f]  d sampled [%.2f, %.2f] vs opt [%.2f, %.2f]  outside box %d' % (
            rid, n, min(s12), max(s12), lo, hi, min(dd), max(dd), dlo, dhi, out_box))
    else:
        print(rid, 'no sampled point in region')
