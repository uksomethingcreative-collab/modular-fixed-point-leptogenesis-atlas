"""Group G8a: the Delta(96) Modular Littlest Seesaw cases N1-N21 (normal ordering) of Hao, Yan, Liu and Li,
arXiv:2607.07865, as atlas models. Rebuilt by the G8a reproducer (models/reproducers/G8a.md).

One general encoder builds every case from the paper's tables (nothing is typed per case except a Table 6 row and a
Table 7 row):
  * Table 10: rho(S), rho(T) for 3_m, 3bar_m, 3hat_m (T-diagonal basis), rho of a word = product left to right;
  * Table 3: the triplet VVMF alignments at tau_S = i and tau_ST = omega (lowest and next-to-lowest weight), checked
    to be eigenvectors of rho(S) (eigenvalue i^k) and rho(ST) (eigenvalue e^{-i pi k/3}) as automorphy requires;
  * Table 11: the singlet contractions L x Y_atm/sol -> 1: 3 x 3bar (and 3bar x 3) gives a1b1+a2b2+a3b3, so v = Y;
    3hat x 3hat gives a1b1+a3b2+a2b3, so v = (Y1, Y3, Y2);
  * Table 4: U_l for G_l = Z3^ST (per rho_l) and Z8^T (identity);
  * Table 6: rho_l, G_l, P_l and the words/weights/fixed points of Y_atm and Y_sol;
  * Table 7: eta/pi, m_a (meV), r and the predictions.
Light matrix (Eq. 4.5): M_nu = m_a v_atm v_atm^T + r m_a e^{i pi eta} v_sol v_sol^T, M_R = diag(M_atm, M_sol)
(text below Eq. 4.4), two right-handed neutrinos.

Admitted convention (every case): conjugate the paper's M_nu, then rotate by the paper's U_l and P_l
(m = P_l U_l^dag M_nu^* U_l^* P_l^T, which is the paper's own U_PMNS = P_l U_l^dag U_nu with U_nu^T M_nu U_nu
diagonal, Eqs. 4.9, 4.13, read in our m = U d U^T convention). In TwoRHNModel's parametrisation (rotate, then
conjugate) this is U_l -> U_l^*, conj = True, perm = P_l, which is how it is stored (as g1.py does).

MODELS holds the 13 cases that pass the strict admission test (inputs varied by +-half their last digit).
PENDING holds the 8 cases (N5, N7, N9, N10, N13, N18, N20, N21) whose rebuild misses delta or beta by 0.53-0.83 deg,
inside the paper's own output rounding (delta/pi, beta/pi printed to 2 decimals, +-0.9 deg); they pass only if that
rounding is allowed. They stay out of MODELS until the human rules.

Heavy masses: M_R diagonal, both ratios free (PLAN Section 4: y_atm, y_sol absorb M_atm/M_sol, Eq. 4.6), so Yhat does
not depend on the heavy masses and yukawa(conv, M_atm, M_sol) gives the heavy-mass-basis i*Y at any scanned point.
The paper writes a superpotential (Eq. 4.1, H_u, H_d): supersymmetric, tan beta not stated -> 10 (PLAN). Fit at low
scale against NuFIT 6.1 with SK, no running.
"""
from dataclasses import dataclass
import re
import numpy as np
from .model import TwoRHNModel
from .conventions import V

pi = np.pi
w8 = np.exp(1j * pi / 4); w16 = np.exp(1j * pi / 8)
r2, r3 = np.sqrt(2.0), np.sqrt(3.0)
c8, s8, t8 = np.cos(pi / 8), np.sin(pi / 8), np.tan(pi / 8); ct8 = 1 / t8
q4 = 2 ** 0.25

# ---- Table 10 -------------------------------------------------------------------------------------------------
_S3 = 0.5 * np.array([[-1, r2, 1], [r2, 0, r2], [1, r2, -1]], complex)
_SH = 0.5 * np.array([[0, r2, r2], [r2, -1, 1], [r2, 1, -1]], complex)


def rep(name):
    """(rho(S), rho(T)) for '3m', '3bm' (3bar_m), '3hm' (3hat_m), m = 0, 1."""
    base, m = name[:-1], int(name[-1]); s = (-1) ** m
    T = {'3': [w8 ** 3, w8 ** 6, w8 ** 7], '3b': [w8 ** 5, w8 ** 2, w8], '3h': [1, w8 ** 2, w8 ** 6]}[base]
    return s * (_SH if base == '3h' else _S3), s * np.diag(T)


def rho(name, word):
    """rho(word), word like 'ST4ST' = S T^4 S T, product left to right; '' is the identity."""
    S, T = rep(name); M = np.eye(3, dtype=complex)
    for g, n in re.findall(r'([ST])(\d*)', word):
        M = M @ np.linalg.matrix_power(S if g == 'S' else T, int(n) if n else 1)
    return M


# ---- Table 3: (rep, weight, fixed point) -> alignment, overall factor omitted as in the paper ------------------
_Y = {('30', 6, 'S'): [1 + 2 ** .75, -r2, 1 - 2 ** .75], ('30', 6, 'ST'): [1j * ct8, -2 * w16 * c8, -1],
      ('31', 4, 'S'): [1 - q4, 2 ** .75, -1 - q4], ('31', 4, 'ST'): [1j * (r2 - r3), 2 * r2 * w16 ** 9 * np.sin(5 * pi / 24), ct8],
      ('3b0', 2, 'S'): [1 - q4, -r2, 1 + q4], ('3b0', 2, 'ST'): [1j * (r3 - r2), 2 * r2 * w16 ** 7 * np.sin(5 * pi / 24), ct8],
      ('3b1', 4, 'S'): [1 + 2 ** 1.25, -r2, 1 - 2 ** 1.25], ('3b1', 4, 'ST'): [1j * (r2 + r3), 2 * r2 * w16 ** 7 * np.cos(pi / 24), -ct8],
      ('3h1', 4, 'S'): [r2, t8, -ct8], ('3h1', 4, 'ST'): [2 * r2 * w16 ** 2 * np.cos(pi / 12), 1, -1j / np.tan(pi / 12)],
      ('3h0', 2, 'S'): [2, -ct8, -t8], ('3h0', 2, 'ST'): [2 * r2 * w16 ** 2 * np.sin(pi / 12), -1, 1j * np.tan(pi / 12)],
      ('30', 8, 'S'): [1, r2, 1], ('30', 8, 'ST'): [1j * (r2 + r3), 2 * r2 * w16 * np.cos(pi / 24), ct8],
      ('31', 6, 'S'): [1, r2, 1], ('31', 6, 'ST'): [1, 2j * w16 * s8, 1j * t8],
      ('3b0', 4, 'S'): [1, r2, 1], ('3b0', 4, 'ST'): [1j * (r2 + r3), 2 * r2 * w16 ** 7 * np.cos(pi / 24), -ct8],
      ('3b1', 6, 'S'): [1, r2, 1], ('3b1', 6, 'ST'): [1, -2 * w16 ** 3 * s8, -1j * t8],
      ('3h1', 6, 'S'): [r2, 1, 1], ('3h1', 6, 'ST'): [1, -w16 ** 6, w16 ** 2],
      ('3h0', 4, 'S'): [r2, 1, 1], ('3h0', 4, 'ST'): [2 * r2 * w16 ** 2 * np.cos(pi / 12), 1, -1j / np.tan(pi / 12)]}
YVEV = {k: np.array(v, complex) for k, v in _Y.items()}

# ---- Table 4 ---------------------------------------------------------------------------------------------------
_s24, _c24, _s524, _c524 = np.sin(pi / 24), np.cos(pi / 24), np.sin(5 * pi / 24), np.cos(5 * pi / 24)
UL = {('30', 'Z3'): np.array([[-1j * r2 * _s24, 1j * r2 * _c524, -1j * r2 * c8], [-w16, w16, w16],
                              [r2 * _c24, r2 * _s524, r2 * s8]]) / r3,
      ('3b0', 'Z3'): np.array([[1j * r2 * _s24, -1j * r2 * _c524, 1j * r2 * c8], [w16 ** 7, -w16 ** 7, -w16 ** 7],
                               [r2 * _c24, r2 * _s524, r2 * s8]]) / r3,
      ('3h0', 'Z3'): np.array([[-w16 ** -2, w16 ** -2, w16 ** -2],
                               [1j * r2 * np.sin(pi / 12), 1j * r2 * np.cos(pi / 12), -1j * r2 * np.cos(pi / 4)],
                               [r2 * np.cos(pi / 12), r2 * np.sin(pi / 12), r2 * np.cos(pi / 4)]]) / r3}
for _r in ('30', '3b0', '3h0'):
    UL[(_r, 'Z8')] = np.eye(3, dtype=complex)

# ---- Table 6 (NO rows): rho_l, G_l, P_l, (rep, word, weight, point) for Y_atm and Y_sol, fixed column |u| ----------
CASES = {
    'N1': ('30', 'Z3', '321', ('3b0', 'T6', 2, 'S'), ('3b0', 'T2', 4, 'S'), None),
    'N2': ('30', 'Z3', '321', ('3b0', 'ST4ST', 2, 'S'), ('3b0', 'T5', 4, 'S'), None),
    'N3': ('30', 'Z3', '312', ('3b0', 'T5', 4, 'S'), ('3b1', 'T7', 6, 'ST'), None),
    'N4': ('30', 'Z3', '312', ('3b0', 'T2', 4, 'S'), ('3b1', 'ST6ST2', 6, 'ST'), None),
    'N5': ('3b0', 'Z3', '321', ('30', 'T4', 6, 'ST'), ('31', 'ST2', 4, 'S'), None),
    'N6': ('3b0', 'Z3', '321', ('30', 'T4', 6, 'ST'), ('31', 'T2ST4', 4, 'S'), None),
    'N7': ('3h0', 'Z3', '321', ('3h0', 'T6ST6', 2, 'S'), ('3h0', 'T2', 4, 'S'), None),
    'N8': ('3h0', 'Z3', '321', ('3h0', 'ST5', 2, 'S'), ('3h0', 'T2ST3', 4, 'S'), None),
    'N9': ('30', 'Z8', '132', ('3b0', '', 2, 'ST'), ('3b1', 'TST5', 4, 'S'), (0.827, 0.290, 0.481)),
    'N10': ('30', 'Z8', '312', ('3b0', 'T4ST4', 2, 'ST'), ('3b1', 'ST', 4, 'S'), (0.827, 0.290, 0.481)),
    'N11': ('30', 'Z8', '312', ('3b0', 'ST4ST4', 2, 'ST'), ('3b1', 'T4ST', 4, 'S'), (0.818, 0.334, 0.468)),
    'N12': ('30', 'Z3', '231', ('3b1', 'T2ST5', 4, 'S'), ('3b1', 'T6', 6, 'ST'), (0.820, 0.295, 0.490)),
    'N13': ('30', 'Z3', '231', ('3b1', 'T2ST5', 4, 'S'), ('3b1', 'T7ST3', 6, 'ST'), (0.820, 0.295, 0.490)),
    'N14': ('3b0', 'Z3', '231', ('30', 'T2ST5', 6, 'S'), ('30', 'ST2', 8, 'ST'), (0.813, 0.380, 0.442)),
    'N15': ('3b0', 'Z3', '213', ('30', 'T2ST6', 6, 'S'), ('30', 'S', 8, 'ST'), (0.813, 0.442, 0.380)),
    'N16': ('3b0', 'Z8', '132', ('30', 'ST4', 6, 'S'), ('30', 'ST', 6, 'S'), (0.818, 0.314, 0.482)),
    'N17': ('3b0', 'Z8', '132', ('30', 'T2ST4', 6, 'S'), ('30', 'T3ST', 6, 'S'), (0.818, 0.314, 0.482)),
    'N18': ('3b0', 'Z8', '123', ('30', 'ST5', 8, 'S'), ('31', 'T4', 4, 'S'), (0.823, 0.454, 0.341)),
    'N19': ('3b0', 'Z8', '312', ('30', 'TST', 8, 'S'), ('31', 'T4ST4', 4, 'S'), (0.823, 0.341, 0.454)),
    'N20': ('3b0', 'Z8', '312', ('30', '', 6, 'ST'), ('31', 'T3ST4', 4, 'S'), (0.832, 0.371, 0.413)),
    'N21': ('3b0', 'Z8', '123', ('30', 'ST2', 6, 'ST'), ('31', 'T2', 4, 'S'), (0.832, 0.413, 0.371)),
}
TM1_COLUMN = (np.sqrt(2 / 3), 1 / np.sqrt(6), 1 / np.sqrt(6))   # N1-N8 (Table 6)

# ---- Table 7 (NO), as printed: eta/pi, m_a (meV), r, chi2_min, s13, s12, s23, delta/pi, beta/pi, m2, m3, m_ee (meV) ---
TABLE7 = '''N1 1.53 3.52 3.10 5.73 0.02247 0.3180 0.546 1.56 1.24 8.68 50.1 3.32
N2 0.469 3.53 3.08 5.15 0.02266 0.3179 0.457 1.44 0.757 8.66 50.2 3.33
N3 1.85 12.3 1.24 7.30 0.02205 0.3183 0.450 1.43 1.63 8.70 50.1 2.96
N4 1.66 12.2 1.25 5.76 0.02248 0.3180 0.555 1.58 0.362 8.69 50.1 2.98
N5 0.636 6.11 1.16 5.77 0.02255 0.3180 0.545 1.56 0.402 8.68 50.1 3.01
N6 0.863 6.10 1.17 5.10 0.02237 0.3181 0.457 1.44 1.60 8.67 50.2 2.98
N7 0.756 3.49 4.47 6.64 0.02293 0.3177 0.452 1.43 0.463 8.66 50.2 2.32
N8 1.24 3.47 4.52 5.70 0.02256 0.3179 0.554 1.57 1.53 8.68 50.2 2.31
N9 0.489 5.09 0.218 5.69 0.02237 0.3001 0.528 0.913 1.94 8.68 50.1 3.47
N10 1.34 5.10 0.218 4.42 0.02235 0.3001 0.528 1.09 0.0558 8.68 50.2 3.46
N11 1.41 5.33 0.151 4.58 0.02230 0.3151 0.568 1.34 2.00 8.69 50.1 2.30
N12 0.113 3.39 2.11 3.90 0.02242 0.3122 0.540 0.886 0.618 8.68 50.1 3.21
N13 1.39 3.39 2.11 1.70 0.02249 0.3121 0.540 1.12 1.38 8.68 50.2 3.21
N14 1.07 8.54 0.266 8.32 0.02259 0.3240 0.542 1.44 0.588 8.68 50.2 2.88
N15 1.43 8.55 0.265 8.55 0.02243 0.3241 0.460 1.56 1.41 8.68 50.1 2.87
N16 1.29 3.10 1.81 3.26 0.02259 0.3152 0.492 1.04 0.0500 8.68 50.1 3.74
N17 0.714 3.10 1.81 3.57 0.02258 0.3152 0.492 0.961 1.95 8.68 50.2 3.74
N18 0.449 4.23 1.71 5.91 0.02213 0.3067 0.451 1.65 1.25 8.69 50.1 2.69
N19 1.54 4.23 1.70 2.28 0.02242 0.3065 0.552 1.36 0.741 8.68 50.1 2.69
N20 1.19 3.29 1.37 8.21 0.02235 0.2925 0.460 1.37 1.02 8.67 50.2 3.38
N21 0.306 3.29 1.37 10.5 0.02238 0.2925 0.541 1.63 0.976 8.68 50.1 3.38'''
TABLE7_STR = {l.split()[0]: dict(zip('eta ma r chi2 s13 s12 s23 d beta m2 m3 mee'.split(), l.split()[1:]))
              for l in TABLE7.splitlines()}
TABLE7_VAL = {c: {k: float(v) for k, v in d.items()} for c, d in TABLE7_STR.items()}


def cg(rho_l, y):
    """L x Y -> singlet (Table 11): v = U_a Y."""
    return y[[0, 2, 1]] if rho_l.startswith('3h') else y


def dirac_vectors(case):
    """(v_atm, v_sol) of Eq. (4.4) in the paper's L basis."""
    rl, _, _, A, Sl, _ = CASES[case]
    va = cg(rl, rho(A[0], A[1]) @ YVEV[(A[0], A[2], A[3])])
    vs = cg(rl, rho(Sl[0], Sl[1]) @ YVEV[(Sl[0], Sl[2], Sl[3])])
    return va, vs


def paper_mnu(case, m_a=None, r=None, eta=None):
    """Eq. (4.5) in meV at Table 7's point unless given."""
    p = TABLE7_VAL[case]
    m_a = p['ma'] if m_a is None else m_a; r = p['r'] if r is None else r; eta = p['eta'] if eta is None else eta
    va, vs = dirac_vectors(case)
    return m_a * np.outer(va, va) + r * m_a * np.exp(1j * pi * eta) * np.outer(vs, vs)


def perm_of(label):
    """P_abc of Eq. (4.12) as an index permutation: P = eye(3)[perm]."""
    return tuple(int(ch) - 1 for ch in label)


def fixed_column(case):
    """|P_l U_l^dag v_fix| (Eqs. 4.7, 4.13): must equal Table 6's fixed column."""
    rl, G, Pl, _, _, _ = CASES[case]
    va, vs = dirac_vectors(case)
    vf = np.cross(va, vs); vf = vf / np.linalg.norm(vf)
    return np.abs(np.eye(3)[list(perm_of(Pl))] @ UL[(rl, G)].conj().T @ vf)


@dataclass
class G8Model(TwoRHNModel):
    admitted: tuple = ((0, 1, 2), True)
    status: str = 'admitted'                   # 'admitted' | 'pending ruling'
    ratio_class: str = 'free'
    ratio_range: tuple = None
    ratio_central: float = None
    labels: tuple = ()
    tan_beta: float = 10.0                     # not stated in the paper: PLAN default
    n_free: int = 3                            # m_a, r, eta
    notes: str = ''

    def basis(self):
        perm, conj = self.admitted
        for c in self.convention_scores():
            if tuple(c['perm']) == tuple(perm) and c['conj'] == conj:
                return c
        raise RuntimeError('admitted convention not found')

    def yhat(self):
        """Yhat = v Y diag(M)^(-1/2) (columns atm, sol), independent of the heavy masses; v = V as in A5."""
        ca, cs = self.columns(self.basis(), 1.0, 1.0)
        return V * np.column_stack([ca, cs]) / 1j

    def benchmark_yukawa(self, M_atm=1e12, M_sol=None):
        """Heavy-mass-basis i*Y and (M1, M2) at a reference point (ratios are free: M_sol = 0.1 M_atm by default)."""
        if M_sol is None:
            M_sol = 0.1 * M_atm
        return self.yukawa(self.basis(), M_atm, M_sol)


def _model(case, status):
    rl, G, Pl, _, _, _ = CASES[case]
    p = TABLE7_VAL[case]
    va, vs = dirac_vectors(case)
    pred = dict(s12=p['s12'], s13=p['s13'], s23=p['s23'], d=p['d'], beta=p['beta'], m2=p['m2'], m3=p['m3'],
                mbb=p['mee'], chi2=p['chi2'])
    return G8Model(name='2607.07865_' + case, y_atm=va, y_sol=vs, Ul=UL[(rl, G)].conj(), m_a=p['ma'], r=p['r'],
                   eta=p['eta'], pred=pred, admitted=(perm_of(Pl), True), status=status, tan_beta=10.0,
                   source='arXiv:2607.07865 Eqs. (4.4)-(4.5), (4.13); Tables 3, 4, 6, 7, 10, 11 (%s)' % case,
                   notes='rho_l=%s, G_l=%s, P_l=P%s' % (rl, G, Pl))


STRICT_ADMITTED = ('N1', 'N2', 'N3', 'N4', 'N6', 'N8', 'N11', 'N12', 'N14', 'N15', 'N16', 'N17', 'N19')
PENDING_RULING = ('N5', 'N7', 'N9', 'N10', 'N13', 'N18', 'N20', 'N21')

MODELS = {'2607.07865_' + c: _model(c, 'admitted') for c in STRICT_ADMITTED}
PENDING = {'2607.07865_' + c: _model(c, 'pending ruling') for c in PENDING_RULING}


def _check():
    """Table 3 alignments obey automorphy; fixed columns match Table 6; stored convention is best-scoring."""
    for (r, k, pt), v in YVEV.items():
        S, T = rep(r)
        M, lam = (S, 1j ** k) if pt == 'S' else (S @ T, np.exp(1j * pi / 3) ** (-k))
        assert np.linalg.norm(M @ v - lam * v) < 1e-12 * np.linalg.norm(v), (r, k, pt)
    for c in CASES:
        ref = CASES[c][5] or TM1_COLUMN
        assert np.allclose(fixed_column(c), ref, atol=6e-4), c
    for d in (MODELS, PENDING):
        for k, m in d.items():
            best = m.convention_scores()[0]
            assert (tuple(best['perm']), best['conj']) == (tuple(m.admitted[0]), m.admitted[1]), k
