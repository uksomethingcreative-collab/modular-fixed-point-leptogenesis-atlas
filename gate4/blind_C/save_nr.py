from lib import save
NR = {
 '2211.00654_CSD(1-sqrt6)_noSK': dict(admission='Not reproducible', detail='Table 4 noSK n=1-sqrt6 (r=0.073, beta/pi=0.76, mb=2.23): dm21 pred 6.966e-5 vs 7.45e-5 (-6.5%, tol 2.0%), dm31 pred 2.398e-3 vs 2.51e-3 (-4.5%, tol 3.5%); masses invariant under every convention element; angles and delta pass with P=id+conj. Fails also with +-1-unit input variation. No A7 relation applies.'),
 '2312.09010_unrestricted': dict(admission='Not reproducible', detail='Table 2 unrestricted (ma=31.47, mb=-2.28, eta/pi=0.26): dm21 pred 6.852e-5 vs 7.41e-5 (-7.5%), dm31 pred 2.705e-3 vs 2.511e-3 (+7.7%) - U_l-independent, so fails also on U_l-independent observables only; with M_e encoded (Eq.28, xiF=0.22, xiT=0.41, tanb=10) no element reproduces theta23/delta either (best: 46.2/211.5 vs 48.95/253). mb=+2.28 reading also fails.'),
 '1910.03460_B': dict(admission='Not reproducible', detail='Table 4 case B, best element P=id+conj: delta/pi pred -0.4300 vs -0.426 (diff 0.73 deg, tol 0.50 deg), beta(=rho2)/pi pred -0.4676 vs -0.473 (diff 0.97 deg, tol 0.64 deg); all else passes. NEAR MISS: with +-1 unit (instead of +-0.5) of the inputs last digit in tolerance (a), both pass and the case would be admitted uniquely (P=id, conj).'),
 '2309.15901_CSD(1-sqrt6)': dict(admission='Not reproducible', detail='The paper gives no benchmark point and no quoted observables for CSD(1-sqrt6) (only Eq.35 for n=1+sqrt6); nothing to reproduce.'),
 '1910.03460_S4_W6': dict(admission='Not reproducible', detail='Eqs.86-89 literal (m=ma[YaYa^T+YsYs^T], Ys=r1e^{i eta1}Y_I+r2e^{i eta2}Y_II, vectors normalised to first component 1): m2=36.4, m3=246 meV vs 8.597, 50.279; with relative -1 on Y_II (Table-2 normalisation) m3=201 meV; angles far off. Equation reading confirmed from rendered PDF.'),
 '1910.03460_S4_3RHN': dict(admission='Not reproducible', detail='Eq.94 (r relative to ma, checked against explicit matrix): masses (3.07,25.6,34.7) meV vs (3.83,9.41,50.43); no convention element close. r absolute or dec x0.5/x2 readings also fail (diagnostic only).'),
 '1910.03460_A4_2RHN': dict(admission='Not reproducible', detail='Eqs.100-101 with A4 forms computed numerically from Eq.97/99 (alignments confirmed vs Table 5): angles, delta and beta(=rho2) all pass with P=e,t,m + conj, but m2=7.844, m3=45.87 meV vs 8.597, 50.279 (both -8.8%, tol 1%); ratio m2/m3 reproduced, i.e. overall scale (ma) inconsistent. No A7 relation.'),
}
for k, d in NR.items():
    d.update(key=k, tree_CP='not evaluated (not admitted)', leptogenesis='not run'); save(k, d)
print('saved', len(NR))
