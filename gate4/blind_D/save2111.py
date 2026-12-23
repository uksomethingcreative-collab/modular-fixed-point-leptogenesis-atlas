import numpy as np, json
from common import *
from case2111 import *
mc = {'IH': dict(mee_box=[0.046517, 0.047053], s12_box=[0.300, 0.720], dm21_box=[6.7e-5, 1.27e-4]),
      'NH': dict(datm_box=[0.003992, 0.004289], summ_box=[0.07194, 0.07433], s13_box=[0.1541, 0.1580], delta_box=[215.4, 216.2])}
for case, key in [('NH', '2111.05674_NH'), ('IH', '2111.05674_IH')]:
    raw = json.load(open(f'results/_2111_{case}_admission_raw.json'))
    el = raw['elements']; best = min(el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
    p = params(D[case]); mD, MN = mats(p)
    W, s, _ = takagi(MN[1:, 1:]); Y = mD[:, 1:]@W.conj()
    unf, fl = cp_invariants(Y)
    out = dict(key=key, paper='2111.05674', case=('NH benchmark (Table IV)' if case == 'NH' else 'IH benchmark (Table V)'),
               model_notes='non-SUSY A4 modular DM model at tau = i; N_R1 has no Dirac coupling (DM), N_R2,N_R3 mix (2x2 block, Takagi); '
                           'm_nu = kappa mD~ MN~^-1 mD~^T; charged-lepton left rotation from Me Me^dagger (U_l and U_l* both tried)',
               admission='Not reproducible', passing_elements=raw['passing'], closest_element=dict(label=best['label'], obs=best['obs']),
               input_box_scan=mc[case],
               tolerance_inputs='every printed matrix entry (real and imaginary parts, 3 s.f.) and kappa^2 varied by half a unit; '
                                '(a) = sum over inputs of the larger one-sided change; 3000-sample corner Monte Carlo gives the same verdict',
               tree_CP='not assessed (not reproducible); structurally normal (unflavoured invariant |Im[(Y^dag Y)_12^2]| = %.2e of |Y|^4 scale)' % (np.max(np.abs(unf))/np.max(np.abs(Y))**4),
               leptogenesis='not run')
    if case == 'NH':
        out['discrepancy'] = 'Dm_atm^2 4.14e-3 vs 2.47e-3 eV^2, sum m 73.1 vs 58.6 meV, sin th13 0.156 vs 0.146, delta 215.8 vs 211 (best element U_l*, P=emt, conj)'
    else:
        out['discrepancy'] = ('only m_ee fails: 46.8 vs 47.5 meV (1.5%%; tol 1%%); paper m_ee is consistent with its own angles/masses/alpha21 (47.46 meV), '
                              'so A7 does not apply. Marginal: theta12 is barely constrained by the printed digits (sin th12 0.30-0.72 over the rounding box). '
                              'Every other quoted observable passes for U_l*, P=emt, conj (delta 287.4 vs 284).')
    save(key, out); print(key, out['tree_CP'])
