import numpy as np, json, time
from common import *
from case1812 import *
from lepto import Scanner
out = json.load(open('results/1812.05620_fit1.json'))
p = FITS['fit1']; be, al = vecs(p)
m = np.outer(be, be)+np.outer(al, al); k = np.sqrt(DM31/observables(m)['dm31'])
Yhat = np.sqrt(k*1e-9)*np.column_stack([be, al])
S = Scanner(Yhat, ['N_a', 'N_s'], susy=True, tanb=5.0)
r = S.ordering(1)
print(r['light'], r['success'], r['lgM1min'], r['lgx_at_min'], r['edge'], r['refined'], flush=True)
out['leptogenesis']['orderings']['N_s lighter'] = r
out['leptogenesis']['nsolve'] += S.nsolve; out['leptogenesis']['cpu_s'] += S.t
save(out['key'], out)
