"""Phase 3 pre-run check: reproduce A5 v1.9.1's T_RH,min (tan b = 10) for the A5 rows through the phase-3 code path
(registry Yhat of R16-R22 -> phase-2 Yukawa builder -> atlas MSSM solver -> core.Row.trh), at A5's own points
(x and M1 grid of susy_dme/trh.py and trh_refine.py) and A5's target 6.12e-10. Also records the time per solve.

    python3 pipeline/phase3/precheck.py <part 0|1>      -> results/phase3/precheck_<part>.json
"""
import json
import os
import sys
import time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import core

A5ROW = {'II': 'R16', 'V': 'R19', 'VI': 'R20', 'VII': 'R21', 'VIII': 'R22'}
A5MIN = {'VIII': 1.10e10, 'V': 1.16e10, 'VII': 1.48e10, 'VI': 1.96e10, 'II': 4.39e10}   # lsp_bound_output.txt
GRID = (1e10, 2e10, 4e10, 8e10, 1.6e11)
REFINE = {'VIII': (2.8e10, 3.3e10, 5e10, 6e10), 'VII': (3e10, 5e10, 6e10), 'VI': (6e10, 1e11, 1.2e11)}
X = {'VIII': 0.1, 'V': 0.1, 'VII': 0.1, 'VI': 0.1, 'II': 0.2}
A5_OBS = 6.12e-10

if __name__ == '__main__':
    part = int(sys.argv[1])
    cases = ['VIII', 'VII', 'VI', 'II', 'V'][part::2]
    out = {}
    for K in cases:
        R = core.Row(A5ROW[K])
        lr = float(np.log10(X[K]))
        rows = []
        for M1 in GRID + REFINE.get(K, ()):
            t = time.time(); n0 = R.nsolve; c0 = R.cpu
            r = R.trh(lr, float(np.log10(M1)), target=A5_OBS)
            r.update(M1=M1, solves=R.nsolve - n0, cpu=R.cpu - c0, wall=time.time() - t)
            rows.append(r)
            print(K, X[K], 'M1 %.2e z_RH %s T_RH %s  (%d solves, %.0f s)' % (
                M1, '%.2f' % r['z_RH'] if r['z_RH'] else '-', '%.3e' % r['T_RH'] if r['T_RH'] else '-',
                r['solves'], r['cpu']), flush=True)
        good = [r for r in rows if r['T_RH']]
        best = min(good, key=lambda r: r['T_RH'])
        d = float(np.log10(best['T_RH'] / A5MIN[K]))
        out[K] = dict(row=A5ROW[K], x=X[K], points=rows, best=best, a5_T_RH_min=A5MIN[K], dlog10=d,
                      agree_within_0p05=abs(d) <= 0.05)
        print(K, 'BEST T_RH %.3e at M1 %.2e; A5 %.3e; dlog10 %+.3f' % (best['T_RH'], best['M1'], A5MIN[K], d), flush=True)
    json.dump(out, open(os.path.join(core.OUT, 'precheck_%d.json' % part), 'w'), indent=1, default=float)
