"""2111.05674 (Kobayashi? / Okada et al.) A4 modular DM at tau = i; Table IV (NH) and V (IH) benchmarks."""
import numpy as np, json
from common import *
from admission import admit
D = {
 'NH': dict(Me=[[0.0586, 0, 0.00385+0.00943j], [-0.00718+0.00193j, 0.999, 0], [0, -0.00187+0.0347j, 0.000253]],
            mD=[[0, 0.0161, 0.0148-0.589j], [0, -0.324, 0.00542+0.00912j], [0, 0.158-0.0659j, 0.173]],
            MN=[[-0.00370, 0, 0], [0, -0.00700-0.0962j, 0.0808-0.137j], [0, 0.0808-0.137j, 0.224+0.00388j]],
            k2=1.25e-22, q=dict(datm=(2.47e-3, .005e-3, 'ratio'), dm21=(7.94e-5, .005e-5, 'ratio'), s12=(0.520, .0005, 'sin'),
                                s23=(0.759, .0005, 'sin'), s13=(0.146, .0005, 'sin'), delta=(211, .5, 'phase'),
                                summ=(58.6e-3, .05e-3, 'mass'), mee=(3.17e-3, .005e-3, 'mass'))),
 'IH': dict(Me=[[0.0594, 0, -0.00258+0.000803j], [-0.0242+0.00188j, 0.999, 0], [0, 0.0265+0.00177j, 0.000259]],
            mD=[[0, -0.185, 0.000992-0.0428j], [0, -0.201, 0.0278+0.00309j], [0, -0.000833+0.00434j, -0.238]],
            MN=[[0.00390, 0, 0], [0, 0.0592-0.0695j, -0.0116+0.00427j], [0, -0.0116+0.00427j, 0.0134-0.0735j]],
            k2=3.79e-21, q=dict(datm=(2.43e-3, .005e-3, 'ratio'), dm21=(7.84e-5, .005e-5, 'ratio'), s12=(0.561, .0005, 'sin'),
                                s23=(0.735, .0005, 'sin'), s13=(0.153, .0005, 'sin'), delta=(284, .5, 'phase'),
                                summ=(97.9e-3, .05e-3, 'mass'), mee=(47.5e-3, .05e-3, 'mass')))}
def half3(x): return 0.5*10**(np.floor(np.log10(abs(x)))-2) if x != 0 else 0.0
def params(d):
    p = {}
    for nm in ('mD', 'MN'):
        for i in range(3):
            for j in range(3):
                z = complex(d[nm][i][j]); p[f'{nm}{i}{j}r'] = z.real; p[f'{nm}{i}{j}i'] = z.imag
    p['k2'] = d['k2']; return p
def mats(p):
    mD = np.array([[p[f'mD{i}{j}r']+1j*p[f'mD{i}{j}i'] for j in range(3)] for i in range(3)])
    MN = np.array([[p[f'MN{i}{j}r']+1j*p[f'MN{i}{j}i'] for j in range(3)] for i in range(3)])
    MN = 0.5*(MN+MN.T); return mD, MN
def build(p):
    mD, MN = mats(p); k = np.sqrt(p['k2'])*1e9   # eV
    return k*mD[:, 1:]@np.linalg.inv(MN[1:, 1:])@mD[:, 1:].T
def buildT(p):
    mD, MN = mats(p); k = np.sqrt(p['k2'])*1e9
    return k*mD.T[:, 1:]@np.linalg.inv(MN[1:, 1:])@mD.T[:, 1:].T
def Ul_of(Me):
    Me = np.array(Me, complex); ev, U = np.linalg.eigh(Me@Me.conj().T); return U, np.sqrt(ev)
def obsfn(m):
    o = observables(m)
    o['datm'] = o['m3']**2 if o['ordering'] == 'NO' else o['m2']**2
    o['s12'] = np.sin(np.radians(o['th12'])); o['s23'] = np.sin(np.radians(o['th23'])); o['s13'] = np.sin(np.radians(o['th13']))
    return o
if __name__ == '__main__':
    for case, d in D.items():
        p = params(d)
        half = {k: half3(v) for k, v in p.items() if v != 0}
        Ul, mls = Ul_of(d['Me'])
        el = admit(build, p, half, d['q'], obsfn, Ul=Ul, buildT=buildT)
        want = 'NO' if case == 'NH' else 'IO'
        passing = [e['label'] for e in el if e['passed'] and e['ordering'] == want]
        print(case, 'charged lepton mass ratios', mls/mls.max(), 'passing', passing)
        best = min(el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
        print('  best', best['label'], {k: (round(v['model'], 6), round(v['diff'], 6), round(v['tol'], 6), v['ok']) for k, v in best['obs'].items()})
        json.dump(dict(elements=el, passing=passing), open(f'results/_2111_{case}_admission_raw.json', 'w'), default=float, indent=1)
