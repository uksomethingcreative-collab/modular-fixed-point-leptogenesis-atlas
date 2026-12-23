"""2212.10666 k_N = 0 model (type-I, singlet-like N^c with M_R = Lambda (1 + P23-type)); region validation."""
import numpy as np, json
from common import *
def L(z, N=200):
    q = np.exp(2j*np.pi*z); n = np.arange(1, N+1)
    return 2j*np.pi*(1/24 - np.sum(n*q**n/(1-q**n)))
def Y2(t):
    a, b, c = L(t/3), L((t+1)/3), L((t+2)/3)
    y1 = 1j/(2*np.pi)*(a+b+c-27*L(3*t))
    y2 = -1j/np.pi*(a+w**2*b+w*c)
    y3 = -1j/np.pi*(a+w*b+w**2*c)
    return np.array([y1, y2, y3])
TAU = {'tau1': w, 'tau2': 1j, "tau2'": -0.5+0.5j, "tau2''": 0.5+0.5j, 'tau3': 1j*50}
def mlep(tl, lam):
    y1, y2, y3 = Y2(TAU[tl]); C = np.array([[y1, y3, y2], [y2, y1, y3], [y3, y2, y1]])
    return np.diag(lam)@C
def Ul_of(tl, lam):
    m = mlep(tl, lam); ev, U = np.linalg.eigh(m.conj().T@m); return U, np.sqrt(ev)
def mD(tn, g, ph):
    y1, y2, y3 = Y2(TAU[tn]); g1 = 1.0; g2 = g*np.exp(1j*ph)
    return np.array([[2*g1*y1, (-g1+g2)*y3, (-g1-g2)*y2], [(-g1-g2)*y3, 2*g1*y2, (-g1+g2)*y1], [(-g1+g2)*y2, (-g1-g2)*y1, 2*g1*y3]])
MR = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)
def mnu(tn, g, ph, T=False):
    D = mD(tn, g, ph); D = D.T if T else D
    return -D@np.linalg.inv(MR)@D.T
RANGES = {'NO': dict(th12=(31.61, 36.27), th23=(40.3, 52.4), th13=(8.22, 8.99), r=(0.026, 0.033)),
          'IO': dict(th12=(31.61, 36.27), th23=(40.6, 52.5), th13=(8.27, 9.03), r=(0.026, 0.033))}
def allowed(m, mo):
    o = observables(m)
    if o['ordering'] != mo: return False, o
    ms = sorted([o['m1'], o['m2']]); m3 = o['m3']
    r = o['dm21']/abs(m3**2-(o['m1']**2+o['m2']**2)/2); o['r'] = r
    R = RANGES[mo]
    ok = all(R[k][0] <= o[k] <= R[k][1] for k in ('th12', 'th23', 'th13')) and R['r'][0] <= r <= R['r'][1]
    return ok, o
if __name__ == '__main__':
    print('Y(i)/Y1', Y2(1j)/Y2(1j)[0], ' expected (1, 1-sqrt3, -2+sqrt3)')
    print('Y(w)/Y1', Y2(w)/Y2(w)[0], ' expected (1, w, -w^2/2)')
    print("Y(-.5+.5i)", Y2(-0.5+0.5j)/Y2(-0.5+0.5j)[0], "Y(.5+.5i)", Y2(0.5+0.5j)/Y2(0.5+0.5j)[0])
    print('MR eigen |M|', np.abs(np.linalg.eigvals(MR)))
