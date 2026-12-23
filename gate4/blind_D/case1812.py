"""1812.05620 (de Anda, King, Perdomo), Table V fits 1 and 2: admission + CP screen + leptogenesis."""
import numpy as np, sys, json
from common import *
from admission import admit

FITS = {'fit1': dict(y=-1.28, y1=0.66, y2=-1.05, y3=1.07, yNs=1., yNa=1., xi=0.1, v2=0.01),
        'fit2': dict(y=-1.00, y1=-1.00, y2=-0.08, y3=0.08, yNs=1., yNa=1., xi=0.2, v2=0.04)}
HALF = {'y': .005, 'y1': .005, 'y2': .005, 'y3': .005}   # fitted inputs (2 decimals)
DM31 = 2.525e-3   # paper Table VIII (used to set the free overall scale <xi>)

def vecs(p):
    y, y1, y2, y3 = p['y'], p['y1'], p['y2'], 1j*p['y3']
    al = y*np.array([-1, 2*w**2, 2*w])
    be = np.array([2*y2+y3*(2*w**2-2*w), y1+y2*(4*w+1)-y3, y1+y2*(4*w**2+1)+y3])
    return be, al

def m_literal(p):
    """Eq. (43) with the printed xi~, v~2, y^N (overall v_u^2/<xi> dropped)."""
    be, al = vecs(p)
    return p['v2']**2/(p['xi']*p['yNa'])*np.outer(be, be) + p['xi']**2/p['yNs']*np.outer(al, al)

def m_effective(p):
    """y, y1, y2, y3 read as the effective low-energy parameters of Eq. (43) (prefactors absorbed)."""
    be, al = vecs(p)
    return np.outer(be, be) + np.outer(al, al)

def obsfn(m):
    o = observables(m); k = np.sqrt(DM31/o['dm31'])
    o = observables(m*k); o['k'] = k
    return o

QUOTED = dict(th12=(33.82, .005, 'angle'), th13=(8.610, .0005, 'angle'), th23=(45.03, .005, 'angle'),
              delta=(270.00, .005, 'phase'), dm21=(7.390e-5, .0005e-5, 'ratio'), m2=(8.597e-3, .0005e-3, 'mass'),
              m3=(50.25e-3, .005e-3, 'mass'), summ=(58.85e-3, .005e-3, 'mass'), mee=(2.587e-3, .0005e-3, 'mass'))

def a7_mee():
    """A7: m_ee from the paper's own printed m2, m3, angles, delta and alpha23 = 180 deg (m1 = 0)."""
    t12, t13, d = np.radians([33.82, 8.610, 270.0]); m2, m3 = 8.597e-3, 50.25e-3
    a = m2*np.sin(t12)**2*np.cos(t13)**2; b = m3*np.sin(t13)**2
    # relative phase of the two terms: alpha23 - 2 delta (PDG, Majorana phases on columns), or alpha23 alone
    opts = {'alpha23-2delta': abs(a + b*np.exp(1j*(np.pi - 2*d))), 'alpha23': abs(a + b*np.exp(1j*np.pi)),
            'alpha23+2delta': abs(a + b*np.exp(1j*(np.pi + 2*d)))}
    return opts

if __name__ == '__main__':
    report = {}
    a7 = a7_mee()
    for key, p in FITS.items():
        R = dict(paper='1812.05620', case=f'Table V {key}', key=f'1812.05620_{key}', a7_mee_options=a7)
        for reading, bld in [('literal_eq43', m_literal), ('effective_params', m_effective)]:
            el = admit(bld, p, HALF, QUOTED, obsfn, drop=('mee',))
            el_nodrop = admit(bld, p, HALF, QUOTED, obsfn)
            R[reading] = dict(passing=[e['label'] for e in el if e['passed'] and e['ordering'] == 'NO'],
                              passing_without_A7=[e['label'] for e in el_nodrop if e['passed']],
                              elements=el)
            best = min(el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
            print(key, reading, 'pass:', R[reading]['passing'], '| no-drop pass:', R[reading]['passing_without_A7'])
            print('   closest', best['label'], {k: (round(v['model'], 6), round(v['diff'], 6), round(v['tol'], 6), v['ok']) for k, v in best['obs'].items()})
        report[key] = R
    print('A7 m_ee options from printed numbers:', a7)
    json.dump(report, open('results/_1812_admission_raw.json', 'w'), default=float, indent=1)
