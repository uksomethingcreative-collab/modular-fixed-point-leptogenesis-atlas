import numpy as np, sys, json
import lib
from lib import convention_set, observables, save, load, cp_invariants, epsilon_max, davidson_ibarra
from models import csd, csd_flipped, s6
import scan
def pick(Yh, label, Ul=None):
    for lab, Yb in convention_set(Yh, Ul):
        if lab == label: return Yb
    raise KeyError(label)
def case_specs():
    S = {}
    S['2211.00654_CSD(1+sqrt6)_SK'] = dict(Yh=csd(2.30 / 0.074, 2.30, np.pi * 1.24, 1 + s6)[0], el='P=emt,Ul,Y,conj', names=['atm(N_A)', 'sol(N_B)'], tanb=10.0, tanb_src='not stated -> 10', susy=True,
        admission_note='Table 4 SK row; r=0.074, beta/pi=1.24, mb=2.30 meV; all 7 quoted observables pass; unique element.')
    S['2211.00654_CSD(1-sqrt6)_SK'] = dict(Yh=csd(2.33 / 0.077, 2.33, np.pi * 0.74, 1 - s6)[0], el='P=emt,Ul,Y,conj', names=['atm(N_A)', 'sol(N_B)'], tanb=10.0, tanb_src='not stated -> 10', susy=True,
        admission_note='Table 4 SK row n=1-sqrt6; r=0.077, beta/pi=0.74, mb=2.33; all pass; unique element.')
    S['2304.05958_CSD(1-sqrt6)_noSK'] = dict(Yh=csd(31.47, 2.28, np.pi * 1.24, 1 - s6)[0], el='P=emt,Ul,Y,noconj', names=['atm(N_a)', 'sol(N_s)'], tanb=10.0, tanb_src='not stated -> 10', susy=True,
        admission_note='Table 5 noSK; ma=31.47, mb=2.28, eta/pi=1.24; all pass but marginal: dm21 pred 7.275e-5 vs 7.42e-5 (diff 1.45 vs tol 1.49 in 1e-6 eV^2), dm31 diff 37.7 vs tol 40.5 (1e-6 eV^2). Unique element.')
    S['2312.09010_natural'] = dict(Yh=csd_flipped(31.47, 2.32, np.pi * 1.24, 1 + s6)[0], el='P=emt,Ul,Y,noconj', names=['atm(N_a)', 'sol(N_s)'], tanb=10.0, tanb_src='paper: tan beta = 10', susy=True,
        admission_note='Table 2 natural fit, M_e taken diagonal (off-diagonals only bounded <0.7, not given); ma=31.47, mb=2.32, eta/pi=1.24; all pass (max score 0.82); unique element. Note: same predictions printed as 2304.05958 noSK although mb differs (2.32 vs 2.28).')
    import adm_2103 as A
    for tag, key in (('LM1', '2103.16311_localmin1'), ('LM2', '2103.16311_localmin2')):
        inp = {k: v[0] for k, v in A.inputs_of(tag).items()}
        Yh, _ = A.build(inp)
        S[key] = dict(Yh=Yh, Ul=A.Ul(inp), el='P=emt,Ul,Y,conj', names=['atm(N_a)', 'sol(N_s)'], tanb=10.0, tanb_src='paper: tan beta = 10', susy=True,
            admission_note=f'Appendix B {tag} (Eq. B.7/B.8) with full Y_e = Y5 - 3 Y45 (phi=0.1), U_l from Y_e Y_e^dag (checked vs Eq. 51 at the global fit); ma fixed by dm21=7.42e-5 (Eq. 48 procedure); Table 6 lepton observables incl. rho all pass; unique element.')
    import adm_2309 as B9
    S['2309.15901_CSD(1+sqrt6)'] = dict(Yh=csd(2.2931 / 0.07317, 2.2931, np.pi * 1.2378, 1 + s6)[0], Ul=B9.Ul_of(B9.Yl(B9.P0)), el='P=emt,Ul*,Y,conj', names=['atm(N_A)', 'sol(N_B)'], tanb=5.0, tanb_src='paper: tan beta = 5 (GUT running)', susy=True,
        admission_note='Eq. 35: r=0.07317, beta=1.2378 read as beta/pi (radians reading gives chi2~1500); paper quotes only chi2~1.9; mb not given -> fitted to NuFit 5.2 w/ SK (2304.05958 Table 5 values) giving mb=2.293 meV, chi2=1.879. Only element with chi2~1.9 (U_l: 2.46, diagonal: 2.12). AMBIGUOUS admission basis (chi2 only).')
    import m1910 as M
    p = dict(ma=48.353, r1=0.705, eta1=0.066, r2=0.859, eta2=1.037)
    S['1910.03460_A4_3RHN'] = dict(Yh=M.A43(p)[0], el='P=emt,Ul,Y,conj', names=['atm', 'sol', 'dec'], tanb=None, tanb_src='SUSY 3RHN -> SM proxy, tan beta n/a', susy=False,
        admission_note='Eqs. 102-105; all quoted incl. alpha21, alpha31 pass, but s12, delta and Majorana phases only via large tolerance (a) (quasi-degenerate spectrum: s12 pred 0.2888 vs 0.310, tol 0.056). Unique element.')
    return S
def cp_status(Yb, n):
    out = {}
    for tag, M in (('bench', [1e10, 1e11, 1e12][:n]), ('swap', [1e11, 1e10, 1e12][:n])):
        Y = scan.Yphys(Yb, M); inv = cp_invariants(Y, M)
        em = epsilon_max(Y, M); DI = davidson_ibarra(min(M))
        out[tag] = dict(unflav=inv['unflav'], flav=inv['flav'], eps_max=em, DI=DI, eps_over_DI=em / DI)
    zero = all(v['eps_over_DI'] < 1e-12 for v in out.values())
    unfl0 = all(v['unflav'] < 1e-12 * max(v['flav'], 1e-300) for v in out.values())
    status = 'zero at tree level' if zero else ('flavoured only' if unfl0 else 'normal')
    return status, out
if __name__ == '__main__':
    keys = sys.argv[1:]
    S = case_specs()
    for key in (keys or list(S)):
        sp = S[key]
        prev = load(key)
        if prev and prev.get('leptogenesis_done'): print('skip', key); continue
        Yb = pick(sp['Yh'], sp['el'], sp.get('Ul'))
        o = observables(Yb @ Yb.T)
        status, cpd = cp_status(Yb, Yb.shape[1])
        meta = dict(key=key, admission='Admitted', element=sp['el'], admission_note=sp['admission_note'],
                    rebuilt_obs={k: o[k] for k in ('s12', 's13', 's23', 'delta', 'm1', 'm2', 'm3', 'rho2')},
                    tree_CP=status, cp_detail=cpd, susy=sp['susy'], tanb=sp['tanb'], tanb_src=sp['tanb_src'], heavy_states=sp['names'],
                    Yhat_admitted_basis_sqrt_meV=[[ [z.real, z.imag] for z in row] for row in Yb],
                    grid='log10 M1 from 8 step 0.25 to cap 2e16 on heaviest; ratios 1e-3..1e3 step ' + ('0.25' if sp['susy'] else '0.5 (two free ratios, PLAN S6)') + ', |x-1|<0.1 excluded; no paper-fixed ratio range')
        save(key, dict(meta, leptogenesis_done=False))
        if status == 'zero at tree level':
            save(key, dict(meta, leptogenesis='not run (zero at tree level)', leptogenesis_done=True)); continue
        if sp['susy']:
            out = scan.run_2rhn(key, Yb, sp['names'], sp['tanb'], meta)
        else:
            out = scan.run_3rhn(key, Yb, sp['names'], meta)
        out['leptogenesis_done'] = True
        save(key, out)
        print('DONE', key, flush=True)
