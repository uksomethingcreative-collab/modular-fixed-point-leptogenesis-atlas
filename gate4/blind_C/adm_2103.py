import numpy as np, re
from admit import admission, summarize
from m2103 import Ystruct, s6
from lib import observables
RAW = {
 'GLOBAL': "a1 54.7737 .05954 a2 61.1089 1.01548 b1 2.2516 .004161 b2 2.1808 .9956 a1p 54.4400 1.05652 a2p 55.7477 .02208 b1p 2.2924 1.01751 b2p 2.1003 1.9799 e .5470 1.05092 ep .1625 1.9962",
 'LM1': "a1 54.6783 .04920 a2 56.3682 1.005474 b1 2.3851 .003877 b2 1.9880 .9795 a1p 57.8501 1.02773 a2p 58.1969 .01443 b1p 2.2578 1.00004372 b2p 2.0927 1.9788 e .5067 1.08775 ep .1507 .2359",
 'LM2': "a1 54.8850 .05932 a2 60.1485 1.0321 b1 2.1891 .004274 b2 2.1371 .9949 a1p 55.9912 1.03818 a2p 56.1061 .02192 b1p 2.2935 1.01113 b2p 2.04182 1.9794 e .5201 1.01137 ep .1631 .04043"}
EXTRA = {'GLOBAL': ('.3494', '.1374', '1.3330'), 'LM1': ('.3441', '.1357', '1.3321'), 'LM2': ('.3510', '.1405', '1.3325')}
def unit(s):
    s = s.lstrip('-'); return 10.0**(-(len(s.split('.')[1]) if '.' in s else 0))
def inputs_of(tag):
    t = RAW[tag].split(); inp = {}
    for i in range(0, len(t), 3):
        inp[t[i] + '_m'] = (float(t[i + 1]), unit(t[i + 1])); inp[t[i] + '_p'] = (float(t[i + 2]), unit(t[i + 2]))
    for k, s in zip(('gp', 'r', 'eta'), EXTRA[tag]): inp[k] = (float(s), unit(s))
    return inp
def c(p, k): return p[k + '_m'] * np.exp(1j * np.pi * p[k + '_p'])
def Ye(p):
    return Ystruct(c(p, 'a1'), c(p, 'a2'), c(p, 'b1'), c(p, 'b2'), c(p, 'e'), 1.0) - 3 * Ystruct(c(p, 'a1p'), c(p, 'a2p'), c(p, 'b1p'), c(p, 'b2p'), c(p, 'ep'), p['gp'])
def Ul(p):
    Y = Ye(p); w, U = np.linalg.eigh(Y @ Y.conj().T); return U[:, np.argsort(w)]
DM21 = 74.2   # meV^2, ma fixed by this (paper Eq. 48)
def build(p):
    va = np.array([0, 1, -1], complex); vs = np.array([1, 1 - s6, 1 + s6], complex)
    Y = np.column_stack([va, np.sqrt(p['r'] * np.exp(1j * np.pi * p['eta'])) * vs])
    o = observables(Y @ Y.T); ma = np.sqrt(DM21 / o['dm21'])
    return np.sqrt(ma) * Y, np.ones(2)
QUOTED = {
 'GLOBAL': dict(s12=(0.30402, 1e-5), s13=(0.02219, 1e-5), s23=(0.57302, 1e-5), delta=(197.01325, 1e-5), dm31=(2517.11, 0.01), rho_deg=(17.68308, 1e-5), m2=(8.61394, 1e-5), m3=(50.17078, 1e-5), mbb=(3.366, 0.001)),
 'LM1': dict(s12=(0.30721, 1e-5), s13=(0.02231, 1e-5), s23=(0.58286, 1e-5), delta=(158.22542, 1e-5), dm31=(2498.89, 0.01), rho_deg=(9.21346, 1e-5), m2=(8.61394, 1e-5), m3=(49.98889, 1e-5)),
 'LM2': dict(s12=(0.31340, 1e-5), s13=(0.02242, 1e-5), s23=(0.57132, 1e-5), delta=(154.42225, 1e-5), dm31=(2516.57, 0.01), rho_deg=(7.13008, 1e-5), m2=(8.61394, 1e-5), m3=(50.16546, 1e-5))}
if __name__ == '__main__':
    import sys
    for tag in sys.argv[1:]:
        inp = inputs_of(tag)
        res, els = admission(build, inp, QUOTED[tag], Ul_fn=Ul)
        print('==', tag, 'passing:', summarize(res))
        for r in sorted(res, key=lambda r: max(abs(r['obs'][q]['diff']) / r['obs'][q]['tol'] for q in r['obs']))[:3]:
            print(' ', r['label'], r['passes'])
            for q, d in r['obs'].items():
                print('    %-8s pred %.6g quoted %.6g diff %.3g tol %.3g (a %.3g) %s' % (q, d['pred'], d['quoted'], d['diff'], d['tol'], d['a'], d['pass_']))
