"""Group G8b: the inverted-ordering Delta(96) Modular Littlest Seesaw cases I1-I14 of Hao, Yan, Liu and Li,
arXiv:2607.07865 (Eq. 4.1-4.6, 4.12-4.13; Tables 3, 4, 6, 7, 9, 10, 11). Rebuilt by the G8b reproducer
(models/reproducers/G8b.md).

One general encoder, built from the paper's tables (no hand-written vectors):
  * Table 10: rho(S), rho(T) for 3_m, 3b_m (3b = complex conjugate of 3; the m = 1 copies carry (-1)^m per generator).
  * Table 3: the alignments Y_r^(k)(tau_S = i) and Y_r^(k)(tau_ST = omega) (the overall factor dropped, as the paper does).
  * Table 6: Y_atm = rho_r(gamma_atm) Y_r^(k_atm)(tau_0), Y_sol likewise (the paper omits the automorphy factor
    (c tau + d)^k; it is an overall phase of a column, absorbed in y_atm, y_sol, and eta is quoted for these vectors).
  * Table 11: the 3 x 3b -> 1 contraction is a1 b1 + a2 b2 + a3 b3, so v_atm = Y_atm, v_sol = Y_sol (U_a = U_s = 1).
  * Table 4: U_l for G_l = Z3^ST (rho_l = 3_0 or 3b_0) and Z8^T (U_l = 1); Eq. 4.12: P_l.
  * Eq. 4.5: M_nu = m_a (v_atm v_atm^T + r e^{i eta} v_sol v_sol^T), M_N = diag(M_atm, M_sol); Table 7: (eta, m_a, r).

Convention found by the admission search (all 14 cases, unique): the paper's own P_l with overall complex conjugation of
the paper's M_nu applied BEFORE the charged-lepton rotation (m -> B m* B^T, B = P_l U_l^dagger), as CONVENTIONS words it
("overall complex conjugation of m_nu"; "B acts as m_nu -> B m_nu B^T"). This differs from TwoRHNModel, which conjugates
after B; the two agree only when U_l is real (A5 cases). The paper diagonalises U_nu^T M_nu U_nu, i.e. its M_nu is our m*.

Admission status (rule test of PLAN Section 2, corners of the printed inputs): every quoted observable except m_bb is reproduced with one convention. The paper's IO m_bb column
(Table 7) cannot be reproduced and is inconsistent with the paper's own s12, s13, m1, m2, beta (it lies below the IO lower
bound for most cases), so strictly the cases are "not reproducible as printed". They are kept in PENDING_RULING, not
MODELS, until the human rules (see the report). Every heavy-mass ratio is FREE (PLAN Section 4).
"""
import itertools
import re
import numpy as np
from .model import TwoRHNModel
from .conventions import V, angles

PI = np.pi
w8 = np.exp(1j * PI / 4); w16 = np.exp(1j * PI / 8); r2 = np.sqrt(2.0); r3 = np.sqrt(3.0)
_S = 0.5 * np.array([[-1, r2, 1], [r2, 0, r2], [1, r2, -1]], complex)       # Table 10, 3_m and 3b_m (times (-1)^m)
_T = np.diag([w8 ** 3, w8 ** 6, w8 ** 7])                                    # Table 10, 3_m (times (-1)^m)


def rho(rep, word):
    """rho_rep(word) for rep in {'3_0','3_1','3b_0','3b_1'} and a word such as 'T4ST2' (Table 10)."""
    s = -1 if rep.endswith('1') else 1
    S, T = s * _S, s * (_T.conj() if rep.startswith('3b') else _T)
    M = np.eye(3, dtype=complex)
    for g, e in re.findall(r'([ST])(\d*)', word):
        M = M @ np.linalg.matrix_power(S if g == 'S' else T, int(e) if e else 1)
    return M


_c8 = 1 / np.tan(PI / 8)
ALIGN = {   # Table 3 (only the entries used by I1-I14)
    ('3b_1', 4, 'S'): np.array([1 + 2 ** 1.25, -r2, 1 - 2 ** 1.25], complex),
    ('3_1', 4, 'S'): np.array([1 - 2 ** 0.25, 2 ** 0.75, -1 - 2 ** 0.25], complex),
    ('3_0', 6, 'S'): np.array([1 + 2 ** 0.75, -r2, 1 - 2 ** 0.75], complex),
    ('3_0', 8, 'ST'): np.array([1j * (r2 + r3), 2 * r2 * w16 * np.cos(PI / 24), _c8], complex),
}
_s24, _c524, _cp8 = np.sin(PI / 24), np.cos(5 * PI / 24), np.cos(PI / 8)
_c24, _s524, _sp8 = np.cos(PI / 24), np.sin(5 * PI / 24), np.sin(PI / 8)
UL = {   # Table 4
    ('3_0', 'Z3ST'): np.array([[-1j * r2 * _s24, 1j * r2 * _c524, -1j * r2 * _cp8], [-w16, w16, w16],
                               [r2 * _c24, r2 * _s524, r2 * _sp8]]) / r3,
    ('3b_0', 'Z3ST'): np.array([[1j * r2 * _s24, -1j * r2 * _c524, 1j * r2 * _cp8], [w16 ** 7, -w16 ** 7, -w16 ** 7],
                                [r2 * _c24, r2 * _s524, r2 * _sp8]]) / r3,
    ('3_0', 'Z8T'): np.eye(3, dtype=complex), ('3b_0', 'Z8T'): np.eye(3, dtype=complex),
}


def perm_matrix(p):
    """Eq. 4.12: P_abc has row i with its 1 in column p[i] (P231 = [[0,1,0],[0,0,1],[1,0,0]])."""
    P = np.zeros((3, 3))
    for i, c in enumerate(p):
        P[i, int(c) - 1] = 1
    return P


# Table 6 (IO rows): rho_l, G_l, P_l, (rep, weight, fixed point, word) for Y_atm and Y_sol, fixed PMNS column moduli
CASES = {
 'I1': ('3_0', 'Z3ST', '132', ('3b_1', 4, 'S', 'T2ST2'), ('3b_1', 4, 'S', 'T4ST6'), (0.154, 0.693, 0.704)),
 'I2': ('3_0', 'Z3ST', '213', ('3b_1', 4, 'S', 'T3'), ('3b_1', 4, 'S', 'ST2ST'), (0.154, 0.704, 0.693)),
 'I3': ('3_0', 'Z3ST', '213', ('3b_1', 4, 'S', 'ST2'), ('3b_1', 4, 'S', 'T4'), (0.154, 0.704, 0.693)),
 'I4': ('3_0', 'Z3ST', '132', ('3b_1', 4, 'S', 'T4ST5'), ('3b_1', 4, 'S', 'T7ST4'), (0.149, 0.717, 0.681)),
 'I5': ('3_0', 'Z3ST', '123', ('3b_1', 4, 'S', 'T4'), ('3b_1', 4, 'S', 'T3'), (0.149, 0.681, 0.717)),
 'I6': ('3b_0', 'Z3ST', '231', ('3_0', 8, 'ST', 'ST5'), ('3_1', 4, 'S', 'T3ST'), (0.145, 0.687, 0.712)),
 'I7': ('3b_0', 'Z3ST', '132', ('3_0', 8, 'ST', 'TST7'), ('3_1', 4, 'S', 'TST'), (0.145, 0.687, 0.712)),
 'I8': ('3b_0', 'Z3ST', '213', ('3_0', 8, 'ST', 'T4'), ('3_1', 4, 'S', 'T3ST2'), (0.145, 0.712, 0.687)),
 'I9': ('3b_0', 'Z3ST', '213', ('3_0', 8, 'ST', 'T2'), ('3_1', 4, 'S', 'T5ST2'), (0.153, 0.699, 0.699)),
 'I10': ('3b_0', 'Z3ST', '132', ('3_0', 8, 'ST', 'T5'), ('3_1', 4, 'S', 'ST'), (0.153, 0.699, 0.699)),
 'I11': ('3b_0', 'Z3ST', '213', ('3_0', 8, 'ST', 'T4'), ('3_1', 4, 'S', 'T4ST6'), (0.145, 0.712, 0.687)),
 'I12': ('3b_0', 'Z8T', '312', ('3_0', 8, 'ST', 'T4'), ('3_1', 4, 'S', 'T4ST2'), (0.145, 0.681, 0.717)),
 'I13': ('3b_0', 'Z8T', '132', ('3_0', 6, 'S', 'T4ST2'), ('3_0', 8, 'ST', 'T5'), (0.151, 0.659, 0.737)),
 'I14': ('3b_0', 'Z8T', '321', ('3_0', 6, 'S', 'T4ST2'), ('3_0', 8, 'ST', 'ST4ST4'), (0.151, 0.737, 0.659)),
}
# Table 7 (IO): eta/pi, m_a (meV), r, chi2, s13, s12, s23, delta/pi, beta/pi, m1, m2, m_ee (meV)
TABLE7 = dict(
 I1=(1.86, 4.15, 0.988, 7.26, 0.02383, 0.3089, 0.493, 1.57, 1.93, 49.1, 49.8, 16.0),
 I2=(0.135, 4.15, 0.988, 7.89, 0.02383, 0.3086, 0.507, 1.43, 0.0735, 49.1, 49.8, 16.0),
 I3=(0.139, 4.14, 0.991, 7.85, 0.02383, 0.3087, 0.507, 1.60, 0.0762, 49.1, 49.8, 16.0),
 I4=(0.616, 3.84, 0.992, 6.70, 0.02228, 0.3103, 0.526, 1.24, 1.21, 49.1, 49.8, 13.8),
 I5=(1.38, 3.84, 0.992, 6.42, 0.02228, 0.3108, 0.474, 1.76, 0.787, 49.1, 49.8, 13.8),
 I6=(1.14, 2.63, 3.05, 10.8, 0.02108, 0.3087, 0.482, 1.36, 1.81, 49.1, 49.8, 15.2),
 I7=(1.68, 2.61, 3.09, 9.59, 0.02108, 0.3090, 0.482, 1.57, 1.82, 49.1, 49.8, 15.4),
 I8=(0.359, 2.63, 3.05, 10.8, 0.02108, 0.3091, 0.518, 1.64, 0.189, 49.1, 49.8, 14.6),
 I9=(1.74, 3.90, 3.06, 12.1, 0.02339, 0.3080, 0.500, 1.16, 0.488, 49.1, 49.8, 15.2),
 I10=(1.09, 3.90, 3.06, 12.6, 0.02339, 0.3079, 0.500, 1.84, 1.51, 49.1, 49.8, 15.9),
 I11=(1.15, 2.61, 3.09, 10.4, 0.02108, 0.3090, 0.518, 1.43, 0.184, 49.1, 49.8, 14.4),
 I12=(0.214, 2.35, 3.08, 27.2, 0.02098, 0.3295, 0.474, 1.14, 1.02, 49.1, 49.8, 16.8),
 I13=(0.309, 5.36, 0.415, 13.7, 0.02284, 0.3082, 0.444, 1.82, 1.63, 49.1, 49.8, 15.6),
 I14=(0.191, 5.36, 0.415, 6.91, 0.02284, 0.3081, 0.556, 1.18, 0.374, 49.1, 49.8, 15.6))


# Benchmark inputs (m_a in meV, r, eta/pi): the printed Table 7 inputs are ill-conditioned for IO (r ~ 1 or the solar pair
# nearly degenerate; e.g. I1 at the printed (1.86, 4.15, 0.988) gives s12 = 0.080, not 0.3089). Each benchmark is the point
# inside the printed rounding box (+-half a unit of the last digit of eta, m_a, r) that best reproduces Table 7's
# observables; all lie in Table 9's ranges (I7, I8: eta within 0.003 of them). Reproducer choice, see the report.
BENCH = {
    'I1': (4.148079, 0.988500, 1.864810),
    'I2': (4.148048, 0.988500, 0.135195),
    'I3': (4.142819, 0.990985, 0.138504),
    'I4': (3.842187, 0.992500, 0.615561),
    'I5': (3.841663, 0.992500, 1.384489),
    'I6': (2.625000, 3.054530, 1.141340),
    'I7': (2.607809, 3.093807, 1.680764),
    'I8': (2.625000, 3.055000, 0.358621),
    'I9': (3.903768, 3.064131, 1.740551),
    'I10': (3.904529, 3.064398, 1.092730),
    'I11': (2.609891, 3.089763, 1.149787),
    'I12': (2.349962, 3.075000, 0.213559),
    'I13': (5.359703, 0.415193, 0.308500),
    'I14': (5.363000, 0.414515, 0.190673),
}


def alignment(spec):
    rep, k, fp, word = spec
    return rho(rep, word) @ ALIGN[(rep, k, fp)]


class D96Model(TwoRHNModel):
    """TwoRHNModel with the CONVENTIONS order for complex U_l: conjugate the paper's m_nu first, then m -> B m B^T."""

    def convention_scores(self):
        m = self.mnu(); p = self.pred; out = []
        for perm in itertools.permutations(range(3)):
            for conj in (False, True):
                B = np.eye(3)[list(perm)] @ self.Ul.conj().T
                mm = B @ (m.conj() if conj else m) @ B.T
                s12, s13, s23, d, w, order = angles(mm)
                dd = min(abs(d - p['d'] * 180), 360 - abs(d - p['d'] * 180))
                sc = ((s12 - p['s12']) / 0.003) ** 2 + ((s13 - p['s13']) / 0.0003) ** 2 \
                    + ((s23 - p['s23']) / 0.003) ** 2 + (dd / 3) ** 2
                out.append(dict(score=sc, perm=perm, conj=conj, B=B, obs=(s12, s13, s23, d, w, order)))
        return sorted(out, key=lambda r: r['score'])

    def columns(self, conv, M_atm, M_sol):
        """i*Y columns (atm, sol) in the charged-lepton mass basis: B y* (conj) or B y, as in mnu above."""
        B, conj = conv['B'], conv['conj']
        a = np.asarray(self.y_atm, complex); s = np.asarray(self.y_sol, complex)
        ph = np.exp(1j * PI * self.eta / 2)
        if conj:
            a, s, ph = a.conj(), s.conj(), ph.conj()
        ya = np.sqrt(self.m_a * 1e-12 * M_atm) / V
        ys = np.sqrt(self.r * self.m_a * 1e-12 * M_sol) / V
        return 1j * ya * (B @ a), 1j * ys * ph * (B @ s)


def _build(name):
    rl, G, P, a, s, _ = CASES[name]; t = TABLE7[name]; ma, r, eta = BENCH[name]
    return D96Model(name=name, y_atm=alignment(a), y_sol=alignment(s), Ul=UL[(rl, G)], m_a=ma, r=r, eta=eta,
                    pred=dict(s12=t[5], s13=t[4], s23=t[6], d=t[7], beta=t[8], m1=t[9], m2=t[10], mbb=t[11]),
                    source='arXiv:2607.07865 ' + name)


# Not reproducible as printed (Table 7 m_bb only); every other observable reproduced with a unique convention.
# Held here until the human rules; move to MODELS if the m_bb column is ruled a paper error.
PENDING_RULING = {k: _build(k) for k in CASES}
MODELS = {}
# Near-mirror pairs (mu<->tau swap plus CP conjugation of Yhat; separate rows), see the report.
MIRROR_PAIRS = [('I1', 'I2'), ('I4', 'I5'), ('I6', 'I8'), ('I9', 'I10'), ('I13', 'I14')]   # within dedup tolerance
NEAR_MIRROR_APPROX = [('I7', 'I11')]   # 1.9x the dedup tolerance; named, not merged
# No duplicates within I1-I14 (dedup.same_fit, version with per-family floors).
