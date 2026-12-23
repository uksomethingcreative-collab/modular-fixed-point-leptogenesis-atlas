import numpy as np, sys
from admit import admission, summarize, best_element
from models import csd, csd_flipped, s6
def run(name, n, r, bpi, mb, Q, flipped=False, ma=None, units=None):
    if ma is None:
        inputs = {'r': (r, units.get('r', 0.001)), 'bpi': (bpi, units.get('bpi', 0.01)), 'mb': (mb, units.get('mb', 0.01))}
        build = lambda p: csd(p['mb'] / p['r'], p['mb'], np.pi * p['bpi'], n)
    else:
        inputs = {'ma': (ma, units['ma']), 'bpi': (bpi, units['bpi']), 'mb': (mb, units['mb'])}
        f = csd_flipped if flipped else csd
        build = lambda p: f(p['ma'], p['mb'], np.pi * p['bpi'], n)
    res, els = admission(build, inputs, Q)
    print('==', name, 'passing:', summarize(res))
    b, sc = best_element(res)
    print('  best', b['label'], 'score', round(sc, 3))
    for q, d in b['obs'].items():
        print('   %-6s pred %.5g quoted %.5g diff %.3g tol %.3g (a %.3g c %.3g b %.3g) %s' % (q, d['pred'], d['quoted'], d['diff'], d['tol'], d['a'], d['c'], d['b'], d['pass_']))
    return res, els
# observables in meV, meV^2
def Q(m2, m3, t12, t23, t13, d, mb):
    return {'dm21': (m2 * 10, 0.1), 'dm31': (m3 * 1000, 10), 't12': (t12, 0.01), 't23': (t23, 0.01), 't13': (t13, 0.01), 'delta': (d, 1), 'mbb': (mb, 0.01)}
if __name__ == '__main__':
    U = {}
    run('2211 CSD(1+s6) SK', 1 + s6, 0.074, 1.24, 2.30, Q(7.42, 2.51, 34.33, 42.03, 8.62, 257, 2.30), units=U)
    run('2211 CSD(1-s6) SK', 1 - s6, 0.077, 0.74, 2.33, Q(7.15, 2.52, 34.28, 46.76, 8.82, 277, 2.33), units=U)
    run('2211 CSD(1-s6) noSK', 1 - s6, 0.073, 0.76, 2.23, Q(7.45, 2.51, 34.34, 48.26, 8.55, 284, 2.23), units=U)
    run('2211 CSD(1+s6) noSK [not mine, calibration]', 1 + s6, 0.076, 1.26, 2.33, Q(7.19, 2.53, 34.29, 43.06, 8.78, 262, 2.33), units=U)
