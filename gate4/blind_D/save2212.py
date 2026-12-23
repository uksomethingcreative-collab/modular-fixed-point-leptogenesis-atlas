import json
from common import *
raw = json.load(open('results/_2212_region_raw.json'))
for mo, key in [('NO', '2212.10666-kN0_NO'), ('IO', '2212.10666-kN0_IO')]:
    R = raw[mo]
    out = dict(key=key, paper='2212.10666', case=f'k_N = 0, {mo} (region)',
               model_notes='A4 modular, tau_l = tau_1 = omega, tau_nu = tau_2 = i (tau_2\' stated equivalent, not separately tested); '
                           'charged leptons m_l = diag(lambda) x circulant(Y(omega)), lambda ratios as stated in the text; '
                           'm_D from Eq. (5.8) with g2/g1 = g e^{i phi}; M_R = Lambda[[1,0,0],[0,0,1],[0,1,0]]; m_nu = -m_D M_R^-1 m_D^T. '
                           'Region test: angles and r = Dm12^2/|Dm23^2| inside the paper\'s Table 2 3-sigma ranges on a 0.01 x 0.01pi grid, '
                           'for every convention element (Y/Y^T, U_l/U_l*, 6 P; conjugation does not change angles or r)',
               paper_region=R['paper'], rebuilt_regions=R['regions'],
               admission='Not reproducible',
               discrepancy=('NO: only the Y^T elements (P=emt) give any allowed points, g 2.48-2.54 and |phi| <= 0.03 pi, against the paper\'s '
                            'g 2.35-2.68, |phi| <= 0.07 pi; across the paper\'s range theta13 runs 7.5-9.6 deg and r 0.012-0.057 '
                            '(e.g. g = 2.40, phi = 0: theta13 = 7.49, r = 0.042). The Y elements give an inverted spectrum.'
                            if mo == 'NO' else
                            'IO: no convention element gives any allowed point on g 0.2-1.0, |phi| <= 0.4 pi; the IO-spectrum elements give '
                            'theta12 ~ 54 deg (paper region g 0.35-0.72, |phi| ~ 0.4-0.8 rad).'),
               tree_CP='not assessed (not reproducible); structurally zero at tree level: |eigenvalues of M_R| all equal Lambda '
                       '(exact three-fold degeneracy) for every g, phi',
               leptogenesis='not run')
    save(key, out); print(key)
