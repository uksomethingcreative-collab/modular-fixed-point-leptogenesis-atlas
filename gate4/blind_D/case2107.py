"""2107.04042 (de Medeiros Varzielas, Lourenco) two modular A4, TM2, type-I; Table V NO best fit."""
import numpy as np, json
from common import *
from admission import admit
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
UTBM = np.array([[np.sqrt(2/3), np.sqrt(1/3), 0], [-np.sqrt(1/6), np.sqrt(1/3), -np.sqrt(1/2)], [-np.sqrt(1/6), np.sqrt(1/3), np.sqrt(1/2)]])
P = dict(t=10.51, a1=-67.60, a2=-24.26, m1=0.0141, m3=0.0521)
HALF = dict(t=.005, a1=.005, a2=.005, m1=.00005, m3=.00005)
def MR(p, sgn=-1):
    t, a1, a2 = np.radians([p['t'], p['a1'], p['a2']]); M1, M3 = sgn/p['m1'], sgn/p['m3']
    a = M1*np.cos(t)**2*np.exp(2j*a1)+M3*np.sin(t)**2*np.exp(-2j*a2)
    b = M1*np.sin(t)**2*np.exp(2j*a2)+M3*np.cos(t)**2*np.exp(-2j*a1)
    c = 0.5*(M1*np.exp(1j*(a1+a2))-M3*np.exp(-1j*(a1+a2)))*np.sin(2*t)
    mid = (a-b)/2+np.sqrt(3)*c
    X = np.array([[a, 0, c], [0, mid, 0], [c, 0, b]])
    return UTBM@X@UTBM.T
def build(p):   # M_nu = -M_D M_R^-1 M_D^T, M_D = P23 (y_D v_u = 1)
    return -P23@np.linalg.inv(MR(p))@P23.T
def buildT(p): return build(p)   # M_D symmetric: Y^T identical
QUOTED = dict(th12=(35.72, .005, 'angle'), th23=(49.4, .05, 'angle'), th13=(8.56, .005, 'angle'), delta=(224, .5, 'phase'),
              dm21=(7.42e-5, .005e-5, 'ratio'), dm31=(2.514e-3, .0005e-3, 'ratio'), mee=(0.0131, .00005, 'mass'))
if __name__ == '__main__':
    el = admit(build, P, HALF, QUOTED, observables)
    passing = [e['label'] for e in el if e['passed'] and e['ordering'] == 'NO']
    print('passing', passing)
    best = min(el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
    print(best['label'], {k: (round(v['model'], 6), round(v['diff'], 6), round(v['tol'], 6), v['ok']) for k, v in best['obs'].items()})
    W, s, chk = takagi(MR(P)); Y = P23@W.conj()
    YY = Y.conj().T@Y
    out = dict(key='2107.04042_NO', paper='2107.04042', case='NO fit (Table V)',
               model_notes='two modular A4, tau_l = tau_T (diagonal charged leptons), tau_nu = i; M_D = y_D v_u P23 (3 RH neutrinos); '
                           'M_R rebuilt from Eq. (56) with M_i = -y_D^2 v_u^2/m_i and the printed theta, alpha1, alpha2, m1, m3',
               admission='Admitted' if passing else 'Not reproducible', passing_elements=passing,
               admission_table=dict(label=best['label'], obs=best['obs']),
               heavy_masses_rel=list(s/s[0]),
               tree_CP='zero at tree level' if passing else 'not assessed',
               cp_screen=dict(YdY_offdiag_max=float(np.max(np.abs(YY-np.diag(np.diag(YY))))), YdY_diag=list(np.diag(YY).real),
                              note='Y = P23 W* is unitary, Y^dagger Y = 1: every eps^(i)_ab vanishes (Dirac matrix proportional to a unitary matrix)'),
               leptogenesis='not run (zero at tree level)')
    save(out['key'], out); print(out['admission'], out['cp_screen'])
