import numpy as np
from scipy.optimize import minimize_scalar
from lib import observables, convention_set
from models import csd, s6
eF, eT = 1.224e-2, 4.877e-2
def Yl(p):
    c = lambda m, ph: m * np.exp(1j * ph)
    return np.array([[c(p['yee'], 2.48) * eF**3, 0, 0],
                     [c(1.0000, 2.62) * eF**2 * eT, c(p['ymm'], -0.389) * eF**2, 0],
                     [c(1.0000, 0.495) * eF * eT**2, c(4.0000, 0.490) * eF * eT, c(p['ytt'], 1.31) * eF]])
P0 = dict(yee=1.0740, ymm=2.9497, ytt=0.54344)
def Ul_of(Y):
    w, U = np.linalg.eigh(Y @ Y.conj().T); return U[:, np.argsort(w)]
# NuFit 5.2 with SK (as printed in 2304.05958 Table 5 / 2312.09010): value, +sig, -sig
NF = {'t12': (33.41, .75, .72), 't23': (42.2, 1.1, .9), 't13': (8.58, .11, .11), 'delta': (232, 36, 26), 'dm21': (74.1, 2.1, 2.0), 'dm31': (2507, 26, 27)}
def chi2(o):
    s = 0
    for k, (v, up, dn) in NF.items():
        x = o[k]
        if k == 'delta': d = (x - v + 180) % 360 - 180
        else: d = x - v
        s += (d / (up if d > 0 else dn))**2
    return s
def chi2_fit(Yb):
    f = lambda lmb: chi2(observables(np.exp(lmb) * (Yb @ Yb.T)))
    r = minimize_scalar(f, bounds=(np.log(0.5), np.log(3)), method='bounded')
    return r.fun, np.exp(r.x)
def run(r, b, bunit_pi=True, verbose=True):
    Yh, _ = csd(1 / r, 1.0, np.pi * b if bunit_pi else b, 1 + s6)   # mb = 1 (scale fitted)
    U = Ul_of(Yl(P0))
    out = []
    for lab, Yb in convention_set(Yh, U):
        c, mb = chi2_fit(Yb)
        o = observables(mb * Yb @ Yb.T)
        out.append((c, lab, mb, o))
    out.sort(key=lambda t: t[0])
    if verbose:
        for c, lab, mb, o in out[:4]:
            print('  chi2 %.3f %s mb %.4f t12 %.2f t23 %.2f t13 %.2f d %.1f dm21 %.2f dm31 %.0f' % (c, lab, mb, o['t12'], o['t23'], o['t13'], o['delta'], o['dm21'], o['dm31']))
    return out
if __name__ == '__main__':
    print('U_l |.|:\n', np.round(np.abs(Ul_of(Yl(P0))), 4))
    print('beta in units of pi:'); run(0.07317, 1.2378)
    print('beta in radians:'); run(0.07317, 1.2378, bunit_pi=False)
    print('no U_l (diagonal) for comparison:')
    Yh, _ = csd(1 / 0.07317, 1.0, np.pi * 1.2378, 1 + s6)
    for lab, Yb in convention_set(Yh)[:2]:
        print(lab, chi2_fit(Yb))
    # a-term: vary r by +-0.0005e-2, beta by +-0.00005, Yl inputs negligible
    for dr in (-5e-6, 5e-6):
        print('r var', dr, run(0.07317 + dr, 1.2378, verbose=False)[0][:2])
    for db in (-5e-5, 5e-5):
        print('b var', db, run(0.07317, 1.2378 + db, verbose=False)[0][:2])
