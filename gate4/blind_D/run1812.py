import numpy as np, json, sys, time
from common import *
from case1812 import *
from admission import admit
from lepto import Scanner, V
raw = json.load(open('results/_1812_admission_raw.json'))
# ---- fit2: not reproducible
for key in ['fit2', 'fit1']:
    R = raw[key]
    def closest(reading):
        el = R[reading]['elements']
        b = min(el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
        return {'label': b['label'], 'obs': b['obs']}
    out = dict(key=f'1812.05620_{key}', paper='1812.05620', case=f'Table V {key}',
               model_notes='SUSY SU(5) x A4 modular, tau=omega; 2 RH neutrinos N_a (beta_6 column) and N_s (alpha_6 column); '
                           'charged leptons diagonal; tan beta = 5 (stated in paper, Appendix E); overall scale <xi> not printed, '
                           'fixed by Dm31^2 = 2.525e-3 eV^2 (paper Table VIII).',
               admission_readings={
                   'literal_eq43': dict(passing=R['literal_eq43']['passing'], closest=closest('literal_eq43')),
                   'effective_params': dict(passing=R['effective_params']['passing'], closest=closest('effective_params'))},
               a7=dict(dropped=['mee'], reason='paper m_ee = 2.587 meV contradicts its own m2, m3, angles, delta=270, alpha23=180 '
                       '(|sum U_ei^2 m_i| = 3.73 or 1.48 meV depending on phase convention); label "paper inconsistency"',
                       options=R['a7_mee_options']),
               tolerance_inputs='half-unit of last digit of y, y1, y2, y3 (0.005); xi~, v~2, y^N treated as exact chosen values')
    if key == 'fit2':
        out.update(admission='Not reproducible', tree_CP='n/a (not run)', leptogenesis='not run',
                   discrepancy='no convention element passes under either reading; closest effective reading: '
                               'th12 30.16 vs 34.33? (paper 33.82), th13 16.46 vs 8.61; literal: th13 18.87 vs 8.61')
        save(out['key'], out); print('saved fit2'); continue
    # ---- fit1 admitted under the effective-parameter reading
    out.update(admission='Admitted', admitted_reading='effective_params',
               passing_elements=R['effective_params']['passing'],
               note_equiv='the two passing elements (P=emt no conj; P=etm conj) give the identical Yukawa matrix '
                          '(mu-tau reflection: conj(P23 Y) = Y), so they share one leptogenesis verdict')
    p = FITS[key]; be, al = vecs(p)
    m = np.outer(be, be)+np.outer(al, al); k = np.sqrt(DM31/observables(m)['dm31'])
    Yhat = np.sqrt(k*1e-9)*np.column_stack([be, al])     # GeV^1/2; columns N_a, N_s
    o = observables(Yhat@Yhat.T*1e9); print('check', o['th12'], o['th13'], o['delta'], o['dm21'])
    sb = np.sin(np.arctan(5.0))
    # CP screen at the paper's natural ratio M_a/M_s = xi^3 = 1e-3, and at a few others
    cps = {}
    for lgM1, lgx in [(10, 3.0), (10, 1.0), (12, 0.5)]:
        M = np.array([10**lgM1, 10**(lgM1+lgx)]); Y = Yhat*np.sqrt(M)/V
        cps[f'M_a=1e{lgM1},M_s/M_a=1e{lgx}'] = cp_screen(Y, M, susy=True)
    print(json.dumps(cps, default=float, indent=0)[:1500])
    c = cps['M_a=1e10,M_s/M_a=1e3.0']
    status = 'zero at tree level' if max(c['eps_max']) < c['threshold'] else (
        'flavoured only' if max(c['eps_trace']) < c['threshold'] else 'normal')
    out.update(tree_CP=status, cp_screen=cps)
    print('CP status', status)
    save(out['key'], out)
    if status == 'zero at tree level': continue
    S = Scanner(Yhat, ['N_a', 'N_s'], susy=True, tanb=5.0)
    t0 = time.time(); lep = {}
    for light in [0, 1]:
        lep[f'{S.names[light]} lighter'] = S.ordering(light)
        r = lep[f'{S.names[light]} lighter']; print(r['light'], 'lighter: success', r['success'], 'lgM1min', r['lgM1min'], 'at lgx', r['lgx_at_min'], 'edge', r['edge'], 'refined', r['refined'], time.time()-t0, flush=True)
        out['leptogenesis'] = dict(solver='A5 MSSM DME (pipeline/atlas/solvers/mssm_dme.py), tan b = 5, vanishing initial abundance',
                                   ratio_class='free (absorbed by rescaling y1,y2,y3 / v2~ at fixed Yhat; paper fixes no range; '
                                               'paper natural value M_a/M_s = xi~^3 = 1e-3)', orderings=lep,
                                   nsolve=S.nsolve, cpu_s=S.t)
        save(out['key'], out)
