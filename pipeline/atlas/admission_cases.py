"""Every census case, specified for the uniform admission routine (admission.py).

Each Case rebuilds Yhat (sqrt(meV), m_nu = Yhat Yhat^T) in the paper's flavour basis from the inputs that the group
modules transcribed. Printed strings (for the (a) and (c) tolerances) are read from the modules' own source literals
with `ast` (so trailing zeros survive), or, where a module stores an expression (G1), typed here from the paper's
table, which is cited. Structural quantities fixed exactly by the model (modular-form alignments, residual-symmetry
U_l) and fitted charged-lepton matrices are not varied in (a); only the printed best-fit parameters are.
"""
import ast
import os
import numpy as np

from .admission import Case, Quoted as Q, half_unit
from .conventions import takagi, V
from . import a5, a5_new, g1, g2_g3, g4, g5_g6, g8_no, g8_io, g9_g11

HERE = os.path.dirname(__file__)
PI = np.pi
SQ = 1e6        # eV^2 -> meV^2


# ------------------------------------------------------------------------------------------------------------------
# source literals
# ------------------------------------------------------------------------------------------------------------------
def _lit(node, src):
    if isinstance(node, ast.Constant):
        return ast.get_source_segment(src, node)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        x = _lit(node.operand, src)
        return None if x is None else ('-' + x if isinstance(x, str) else x)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        a, b = _lit(node.left, src), _lit(node.right, src)
        if isinstance(a, str) and isinstance(b, str) and b.endswith('j'):
            im = b[:-1] if isinstance(node.op, ast.Add) else ('-' + b[:-1] if not b.startswith('-') else b[1:-1])
            return ('cplx', a, im)
        return None
    if isinstance(node, ast.Dict):
        return {_lit(k, src): _lit(v, src) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.Call) and getattr(node.func, 'id', None) == 'dict':
        return {kw.arg: _lit(kw.value, src) for kw in node.keywords}
    if isinstance(node, ast.Tuple):
        return tuple(_lit(e, src) for e in node.elts)
    if isinstance(node, ast.List):
        return [_lit(e, src) for e in node.elts]
    return None


def literals(module_file, name):
    src = open(os.path.join(HERE, module_file)).read()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == name for t in node.targets):
            return _lit(node.value, src)
    raise KeyError(name)


def strip(s):
    return s.strip("'\"") if isinstance(s, str) else s


# ------------------------------------------------------------------------------------------------------------------
# Yhat builders
# ------------------------------------------------------------------------------------------------------------------
def two_rhn(ya, ys, ma, r, eta):
    """m_nu = m_a ya ya^T + r m_a e^{i pi eta} ys ys^T (meV); Yhat columns (atm, sol) as TwoRHNModel (e^{i pi eta/2})."""
    ya = np.asarray(ya, complex); ys = np.asarray(ys, complex)
    return np.column_stack([np.sqrt(complex(ma)) * ya, np.sqrt(complex(r * ma)) * np.exp(1j * PI * eta / 2) * ys])


def sum_cols(ys, cs):
    """m_nu = sum_k c_k y_k y_k^T (meV), principal square roots (a column sign is a heavy re-signing)."""
    return np.column_stack([np.sqrt(complex(c)) * np.asarray(y, complex) for c, y in zip(cs, ys)])


def seesaw_yhat(D, R, s_meV):
    """m_nu = s D R^-1 D^T (meV): Takagi R = W diag(r) W^T -> Yhat = sqrt(s) D W* diag(r)^-1/2; heavy masses ~ r."""
    W, r = g9_g11.takagi_any(R)
    return np.sqrt(complex(s_meV)) * np.asarray(D, complex) @ W.conj() @ np.diag(1 / np.sqrt(r)), r


def obs_from_pred(pred, spec):
    """spec: list of (name, pred key, form) -> [Quoted], skipping missing keys and structural zeros."""
    out = []
    for name, k, form in spec:
        s = pred.get(k)
        if s is None:
            continue
        s = strip(s)
        if name in ('m1',) and float(s) == 0.0:
            continue                                 # m1 = 0 is structural in 2RHN models
        out.append(Q(name, s, form))
    return out


CASES = []


def add(**kw):
    CASES.append(Case(**kw))


def meta(**kw):
    d = dict(rhn=2, ratio_class='free', ratio_range=None, n_free=3, susy=True, tanb=10.0, labels=[], structure=None)
    d.update(kw)
    return d


# ==================================================================================================================
# G1 (CSD(1 +- sqrt6)); strings from the papers' tables (cited)
# ==================================================================================================================
ATM, SOLP, SOLM = g1.ATM, g1.SOL_P, g1.SOL_M


def _g1_mb(ys):
    """2211.00654: inputs r, beta/pi, m_b (meV); m_a = m_b / r."""
    def b(p, tr):
        return two_rhn(ATM, ys, p['mb'] / p['r'], p['r'], p['eta']), None
    return b


def _g1_ma(ys):
    """2304.05958, 2312.09010: inputs m_a, m_b (meV), eta/pi."""
    def b(p, tr):
        return two_rhn(ATM, ys, p['ma'], p['mb'] / p['ma'], p['eta']), None
    return b


def _g1_r(ys):
    """inputs m_a (meV), r = m_s/m_a, eta/pi."""
    def b(p, tr):
        return two_rhn(ATM, ys, p['ma'], p['r'], p['eta']), None
    return b


def _deg_obs(t12, t23, t13, d, dm21, dm3l, dm3l_name='dm31'):
    return [Q('s12', t12, 'deg'), Q('s23', t23, 'deg'), Q('s13', t13, 'deg'), Q('d', d, 'deg'),
            Q('dm21', dm21, 1e-5 * SQ), Q(dm3l_name, dm3l, 1e-3 * SQ)]


_T2211 = {   # Table 4: (r, beta/pi, m_b, chi2, Dm21, Dm31, t12, t23, t13, delta)
    ('CSD(1+sqrt6)', 'noSK'): ('0.076', '1.26', '2.33', '29.47', '7.19', '2.53', '34.29', '43.06', '8.78', '262'),
    ('CSD(1-sqrt6)', 'noSK'): ('0.073', '0.76', '2.23', '4.96', '7.45', '2.51', '34.34', '48.26', '8.55', '284'),
    ('CSD(1+sqrt6)', 'SK'): ('0.074', '1.24', '2.30', '1.87', '7.42', '2.51', '34.33', '42.03', '8.62', '257'),
    ('CSD(1-sqrt6)', 'SK'): ('0.077', '0.74', '2.33', '25.79', '7.15', '2.52', '34.28', '46.76', '8.82', '277'),
}
for (cs, data), t in _T2211.items():
    ys = SOLP if cs == 'CSD(1+sqrt6)' else SOLM
    add(key='2211.00654_%s_%s' % (cs, data), group='G1', paper='2211.00654', label='%s, %s fit' % (cs, data),
        build=_g1_mb(ys), inputs=dict(r=t[0], eta=t[1], mb=t[2]),
        quoted=_deg_obs(t[6], t[7], t[8], t[9], t[4], t[5]) + [Q('chi2', t[3])],
        meta=meta(structure='2211.00654|S4^3|%s' % cs, fit_set=('2211.00654', cs), chi2=float(t[3]),
                  designated=(data == 'SK' and cs == 'CSD(1+sqrt6)'), source='Table 4 (%s), Eqs. (14)-(15)' % data))

_T2304 = {'noSK': ('31.47', '2.28', '1.24', '6.3', '34.34', '48.31', '8.54', '284', '7.42', '2.510'),
          'SK': ('30.50', '2.32', '1.26', '26.61', '34.30', '46.98', '8.75', '278', '7.13', '2.520')}
for data, t in _T2304.items():
    add(key='2304.05958_CSD(1-sqrt6)_%s' % data, group='G1', paper='2304.05958', label='CSD(1-sqrt6), %s fit' % data,
        build=_g1_ma(SOLM), inputs=dict(ma=t[0], mb=t[1], eta=t[2]),
        quoted=_deg_obs(t[4], t[5], t[6], t[7], t[8], t[9], 'dm3l') + [Q('chi2', t[3])],
        meta=meta(structure='S4^3 orbifold (T2)^3/(Z4xZ2), moduli i, i+2, omega; Na^c(0,-4,0), Ns^c(-2,0,0)',
                  fit_set=('2304.05958', 'CSD(1-sqrt6)'), chi2=float(t[3]), designated=(data == 'noSK'),
                  source='Table 5 (%s), Eq. (39)' % data))

add(key='2312.09010_natural', group='G1', paper='2312.09010', label='natural fit (M_e diagonal, C7)',
    build=_g1_ma(SOLM), inputs=dict(ma='31.47', mb='2.32', eta='1.24'),
    quoted=_deg_obs('34.34', '48.31', '8.54', '284', '7.42', '2.510', 'dm3l') + [Q('chi2', '6.3')],
    meta=meta(structure='S4^3 orbifold (T2)^3/(Z4xZ2), moduli i, i+2, omega; Na^c(0,-4,0), Ns^c(-2,0,0)',
              labels=['paper-fit', 'GUT-scale (high-scale Yukawa, not run)', 'M_e off-diagonals set to zero (C7)'],
              fit_set=('2312.09010', 'natural'), chi2=6.3, designated=True, source='Table 2 natural fit, Eq. (31)'))
add(key='2312.09010_unrestricted', group='G1', paper='2312.09010',
    label='unrestricted fit (U_l-independent observables only: M_e not encoded)',
    build=_g1_ma(SOLM), inputs=dict(ma='31.47', mb='-2.28', eta='0.26'),
    quoted=[Q('dm21', '7.41', 1e-5 * SQ), Q('dm3l', '2.511', 1e-3 * SQ), Q('chi2', '1.56')],
    meta=meta(structure='S4^3 orbifold (T2)^3/(Z4xZ2), moduli i, i+2, omega; Na^c(0,-4,0), Ns^c(-2,0,0)',
              labels=['paper-fit', 'GUT-scale'], fit_set=('2312.09010', 'unrestricted'), chi2=1.56, n_free=7,
              source='Table 2 unrestricted fit'))

_T2601 = {'A': ('16.033', '30.991', '0.074', '0.750', '0.318', '0.02260', '0.544', '1.561', '1.544', '8.520', '50.362', '2.308'),
          'B': ('5.639', '31.092', '0.074', '1.247', '0.318', '0.02250', '0.454', '1.436', '0.461', '8.542', '50.347', '2.305')}


def _s4p_obs(t):
    return [Q('s12', t[4], 'sin2'), Q('s13', t[5], 'sin2'), Q('s23', t[6], 'sin2'), Q('d', t[7], 'pi'),
            Q('beta', t[8], 'pi'), Q('m2', t[9], 1.0), Q('m3', t[10], 1.0), Q('mbb', t[11], 1.0), Q('chi2', t[0])]


for c, t in _T2601.items():
    add(key='2601.09598_S4p_%s' % c, group='G1', paper='2601.09598', label="S4' case %s" % c,
        build=_g1_r(SOLM if c == 'A' else SOLP), inputs=dict(ma=t[1], r=t[2], eta=t[3]), quoted=_s4p_obs(t),
        meta=meta(structure="2601.09598|S4'|case %s" % c, source='Table 3, Eqs. (4.15)-(4.16)'))

add(key='2103.16311', group='G1', paper='2103.16311', label='best fit (Table 5)',
    build=_g1_r(SOLM), inputs=dict(ma='22.896', r='0.1374', eta='1.3330'), Ul=g1.UL_2103,
    quoted=[Q('s12', '0.30402', 'sin2'), Q('s13', '0.02219', 'sin2'), Q('s23', '0.57302', 'sin2'),
            Q('d', '197.01325', 'deg'), Q('m2', '8.61394', 1.0), Q('m3', '50.17078', 1.0), Q('mbb', '3.366', 1.0)],
    meta=meta(structure='2103.16311|S4 x SU(5)', ratio_class='natural-range', ratio_range=(1e-3, 1e-1),
              ratio_central=1e-2, n_free=22,
              labels=['paper-fit', 'GUT-scale (high-scale Yukawa, not run)', 'low predictivity (R11: 22)',
                      'M_R off-diagonal dropped as in the paper (diagonal by assumption, R12)'],
              source='Eqs. (41), (48)-(51), Tables 4-5'))
for i in (1, 2):
    add(key='2103.16311_localmin%d' % i, group='G1', paper='2103.16311', label='local minimum %d (Table 6)' % i,
        build=None, inputs={}, quoted=[], status='Not reproducible',
        status_reason='R4: U_l of the local minima is not printed, so they cannot be rebuilt',
        meta=meta(structure='2103.16311|S4 x SU(5)', n_free=22))

add(key='1910.03460_B', group='G1', paper='1910.03460', label='S4 case B (Table 4)',
    build=_g1_r(SOLM), inputs=dict(eta='0.758', ma='31.355', r='0.074'),
    quoted=[Q('s13', '0.0223', 'sin2'), Q('s12', '0.318', 'sin2'), Q('s23', '0.553', 'sin2'), Q('d', '-0.426', 'pi'),
            Q('beta', '-0.473', 'pi'), Q('m2', '8.610', 1.0), Q('m3', '50.264', 1.0), Q('mbb', '2.300', 1.0),
            Q('chi2', '0.609')],
    meta=meta(structure='1910.03460|S4|B', source='Table 4, Eq. (79)'))

for c in ('CSD(1+sqrt6)', 'CSD(1-sqrt6)'):
    add(key='2309.15901_%s' % c, group='G1', paper='2309.15901', label=c, build=None, inputs={}, quoted=[],
        status='Not reproducible',
        status_reason=('R6: no observable quoted (only chi2 ~ 1.9) and m_a not printed' if c == 'CSD(1+sqrt6)'
                       else 'R6: no fit point published'),
        meta=meta(structure='2309.15901|S4^3 x SU(5)|%s' % c, n_free=12, labels=['GUT-scale']))

# ==================================================================================================================
# G2 (TM1, two S4 moduli, 3 RHN) and G3
# ==================================================================================================================


def _g2_build(p, tr):
    roots = g2_g3.solve_m1(p['th'], p['a1'], p['a2'], p['d21'] * 1e-5, p['d31'] * 1e-3)
    if len(roots) != 1:
        raise ValueError('sum rule root not unique')
    MR, _ = g2_g3.MR_from_TM1(p['th'], p['a1'], p['a2'], roots[0])
    W, d = takagi(MR)
    Yraw = g2_g3.P23 @ W.conj() @ np.diag(1 / np.sqrt(d))          # sqrt(eV); m = -Yraw Yraw^T
    return 1j * Yraw * np.sqrt(1e3), d


G2_STRUCT = 'S4l x S4nu: tau_l = omega, tau_nu = tau_SU; L(3,1)(0,+2), nu^c(1,3)(0,-2), Dirac y_D P23'
add(key='2103.02633', group='G2', paper='2103.02633', label='SU(5) best fit (Eqs. 40-41)', build=_g2_build,
    inputs=dict(th='14.87', a1='119.97', a2='46.94', d21='7.073', d31='2.506'), Ul=g2_g3._Ul2103,
    quoted=[Q('s12', '34.353', 'deg'), Q('s23', '48.472', 'deg'), Q('s13', '8.522', 'deg'), Q('d', '285.55', 'deg'),
            Q('mlight', '0.0597', 1e3), Q('mbb', '0.0537', 1e3), Q('chi2', '4.515')],
    meta=meta(rhn=3, ratio_class='fixed', n_free=5, tanb=5.0, structure=G2_STRUCT,
              labels=['paper-fit', 'GUT-scale (high-scale Yukawa, not run)', 'low predictivity (5)'],
              source='Eqs. (20)-(24), (37), (40)-(41)'))
for k, src in (('1908.02770', 'Eqs. (37)-(42), (53); region-validated (NuFIT 4.0)'),
               ('2511.16348-C', 'Eqs. (42)-(47), Figs. 3-4; region-validated (NuFIT 6.0)')):
    add(key=k, group='G2', paper=k.split('-')[0], label='Model C (region)' if k.endswith('C') else 'region',
        build=None, inputs={}, quoted=[], status='region (P3)', status_reason='region-validated: see P3',
        meta=meta(rhn=3, ratio_class='fixed', n_free=5, structure=G2_STRUCT, labels=['low predictivity (5)',
                  'region-validated', 'representative point is a reproducer choice'], source=src))


def _g3_build(p, tr):
    c1, c2 = g2_g3._g3_columns(p['a1'], p['a2'], p['th'])
    mu1, mu2 = p['mu1'] * 1e3, p['mu2'] * 1e3                         # eV -> meV
    return np.column_stack([np.sqrt(mu1) * c1, np.sqrt(mu2) * c2]), np.array([1 / mu1, 1 / mu2])


add(key='1906.02208', group='G3', paper='1906.02208', label='best fit (Table 3 BF)', build=_g3_build,
    inputs=dict(a1='64.53', a2='20.38', th='43.01', mu1='0.00633', mu2='0.0114'),
    quoted=[Q('s12', '34.33', 'deg'), Q('s13', '8.61', 'deg'), Q('s23', '49.6', 'deg'), Q('d', '290', 'deg'),
            Q('m2', '0.00860', 1e3), Q('m3', '0.0502', 1e3), Q('mbb', '0.00206', 1e3), Q('chi2', '0.74')],
    meta=meta(ratio_class='natural-range', ratio_range=(0.1, 10.0), ratio_central=1.0, n_free=5,
              ratio_param='Dirac-coupling ratio g_A/g_B (R10); heavy-mass ratio follows',
              labels=['low predictivity (5)'], structure='1906.02208|S4^3|TM1 2RHN', source='Eqs. (54), (59)-(63), Table 3'))

# ==================================================================================================================
# G4 (TM2, two A4 moduli, 3 RHN, Dirac P23)
# ==================================================================================================================
G4_STRUCT = 'A4l x A4nu: tau_nu = i; L(3,1)(0,-2), nu^c(1,3)(0,+2), Dirac y_D P23, M_R = M0 A3 + g P23 + g\' R13'


def _p23_yhat(MR_eVinv):
    W, d = takagi(MR_eVinv)
    return 1j * g4.P23 @ W.conj() @ np.diag(1 / np.sqrt(d)) * np.sqrt(1e3), d


def _g4_2107(p, tr):
    return _p23_yhat(g4.mr_2107(p['th'], p['a1'], p['a2'], p['m1'], p['m3']))


for o, inp, q in (
        ('NO', dict(th='10.51', a1='-67.60', a2='-24.26', m1='0.0141', m3='0.0521'),
         [Q('s12', '35.72', 'deg'), Q('s23', '49.4', 'deg'), Q('s13', '8.56', 'deg'), Q('d', '224', 'deg'),
          Q('dm21', '7.42', 1e-5 * SQ), Q('dm31', '2.514', 1e-3 * SQ), Q('mbb', '0.0131', 1e3), Q('chi2', '9.41')]),
        ('IO', dict(th='10.56', a1='-95.56', a2='-38.93', m1='0.0546', m3='0.0236'),
         [Q('s12', '35.73', 'deg'), Q('s23', '48.4', 'deg'), Q('s13', '8.61', 'deg'), Q('d', '237', 'deg'),
          Q('dm21', '7.42', 1e-5 * SQ), Q('dm32', '-2.496', 1e-3 * SQ), Q('mbb', '0.0174', 1e3), Q('chi2', '12.2')])):
    add(key='2107.04042_%s' % o, group='G4', paper='2107.04042', label='%s fit (Table V)' % o, build=_g4_2107,
        inputs=inp, quoted=q,
        meta=meta(rhn=3, ratio_class='fixed', n_free=5, structure=G4_STRUCT, labels=['low predictivity (5)'],
                  source='Table V, Eqs. (50)-(57)'))

_T3 = literals('g4.py', '_T3')


def _g4_2401(c, o):
    Ul = g4._UL[c]

    def b(p, tr):
        MR = g4._mr_2401_scaled(p['gm'], p['gph'], p['gpm'], p['gpph'], p['ml'], sign=+1)   # as printed (R3)
        return _p23_yhat(MR)
    return b, Ul


for (c, o), (gg, ml, pr) in _T3.items():
    c, o = strip(c), strip(o)
    pr = {strip(k): v for k, v in pr.items()}
    b, Ul = _g4_2401(c, o)
    q = [Q('s12', pr['t12'], 'deg'), Q('s23', pr['t23'], 'deg'), Q('s13', pr['t13'], 'deg'), Q('d', pr['d'], 'deg'),
         Q('alpha', pr['al'], 1.0), Q('mbb', pr['mee'], 1e3), Q('a21', pr['a21'], 'deg'), Q('a31', pr['a31'], 'deg'),
         Q('H21', pr['r2'], 1.0), Q('H31', pr['r3'], 1.0), Q('chi2', pr['chi2'])]
    add(key='2401.17810_%s_%s' % (c, o), group='G4', paper='2401.17810', label='case %s, %s (Table 3, as printed)' % (c, o),
        build=b, inputs=dict(gm=gg[0], gph=gg[1], gpm=gg[2], gpph=gg[3], ml=ml), Ul=Ul, quoted=q,
        meta=meta(rhn=3, ratio_class='fixed', n_free=5, structure=G4_STRUCT, labels=['low predictivity (5)'],
                  source='Table 3, Eq. (37)'))

# ==================================================================================================================
# G5 (1910.03460 other cases) and G6 (2601.09598 S4' C, D)
# ==================================================================================================================
G5P, G5Q = literals('g5_g6.py', 'G5_PARAMS'), literals('g5_g6.py', 'G5_PRED')
G6P, G6Q = literals('g5_g6.py', 'G6_PARAMS'), literals('g5_g6.py', 'G6_PRED')
_PRED_SPEC = [('s12', 's12', 'sin2'), ('s13', 's13', 'sin2'), ('s23', 's23', 'sin2'), ('d', 'd', 'pi'),
              ('beta', 'beta', 'pi'), ('a21', 'alpha21', 'pi'), ('a31', 'alpha31', 'pi'), ('m1', 'm1', 1.0),
              ('m2', 'm2', 1.0), ('m3', 'm3', 1.0), ('mbb', 'mbb', 1.0), ('chi2', 'chi2', None)]


def _g56_build(name):
    def b(p, tr):
        if name in g5_g6.G5_PARAMS:
            d = g5_g6.build_g5(name, p)
        else:
            d = g5_g6.build_g6(name, p)
        return sum_cols(d['ys'], d['cs']), None
    return b


_G56_META = {
    'S4_A': dict(structure='1910.03460|S4|A'),
    'S4_C': dict(structure='1910.03460|S4|C'),
    'S4_W6': dict(structure='1910.03460|S4|W6', n_free=5, labels=['low predictivity (5)']),
    'S4_3RHN': dict(structure='1910.03460|S4|3RHN', rhn=3, n_free=5, labels=['low predictivity (5)']),
    'A4_2RHN': dict(structure='1910.03460|A4|2RHN', n_free=5, labels=['low predictivity (5)']),
    'A4_3RHN': dict(structure='1910.03460|A4|3RHN', rhn=3, n_free=5, labels=['low predictivity (5)']),
    'S4p_C': dict(structure="2601.09598|S4'|C"), 'S4p_D': dict(structure="2601.09598|S4'|D"),
}
_OUT_OF_SCOPE = {'S4_C': 'R8: tau_e = -1 is a cusp (SCOPE excludes cusps)',
                 'S4p_C': 'R8: tau_sol = 2 (or 0) is a cusp', 'S4p_D': 'R8: tau_sol = 2 (or 0) is a cusp'}
for name in ('S4_A', 'S4_C', 'S4_W6', 'S4_3RHN', 'A4_2RHN', 'A4_3RHN', 'S4p_C', 'S4p_D'):
    P, Pq = (G5P, G5Q) if name in g5_g6.G5_PARAMS else (G6P, G6Q)
    params = {strip(k): strip(v) for k, v in P["'%s'" % name].items()}
    pred = {strip(k): v for k, v in Pq["'%s'" % name].items()}
    Ul = list(g5_g6.make(name).Ul.values())[0]
    add(key=('1910.03460_' if name in g5_g6.G5_PARAMS else '2601.09598_') + name,
        group='G5' if name in g5_g6.G5_PARAMS else 'G6',
        paper='1910.03460' if name in g5_g6.G5_PARAMS else '2601.09598', label=name, build=_g56_build(name),
        inputs=params, quoted=obs_from_pred(pred, _PRED_SPEC), Ul=Ul,
        meta=meta(**_G56_META[name], source=g5_g6.make(name).eqs, out_of_scope=_OUT_OF_SCOPE.get(name)))

# ==================================================================================================================
# G7: A5 cases I-XIV (2601.09598)
# ==================================================================================================================
_A5_SPEC = [('s12', 's12', 'sin2'), ('s13', 's13', 'sin2'), ('s23', 's23', 'sin2'), ('d', 'd', 'pi'),
            ('beta', 'beta', 'pi'), ('m2', 'm2', 1.0), ('m3', 'm3', 1.0), ('mbb', 'mbb', 1.0)]


def _a5_build(model):
    def b(p, tr):
        return two_rhn(model.y_atm, model.y_sol, p['ma'], p['r'], p['eta']), None
    return b


_a5l = literals('a5.py', 'cases'); _a5l.update(literals('a5.py', 'cases_extra'))
_a5nl = literals('a5_new.py', 'cases')
for k in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV'):
    lit = _a5l["'%s'" % k] if "'%s'" % k in _a5l else _a5nl["'%s'" % k]
    mod = a5.MODELS[k] if k in a5.MODELS else a5_new.MODELS[k]
    pred = {strip(kk): v for kk, v in lit['pred'].items()}
    add(key='2601.09598_A5_%s' % k, group='G7', paper='2601.09598', label='A5 case %s' % k, build=_a5_build(mod),
        inputs=dict(ma=lit['ma'], r=lit['r'], eta=lit['eta']), quoted=obs_from_pred(pred, _A5_SPEC), Ul=mod.Ul,
        meta=meta(structure='2601.09598|A5|%s' % k, source='Table 5 (a5.py / a5_new.py)', a5_model=mod))

# ==================================================================================================================
# G8: Delta(96) (2607.07865) N1-N21, I1-I14
# ==================================================================================================================
for c in g8_no.CASES:
    t = g8_no.TABLE7_STR[c]; rl, G = g8_no.CASES[c][0], g8_no.CASES[c][1]
    va, vs = g8_no.dirac_vectors(c)

    def b(p, tr, va=va, vs=vs):
        return two_rhn(va, vs, p['ma'], p['r'], p['eta']), None
    add(key='2607.07865_%s' % c, group='G8', paper='2607.07865', label=c, build=b,
        inputs=dict(eta=t['eta'], ma=t['ma'], r=t['r']), Ul=g8_no.UL[(rl, G)],
        quoted=[Q('s13', t['s13'], 'sin2'), Q('s12', t['s12'], 'sin2'), Q('s23', t['s23'], 'sin2'),
                Q('d', t['d'], 'pi'), Q('beta', t['beta'], 'pi'), Q('m2', t['m2'], 1.0), Q('m3', t['m3'], 1.0),
                Q('mbb', t['mee'], 1.0), Q('chi2', t['chi2'])],
        meta=meta(structure='2607.07865|Delta(96)|%s' % c, source='Tables 3, 4, 6, 7, 10, 11 (%s)' % c))

_G8IO = literals('g8_io.py', 'TABLE7')


def _io_mbb_relation(t):
    """A7 relation (2607.07865 Eq. 4.14, m3 = 0): m_ee = c13^2 |c12^2 m1 + s12^2 m2 e^{i beta}|, with the paper's own
    s12, s13, m1, m2, beta varied over their printed rounding (all 32 corners)."""
    names = [t[5], t[4], t[9], t[10], t[8]]          # s12, s13, m1, m2, beta/pi

    def f():
        vals = []
        for sg in np.array(np.meshgrid(*[[-1, 1]] * 5)).T.reshape(-1, 5):
            s12, s13, m1, m2, be = [float(x) + si * half_unit(x) for x, si in zip(names, sg)]
            vals.append((1 - s13) * abs((1 - s12) * m1 + s12 * m2 * np.exp(1j * PI * be)))
        return [(min(vals), max(vals))]
    return f


for c in g8_io.CASES:
    t = [strip(x) for x in _G8IO[c]]; rl, G = g8_io.CASES[c][0], g8_io.CASES[c][1]
    va, vs = g8_io.alignment(g8_io.CASES[c][3]), g8_io.alignment(g8_io.CASES[c][4])

    def b(p, tr, va=va, vs=vs):
        return two_rhn(va, vs, p['ma'], p['r'], p['eta']), None
    add(key='2607.07865_%s' % c, group='G8', paper='2607.07865', label=c, build=b,
        inputs=dict(eta=t[0], ma=t[1], r=t[2]), Ul=g8_io.UL[(rl, G)],
        quoted=[Q('s13', t[4], 'sin2'), Q('s12', t[5], 'sin2'), Q('s23', t[6], 'sin2'), Q('d', t[7], 'pi'),
                Q('beta', t[8], 'pi'), Q('m1', t[9], 1.0), Q('m2', t[10], 1.0), Q('mbb', t[11], 1.0), Q('chi2', t[3])],
        relations=dict(mbb=_io_mbb_relation(t)),
        meta=meta(structure='2607.07865|Delta(96)|%s' % c, source='Tables 3, 4, 6, 7, 10, 11 (%s)' % c,
                  relation_mbb='Eq. (4.14): m_ee = c13^2 |c12^2 m1 + s12^2 m2 e^{i beta}| from the paper\'s own '
                               's12, s13, m1, m2, beta', bench_reproducer=g8_io.BENCH[c]))

# ==================================================================================================================
# G9 (1812.05620; 2511.16348 Model B), G10 (2212.10666), G11 (2111.05674)
# ==================================================================================================================


def _b1812(p, tr):
    D = np.column_stack([g9_g11.beta6(p['y1'], p['y2'], 1j * p['y3']), g9_g11.alpha6(p['y'])])
    m0 = D @ D.T
    ms = np.sqrt(np.abs(np.linalg.eigvalsh(m0 @ m0.conj().T)))
    s = np.sqrt(2.525e-3 / (ms[2] ** 2 - ms[0] ** 2)) * 1e3          # meV; scale fixed by Table VIII's Dm31 (C2)
    return np.sqrt(s) * D, None


def _rel_1812():
    """A7 relation: with the paper's alpha23 = 180 deg and delta = 270 deg (mu-tau reflection, CP-conserving Majorana
    phase) and m1 = 0, m_ee = |s12^2 c13^2 m2 +- s13^2 m3| (either sign reading of the printed phase), with the
    paper's own theta12, theta13, m2, m3 varied over their printed rounding."""
    vals = {+1: [], -1: []}
    for sg in np.array(np.meshgrid(*[[-1, 1]] * 4)).T.reshape(-1, 4):
        t12, t13, m2, m3 = [float(x) + si * half_unit(x) for x, si in zip(('33.82', '8.610', '8.597', '50.25'), sg)]
        a = np.sin(np.radians(t12)) ** 2 * np.cos(np.radians(t13)) ** 2 * m2; b = np.sin(np.radians(t13)) ** 2 * m3
        vals[+1].append(a + b); vals[-1].append(abs(a - b))
    return [(min(v), max(v)) for v in vals.values()]


_Q1812 = [Q('s12', '33.82', 'deg'), Q('s13', '8.610', 'deg'), Q('s23', '45.03', 'deg'), Q('d', '270.00', 'deg'),
          Q('dm21', '7.390', 1e-5 * SQ), Q('m2', '8.597', 1.0), Q('sum', '58.85', 1.0), Q('a23', '180', 'deg'),
          Q('mbb', '2.587', 1.0)]
for fit, inp in ((1, dict(y='-1.28', y1='0.66', y2='-1.05', y3='1.07')), (2, dict(y='-1.00', y1='-1.00', y2='-0.08', y3='0.08'))):
    add(key='1812.05620_fit%d' % fit, group='G9', paper='1812.05620', label='Table V fit %d' % fit, build=_b1812,
        inputs=inp, quoted=list(_Q1812), relations=dict(mbb=_rel_1812),
        meta=meta(n_free=4, tanb=5.0, structure='1812.05620|A4 SU(5) T2/Z2|tau=omega', M_bench=(1e10, 1e13),
                  heavy_names=('N_a', 'N_s'), ratio_natural_point=1e-3,
                  labels=['modulus + flavon tier', 'ratio free (R10); natural point M_a/M_s ~ 1e-3 (label)'],
                  relation_mbb='m_ee = |s12^2 c13^2 m2 +- s13^2 m3| (m1 = 0, CP-conserving alpha23 = 180 deg)',
                  source='Eqs. (39)-(43), Table V fit %d, Table VIII (m3, Dm31 fix the scale: not tested)' % fit))

add(key='2511.16348-B', group='G9', paper='2511.16348', label='Model B', build=None, inputs={}, quoted=[],
    status='Pending (R7)', status_reason='R7: region-validated; must reproduce Figs. 3-4 (not done); zero at tree level',
    meta=meta(rhn=3, ratio_class='fixed', n_free=5, structure='2511.16348|S4 + flavons|B',
              labels=['modulus + flavon tier', 'low predictivity (5)', 'region-validated']))
add(key='2511.16348-A', group='census', paper='2511.16348', label='Model A', build=None, inputs={}, quoted=[],
    status='Census only', status_reason='non-viable in its own paper (Sec. IV B)', meta=meta(rhn=3))
for o in ('NO', 'IO'):
    add(key='2212.10666-kN0_%s' % o, group='G10', paper='2212.10666', label='k_N = 0, %s (region)' % o, build=None,
        inputs={}, quoted=[], status='Not reproducible',
        status_reason='R7: ranges not reproduced (NO regions ~5x narrower; no IO point)',
        meta=meta(rhn=3, ratio_class='fixed', structure='2212.10666|A4 three moduli|kN=0',
                  labels=['region-validated', 'exactly degenerate heavy states (zero at tree level)']))

def _matrix_strings(h, which):
    src = open(os.path.join(HERE, 'g9_g11.py')).read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'T2111' for t in node.targets):
            d = node.value
            for k, v in zip(d.keys, d.values):
                if ast.literal_eval(k) == h:
                    for kw in v.keywords:
                        if kw.arg == which:
                            arr = kw.value.args[0]
                            return [[_lit(e, src) for e in row.elts] for row in arr.elts]
    raise KeyError((h, which))


for h in ('IH', 'NH'):
    t = g9_g11.T2111[h]
    mD_s, MN_s = _matrix_strings(h, 'mD'), _matrix_strings(h, 'MN')
    inputs = {}
    for nm, M, cells in (('mD', mD_s, [(i, j) for i in range(3) for j in (1, 2)]),
                         ('MN', MN_s, [(1, 1), (1, 2), (2, 2)])):
        for i, j in cells:
            x = M[i][j]
            if isinstance(x, tuple) and x and x[0] == 'cplx':
                inputs['%s%d%d_re' % (nm, i, j)] = x[1]; inputs['%s%d%d_im' % (nm, i, j)] = x[2]
            elif x is not None and float(x) != 0.0:
                inputs['%s%d%d_re' % (nm, i, j)] = x
    k2_s = {'IH': '3.79e-21', 'NH': '1.25e-22'}[h]
    inputs['k2'] = k2_s
    mD0, MN0 = t['mD'].copy(), t['MN'].copy()

    def b(p, tr, mD0=mD0, MN0=MN0):
        mD = np.array(mD0, complex); MN = np.array(MN0, complex)
        for k, v in p.items():
            if k.startswith('mD') or k.startswith('MN'):
                nm, i, j, part = k[:2], int(k[2]), int(k[3]), k[5:]
                M = mD if nm == 'mD' else MN
                z = M[i, j]
                M[i, j] = complex(v, z.imag) if part == 're' else complex(z.real, v)
                if nm == 'MN' and i != j:
                    MN[j, i] = MN[i, j]
        kappa_meV = np.sqrt(p['k2']) * 1e12
        if tr:                                     # Y vs Y^T: the full 3 x 3 Dirac matrix transposed, all three states
            Yh, r = seesaw_yhat(mD.T, MN, kappa_meV)
            return Yh, r
        return seesaw_yhat(mD[:, 1:], MN[1:, 1:], kappa_meV)
    pr = t['pred']
    q = [Q('s12', {'IH': '0.561', 'NH': '0.520'}[h], 'sin'), Q('s23', {'IH': '0.735', 'NH': '0.759'}[h], 'sin'),
         Q('s13', {'IH': '0.153', 'NH': '0.146'}[h], 'sin'), Q('d', {'IH': '284', 'NH': '211'}[h], 'deg'),
         Q('a21', {'IH': '352', 'NH': '128'}[h], 'deg'), Q('datm', {'IH': '2.43', 'NH': '2.47'}[h], 1e-3 * SQ),
         Q('dm21', {'IH': '7.84', 'NH': '7.94'}[h], 1e-5 * SQ), Q('sum', {'IH': '97.9', 'NH': '58.6'}[h], 1.0),
         Q('mbb', {'IH': '47.5', 'NH': '3.17'}[h], 1.0)]
    add(key='2111.05674_%s' % h, group='G11', paper='2111.05674', label='%s benchmark (Table %s)' % (h, 'V' if h == 'IH' else 'IV'),
        build=b, inputs=inputs, quoted=q, Ul=g9_g11.Ul_2111(t['Me']), transpose=True,
        meta=meta(n_free=16, susy=False, tanb=None, structure='2111.05674|A4 tau=i + DM + B-L',
                  heavy_names=('N_a', 'N_b'),
                  labels=['extended sector (DM X_R, gauged B-L)', 'low predictivity (16): lean mode',
                          'indicative row', 'run as 2RHN (2DME); M1 = lightest active state (R13)',
                          "Z'/B-L washout not modelled (R13)", 'alpha21 not matched (flag, R2)'],
                  source='Sec. II B, D; Eqs. (II.14), (II.17)-(II.19); Table %s' % ('V' if h == 'IH' else 'IV')))
