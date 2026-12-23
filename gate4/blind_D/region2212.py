import numpy as np, json, itertools
from common import *
from case2212 import *
CASES = {'NO': dict(tl='tau1', tn='tau2', lam=(0.0003, 1, 0.06), g=np.arange(2.0, 3.0001, 0.01), ph=np.arange(-0.30, 0.3001, 0.01)*np.pi,
                    paper=dict(g=(2.35, 2.68), ph_over_pi=(-0.07, 0.07))),
         'IO': dict(tl='tau1', tn='tau2', lam=(0.06, 0.0003, 1), g=np.arange(0.2, 1.0001, 0.01), ph=np.arange(-0.40, 0.4001, 0.01)*np.pi,
                    paper=dict(g=(0.35, 0.72), ph_over_pi=(-0.26, 0.26), note='Fig. 2: two islands, |phi| ~ 0.4-0.8 rad (0.13-0.25 pi)'))}
res = {}
for mo, c in CASES.items():
    Ul, mls = Ul_of(c['tl'], c['lam'])
    out = {}
    for T in (False, True):
        for (un, U), (pn, P) in itertools.product([('Ul', Ul), ('Ul*', Ul.conj())], zip(PERM_NAMES, PERMS)):
            B = P@U.conj().T; pts = []
            for g in c['g']:
                for ph in c['ph']:
                    m = B@mnu(c['tn'], g, ph, T)@B.T
                    ok, o = allowed(m, mo)
                    if ok: pts.append((g, ph/np.pi, o['delta']))
            lab = f"{'YT' if T else 'Y'}|{un}|P={pn}"
            if pts:
                a = np.array(pts)
                out[lab] = dict(n=len(pts), g=[a[:, 0].min(), a[:, 0].max()], ph_over_pi=[a[:, 1].min(), a[:, 1].max()],
                                delta=[a[:, 2].min(), a[:, 2].max()])
    res[mo] = dict(charged_lepton_mass_ratios=list(mls/mls.max()), regions=out, paper=c['paper'])
    print(mo, 'cl ratios', mls/mls.max())
    for k, v in out.items(): print('  ', k, v)
json.dump(res, open('results/_2212_region_raw.json', 'w'), default=float, indent=1)
