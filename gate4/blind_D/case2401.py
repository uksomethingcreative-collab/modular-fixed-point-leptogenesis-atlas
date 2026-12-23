"""2401.17810 (Zhang, Zhou) two A4 modular symmetries, TM2; Table 3 benchmarks (as printed)."""
import numpy as np, json
from common import *
from admission import admit, wrap
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
Pc = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)
A = np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]], complex)
Bm = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)
Cm = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
TAB = {  # case: (g abs, g phase, g' abs, g' phase, quoted ...)
 'A_NO': dict(ga=5.08, gp=6.04, hga=.005, hgp=.005, gpa=1.42, gpp=3.49, th12=35.72, th23=49.28, th13=8.58, delta=134, alpha=0.0295, ml=0.0126, mee=0.0139, a21=354.9, a31=209.8, r2=3.386, r3=4.101, Ul='1'),
 'B_NO': dict(ga=1.76, gp=3.31, gpa=2.46, gpp=5.97, th12=35.72, th23=49.11, th13=8.57, delta=228, alpha=0.0295, ml=0.0108, mee=0.0022, a21=183.6, a31=335.8, r2=3.706, r3=4.732, Ul='P2'),
 'C_NO': dict(ga=1.39, gp=2.37, gpa=2.66, gpp=3.28, th12=35.72, th23=49.35, th13=8.58, delta=225, alpha=0.0296, ml=0.0030, mee=0.0036, a21=319.8, a31=248.6, r2=5.497, r3=16.527, Ul='P'),
 'A_IO': dict(ga=3.91, gp=1.81, gpa=0.37, gpp=5.48, th12=35.73, th23=49.44, th13=8.60, delta=224, alpha=-0.0297, ml=0.0658, mee=0.0759, a21=313.6, a31=105.5, r2=1.005, r3=1.256, Ul='1'),
 'B_IO': dict(ga=0.78, gp=0.15, gpa=1.63, gpp=3.99, th12=35.73, th23=49.57, th13=8.59, delta=222, alpha=-0.0298, ml=0.0329, mee=0.0517, a21=303.0, a31=329.5, r2=1.011, r3=1.818, Ul='P2'),
 'C_IO': dict(ga=1.92, gp=6.23, gpa=5.55, gpp=5.74, th12=35.73, th23=49.60, th13=8.59, delta=222, alpha=-0.0297, ml=0.0231, mee=0.0535, a21=1.6, a31=157.9, r2=1.012, r3=2.384, Ul='P'),
}
def MRS(p):
    g = p['ga']*np.exp(1j*p['gp']); gp = p['gpa']*np.exp(1j*p['gpp'])
    return A + g*Bm + gp*Cm
def build(p):
    """M_nu = -M_D M_R^-1 M_D^T, M_D = P23 (y_D v_u = 1), M0 = 1; overall scale set later from m_lightest."""
    return -P23 @ np.linalg.inv(MRS(p)) @ P23.T
def Ulmat(c):
    return {'1': np.eye(3), 'P': Pc, 'P2': Pc@Pc}[c]
def majorana(m):
    """Majorana phases alpha21, alpha31 (deg) in the convention m = U diag U^T, U = P_l U_PDG diag(1,e^{i a21/2},e^{i a31/2})."""
    o = observables(m)
    H = m@m.conj().T; ev, U = np.linalg.eigh(H)
    order = [0, 1, 2] if o['ordering'] == 'NO' else [1, 2, 0]
    U = U[:, order]
    D = U.T.conj()@m@U.conj()      # = diag(m_i e^{i phi_i}) when m = U D U^T
    ph = np.angle(np.diag(D)); Uf = U*np.exp(0.5j*ph)   # now m = Uf diag(|m|) Uf^T
    # remove left phases using PDG: make Ue1, Ue2 real positive, Umu3, Utau3 real positive -> remaining col phases
    t12, t13, t23, d = np.radians([o['th12'], o['th13'], o['th23'], o['delta']])
    s12, c12, s13, c13, s23, c23 = np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)
    e = np.exp(1j*d)
    Upd = np.array([[c12*c13, s12*c13, s13/e], [-s12*c23-c12*s23*s13*e, c12*c23-s12*s23*s13*e, s23*c13],
                    [s12*s23-c12*c23*s13*e, -c12*s23-s12*c23*s13*e, c23*c13]])
    # Uf = Pl Upd Pn: Pl_a = ratio on row a, Pn_i on columns; use invariants
    # a21/2 = arg(Uf_e2 / Uf_e1) - arg(Upd_e2/Upd_e1); a31/2 = arg(Uf_e3/Uf_e1) - arg(Upd_e3/Upd_e1)
    a21 = 2*(np.angle(Uf[0, 1]/Uf[0, 0]) - np.angle(Upd[0, 1]/Upd[0, 0]))
    a31 = 2*(np.angle(Uf[0, 2]/Uf[0, 0]) - np.angle(Upd[0, 2]/Upd[0, 0]))
    return np.degrees(a21) % 360, np.degrees(a31) % 360
def make_obsfn(case):
    q = TAB[case]
    def f(m):
        o = observables(m)
        k = q['ml']/o['mlight']; o = observables(m*k)
        o['alpha'] = o['dm21']/o['dm31'] if o['ordering'] == 'NO' else o['dm21']/o['dm32']
        # heavy-mass ratios from the Takagi values of M_R (M_D is a permutation)
        return o
    return f
def heavy(p):
    W, s, _ = takagi(MRS(p)); return s[1]/s[0], s[2]/s[0]
if __name__ == '__main__':
    allres = {}
    for case, q in TAB.items():
        prm = dict(ga=q['ga'], gp=q['gp'], gpa=q['gpa'], gpp=q['gpp'], ml=q['ml'])
        half = dict(ga=.005, gp=.005, gpa=.005, gpp=.005)
        quoted = dict(th12=(q['th12'], .005, 'angle'), th23=(q['th23'], .005, 'angle'), th13=(q['th13'], .005, 'angle'),
                      delta=(q['delta'], .5, 'phase'), alpha=(q['alpha'], .00005, 'ratio'), mee=(q['mee'], .00005, 'mass'))
        # scale from m_lightest: its rounding enters (a) through a scale input
        def build_s(p, case=case):
            m = build(p); o = observables(m); return m*(p['ml']/o['mlight'])
        def obsfn(m, case=case):
            o = observables(m)
            o['alpha'] = o['dm21']/o['dm31'] if o['ordering'] == 'NO' else o['dm21']/o['dm32']
            return o
        half_s = dict(half); half_s['ml'] = .00005
        el = admit(build_s, prm, half_s, quoted, obsfn, Ul=Ulmat(q['Ul']))
        want = case.split('_')[1]
        passing = [e for e in el if e['passed'] and e['ordering'] == want]
        r2, r3 = heavy(prm)
        print(case, 'ordering ok elements:', [e['label'] for e in el if e['ordering'] == want][:1], 'passing:', [e['label'] for e in passing])
        best = min([e for e in el if e['ordering'] == want] or el, key=lambda e: sum(abs(r['diff'])/r['tol'] for r in e['obs'].values()))
        print('   best', best['label'], {k: (round(v['model'], 5), round(v['diff'], 5), round(v['tol'], 5), v['ok']) for k, v in best['obs'].items()})
        mb = build_s(prm); B = Ulmat(q['Ul']).conj().T
        print('   heavy ratios model', round(r2, 4), round(r3, 4), 'paper', q['r2'], q['r3'])
        allres[case] = dict(elements=el, heavy=(r2, r3))
    json.dump(allres, open('results/_2401_admission_raw.json', 'w'), default=float, indent=1)
