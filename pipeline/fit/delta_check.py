"""Check every fitted row for missed delta branches (referee fit_stage_check.md, Section 2), with the same branch-aware
scan that fit.py now runs (Fitter.delta_scan), started from the row's stored region points.

    python3 pipeline/fit/delta_check.py [rows...]      -> /tmp/fitter/delta_check.json
A row needs redoing if the scan's covering arc reaches more than 0.5 degrees beyond the stored delta range.
"""
import json
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit  # noqa: E402

OUT = os.environ.get('DCOUT', '/tmp/fitter/delta_check.json')
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
rows = sys.argv[1:] or sorted(f[:-5] for f in os.listdir('/tmp/fitter/rows'))
for rid in rows:
    if rid in res:
        continue
    r = json.load(open('/tmp/fitter/rows/%s.json' % rid))
    if r['kind'] != 'fitted':
        continue
    F = fit.Fitter(rid)
    F.xmin = np.array([r['our_min']['params'][k] for k in F.names]); F.fmin = r['chi2_min']
    for i, k in enumerate(F.names):
        if k in fit.PERIOD:
            F.lo[i], F.hi[i] = F.xmin[i] - fit.PERIOD[k] / 2, F.xmin[i] + fit.PERIOD[k] / 2
    F.scale = np.array(r['scales'])
    P = lambda p: np.array([p['params'][k] for k in F.names])
    ep = {k: P(v) for k, v in r['extreme_points'].items()}
    F.box = [((b[0], ep['s12_min']), (b[1], ep['s12_min'])) for b in r['bbox']]
    F.ext = {k: (0.0, v) for k, v in ep.items()}
    F.lhs_pts = [P(p) for p in r['lhs']]
    F.dmin = r['our_min']['delta']
    start, length, n = F.delta_scan()
    lo0 = r['delta_range'][0]; span0 = r['delta_span']
    below = fit.wrap(lo0 - start)                       # >0: arc starts below the stored minimum
    above = (start + length) - (lo0 + span0) - 360.0 * round(((start + length) - (lo0 + span0)) / 360.0)
    widened = bool(below > 0.5 or above > 0.5)
    res[rid] = dict(stored=[lo0, (lo0 + span0) % 360], arc_start=start, arc_end=(start + length) % 360,
                    arc_length=length, n_points=n, extends_below=float(below), extends_above=float(above),
                    widened=widened)
    print('%-5s stored [%.1f, %.1f]  scan arc [%.1f, %.1f] (len %.1f, %d pts)  %s' % (
        rid, lo0, (lo0 + span0) % 360, start, (start + length) % 360, length, n, 'WIDENED' if widened else ''), flush=True)
    json.dump(res, open(OUT, 'w'), indent=1)
