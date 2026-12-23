import numpy as np, json, time
from common import *
from case1906 import *
from lepto import Scanner, V
el = json.load(open('results/_1906_admission_raw.json'))
passing = [e['label'] for e in el if e['passed'] and e['ordering'] == 'NO']
c1, c2 = cols(P)
Yhat = np.column_stack([np.sqrt(P['mu1']*1e-9)*c1.conj(), np.sqrt(P['mu2']*1e-9)*c2.conj()])   # admitted element: conj, P=1
o = observables(Yhat@Yhat.T*1e9); print('check', o['th12'], o['th13'], o['th23'], o['delta'], o['m2'], o['m3'])
lgx = np.log10(P['mu1']/P['mu2'])   # M_1/M_2 = mu2/mu1 -> N_2 lighter, M_1/M_2 = mu2/mu1
lgx = np.log10(P['mu2']/P['mu1'])
out = dict(key='1906.02208', paper='1906.02208', case='best fit (Table 3 BF)',
           model_notes='SUSY modular S4^3 -> S4, tau_C=omega (diagonal charged leptons), tau_A=tau_TS, tau_B=tau_U; 2 RH neutrinos; '
                       'm_nu = mu1 c1 c1^T + mu2 c2 c2^T (Eqs. 62-63) in the RH mass basis; tan beta not stated -> 10',
           admission='Admitted', passing_elements=passing,
           admission_table=[e for e in el if e['label'] in passing][0]['obs'],
           ratio_class='fixed: M_1/M_2 = mu2/mu1 = %.4f (Eq. 62 uses one common Dirac coupling; with fixed Yhat a different '
                       'heavy-mass ratio cannot be absorbed by the couplings unless theta_R = 0 or 90 deg)' % (P['mu2']/P['mu1']))
sb = np.sin(np.arctan(10.))
cps = {}
for lg in [10, 12]:
    M = np.array([10**(lg+lgx), 10**lg]); Y = Yhat*np.sqrt(M)/V
    cps[f'M2=1e{lg}'] = cp_screen(Y, M, susy=True)
c = cps['M2=1e10']
status = 'zero at tree level' if max(c['eps_max']) < c['threshold'] else ('flavoured only' if max(c['eps_trace']) < c['threshold'] else 'normal')
out.update(tree_CP=status, cp_screen=cps); print(status, c)
save(out['key'], out)
S = Scanner(Yhat, ['N_1', 'N_2'], susy=True, tanb=10.0)
t0 = time.time()
r = S.ordering(1, fixed_lgx=lgx)
print('N_2 lighter', r['success'], r['lgM1min'], time.time()-t0)
out['leptogenesis'] = dict(solver='A5 MSSM DME, tan b = 10 (not stated in paper), vanishing initial abundance',
                           orderings={'N_2 lighter (M_1/M_2 = %.3f fixed)' % (10**lgx): r,
                                      'N_1 lighter': 'not realisable (ratio fixed by the model)'},
                           nsolve=S.nsolve, cpu_s=S.t)
save(out['key'], out)
