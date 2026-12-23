import numpy as np
from admit import admission, summarize
from lib import observables, convention_set
import m1910 as M
def u(s): return 10.0**(-len(s.split('.')[1]))
def inp(**kw): return {k: (float(v), u(v)) for k, v in kw.items()}
CASES = {
 'B': (M.B, inp(ma='31.355', r='0.074', eta='0.758'), dict(s13=(0.0223, 1e-4), s12=(0.318, 1e-3), s23=(0.553, 1e-3), delta_pi=(-0.426 % 2, 1e-3), m2=(8.610, 1e-3), m3=(50.264, 1e-3), mbb=(2.300, 1e-3), rho2_pi=(-0.473 % 2, 1e-3)), -0.473),
 'S4_W6': (M.S4W6, inp(ma='20.362', r1='0.826', eta1='-0.588', r2='0.427', eta2='0.062'), dict(s13=(0.0224, 1e-4), s12=(0.310, 1e-3), s23=(0.563, 1e-3), delta_pi=(-0.413 % 2, 1e-3), rho2_pi=(0.556 % 2, 1e-3), m2=(8.597, 1e-3), m3=(50.279, 1e-3)), 0.556),
 'A4_2RHN': (M.A42, inp(ma='2.090', r1='0.982', eta1='1.354', r2='0.385', eta2='1.683'), dict(s13=(0.0224, 1e-4), s12=(0.310, 1e-3), s23=(0.563, 1e-3), delta_pi=(-0.399 % 2, 1e-3), rho2_pi=(-0.124 % 2, 1e-3), m2=(8.597, 1e-3), m3=(50.279, 1e-3)), -0.124),
 'S4_3RHN': (M.S43, inp(ma='16.629', r1='0.150', r2='0.877', eta1='1.313', eta2='0.787'), dict(s13=(0.0224, 1e-4), s12=(0.310, 1e-3), s23=(0.563, 1e-3), delta_pi=(-0.635 % 2, 1e-3), m1=(3.830, 1e-3), m2=(9.411, 1e-3), m3=(50.425, 1e-3), a21_pi=(0.813 % 2, 1e-3), a31_pi=(-0.547 % 2, 1e-3)), (0.813, -0.547)),
 'A4_3RHN': (M.A43, inp(ma='48.353', r1='0.705', eta1='0.066', r2='0.859', eta2='1.037'), dict(s13=(0.0224, 1e-4), s12=(0.310, 1e-3), s23=(0.563, 1e-3), delta_pi=(-0.353 % 2, 1e-3), m1=(72.207, 1e-3), m2=(72.717, 1e-3), m3=(87.988, 1e-3), a21_pi=(-0.676 % 2, 1e-3), a31_pi=(-1.551 % 2, 1e-3)), (-0.676, -1.551)),
}
def run(tag):
    f, inputs, Q, maj = CASES[tag]
    build = lambda p: f(p)[:2]
    res, els = admission(build, inputs, Q)
    print('==', tag, 'passing:', summarize(res))
    srt = sorted(range(len(res)), key=lambda i: max(abs(res[i]['obs'][q]['diff']) / res[i]['obs'][q]['tol'] for q in Q))
    for i in srt[:3]:
        r = res[i]; lab, Yb, Mm = els[i]
        o = observables(Yb @ Yb.T)
        a21 = (o['rho2'] - o['rho1']) % 360; a31 = (-o['rho1']) % 360
        print(' ', r['label'], r['passes'], 'Majorana: rho2/pi=%.3f a21/pi=%.3f a31/pi=%.3f (quoted %s)' % (((o['rho2'] + 180) % 360 - 180) / 180, ((a21 + 180) % 360 - 180) / 180, ((a31 + 180) % 360 - 180) / 180, maj))
        for q, d in r['obs'].items():
            print('    %-8s pred %.6g quoted %.6g diff %.3g tol %.3g (a %.3g) %s' % (q, d['pred'], d['quoted'], d['diff'], d['tol'], d['a'], d['pass_']))
    return res, els
if __name__ == '__main__':
    import sys
    for t in sys.argv[1:]: run(t)
