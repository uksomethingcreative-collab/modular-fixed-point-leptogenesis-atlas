import numpy as np
from admit import admission, summarize, best_element
from models import csd_flipped, s6
from lib import observables, convention_set
xF, xT = 0.22, 0.41
vd = 174 / np.sqrt(1 + 10**2)
def Me(p):
    return np.array([[p['y11'] * xF**3, 0, 0],
                     [p['y21'] * xF**2 * xT, p['y22'] * xF**2, 0],
                     [p['y31'] * xF * xT**2, p['y32'] * xF * xT * np.exp(1j * np.pi * p['phi']), p['y33'] * xF]]) * vd
P = dict(y11=0.003, y21=0.05, y22=0.89, y31=0.04, y32=1.03, y33=-0.06, phi=1.33, ma=31.47, mb=-2.28, eta=0.26)
units = dict(y11=0.001, y21=0.01, y22=0.01, y31=0.01, y32=0.01, y33=0.01, phi=0.01, ma=0.01, mb=0.01, eta=0.01)
def Ul(p):
    M = Me(p); w, U = np.linalg.eigh(M @ M.conj().T); return U[:, np.argsort(w)]
print('charged lepton masses (GeV):', np.sqrt(np.linalg.eigvalsh(Me(P) @ Me(P).conj().T)))
print('|U_l|:\n', np.round(np.abs(Ul(P)), 3))
build = lambda p: csd_flipped(p['ma'], p['mb'], np.pi * p['eta'], 1 + s6)
Q = {'t12': (34.32, 0.01), 't23': (48.95, 0.01), 't13': (8.54, 0.01), 'delta': (253, 1), 'dm21': (74.1, 0.1), 'dm31': (2511, 1)}
inputs = {k: (P[k], units[k]) for k in P}
res, els = admission(build, inputs, Q, Ul_fn=Ul)
print('passing with M_e encoded:', summarize(res))
for r in sorted(res, key=lambda r: max(abs(r['obs'][q]['diff']) / r['obs'][q]['tol'] for q in Q))[:4]:
    print(r['label'], {q: (round(d['pred'], 2), round(d['tol'], 2), d['pass_']) for q, d in r['obs'].items()})
# without M_e
res2, _ = admission(build, {k: inputs[k] for k in ('ma', 'mb', 'eta')}, Q)
print('passing with diagonal M_e:', summarize(res2))
for r in sorted(res2, key=lambda r: max(abs(r['obs'][q]['diff']) / r['obs'][q]['tol'] for q in Q))[:2]:
    print(r['label'], {q: (round(d['pred'], 2), round(d['tol'], 2), d['pass_']) for q, d in r['obs'].items()})
# U_l-independent observables only
Qm = {k: Q[k] for k in ('dm21', 'dm31')}
res3, _ = admission(build, {k: inputs[k] for k in ('ma', 'mb', 'eta')}, Qm)
print('U_l-independent only (dm21, dm31): passing', summarize(res3))
