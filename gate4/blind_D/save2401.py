import json, numpy as np
from common import *
from case2401 import *
raw = json.load(open('results/_2401_admission_raw.json'))
for case, q in TAB.items():
    R = raw[case]; want = case.split('_')[1]
    el = R['elements']
    cand = [e for e in el if e['ordering'] == want] or el
    best = min(cand, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
    prm = dict(ga=q['ga'], gp=q['gp'], gpa=q['gpa'], gpp=q['gpp'])
    o = observables(build(prm)); ms = sorted([o['m1'], o['m2'], o['m3']])
    out = dict(key=f'2401.17810_{case}', paper='2401.17810', case=f"case {case.split('_')[0]}, {want} (Table 3, as printed)",
               model_notes='two modular A4 (tau_l, tau_nu=tau_S1); M_R = M0(A + g B + g\' C) (Eq. 37), M_D = y_D v_u P23, '
                           'M_nu = -M_D M_R^-1 M_D^T; U_l = 1 / P^2 / P for cases A / B / C; phases of g, g\' read in radians '
                           '(degrees also tried: fails); overall scale fixed by the printed m_lightest',
               admission='Not reproducible',
               passing_elements=[e['label'] for e in el if e['passed'] and e['ordering'] == want],
               closest_element=dict(label=best['label'], obs=best['obs']),
               convention_independent_check=dict(
                   light_mass_ratios_from_printed_g=[ms[1]/ms[0], ms[2]/ms[0]],
                   heavy_ratios_from_printed_g=list(R['heavy']), heavy_ratios_printed=[q['r2'], q['r3']],
                   note='the printed g, g\' fix the (convention-independent) mass spectrum; it contradicts the printed alpha '
                        'and M2/M1, M3/M1, which are mutually consistent with each other. No element of the convention set can repair this.'),
               tree_CP='not assessed (not reproducible); structurally zero at tree level for any g, g\' '
                       '(Y proportional to P23 W*, so Y^dagger Y is proportional to 1)',
               leptogenesis='not run')
    save(out['key'], out); print(out['key'], out['admission'])
