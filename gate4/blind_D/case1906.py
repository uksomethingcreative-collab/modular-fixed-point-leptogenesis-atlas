"""1906.02208 (de Medeiros Varzielas, King, Zhou), multiple modular S4^3, TM1; Table 3 BF."""
import numpy as np, json
from common import *
from admission import admit
P = dict(a1=64.53, a2=20.38, tR=43.01, mu1=0.00633, mu2=0.0114)
HALF = dict(a1=.005, a2=.005, tR=.005, mu1=.000005, mu2=.00005)
def cols(p):
    c = np.cos(np.radians(p['tR']))*np.exp(1j*np.radians(p['a1'])); s = np.sin(np.radians(p['tR']))*np.exp(1j*np.radians(p['a2']))
    c1 = np.array([-c, 2*w**2*c+s, 2*w*c-s]); c2 = np.array([-s.conjugate(), 2*w**2*s.conjugate()-c.conjugate(), 2*w*s.conjugate()+c.conjugate()])
    return c1, c2
def build(p):
    c1, c2 = cols(p); return p['mu1']*np.outer(c1, c1)+p['mu2']*np.outer(c2, c2)
def build63(p):   # Eq. (63) written out, as a check of Eq. (62)
    c = np.cos(np.radians(p['tR']))*np.exp(1j*np.radians(p['a1'])); s = np.sin(np.radians(p['tR']))*np.exp(1j*np.radians(p['a2']))
    A = np.array([[1, -2*w**2, -2*w], [-2*w**2, 4*w, 4], [-2*w, 4, 4*w**2]])
    B = np.array([[0, 0, 0], [0, 1, -1], [0, -1, 1]])
    C = np.array([[0, -1, 1], [-1, 4*w**2, 2j*np.sqrt(3)], [1, 2j*np.sqrt(3), -4*w]])
    mu1, mu2 = p['mu1'], p['mu2']
    return (mu1*c**2+mu2*s.conjugate()**2)*A+(mu1*s**2+mu2*c.conjugate()**2)*B+(mu1*c*s-mu2*c.conjugate()*s.conjugate())*C
QUOTED = dict(th12=(34.33, .005, 'angle'), th13=(8.61, .005, 'angle'), th23=(49.6, .05, 'angle'), delta=(290, .5, 'phase'),
              m2=(0.00860, .000005, 'mass'), m3=(0.0502, .00005, 'mass'), mee=(0.00206, .000005, 'mass'))
if __name__ == '__main__':
    print('eq62 vs eq63 max diff', np.max(np.abs(build(P)-build63(P))))
    el = admit(build, P, HALF, QUOTED, observables)
    passing = [e['label'] for e in el if e['passed'] and e['ordering'] == 'NO']
    print('passing', passing)
    for e in el:
        if e['P'] in ('emt',):
            print(e['label'], {k: (round(v['model'], 5), round(v['diff'], 5), round(v['tol'], 5), v['ok']) for k, v in e['obs'].items()})
    json.dump(el, open('results/_1906_admission_raw.json', 'w'), default=float, indent=1)
