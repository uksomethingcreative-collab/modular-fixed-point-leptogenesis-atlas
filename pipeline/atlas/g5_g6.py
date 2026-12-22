"""Groups G5 and G6 of models/GROUPS.md as atlas models (reproducer report: models/reproducers/G5_G6.md).

G5: the other S4/A4 tri-direct modular cases of Ding, King, Liu and Lu, arXiv:1910.03460 (case B is in G1):
  S4_A       S4, 2RHN, Table 3-4, Eq. (77) and the printed m_nu below it; G_e = Z3^ST, U_e = 1.
  S4_C       S4, 2RHN, Table 3-4, Eqs. (81)-(84); G_e = Z4^{ST^2} (tau_e = -1), U_e of Eq. (81).
  S4_W6      S4, 2RHN, weight-6 solar form, Eqs. (85)-(90); G_e = Z3^ST, U_e = 1.
  S4_3RHN    S4, 3RHN, Eqs. (91)-(95); G_e = Z3^ST, U_e = 1.
  A4_2RHN    A4, 2RHN, weight-6 solar form, Eqs. (100)-(101) with Table 5; G_e = Z3^T, U_e = 1.
  A4_3RHN    A4, 3RHN, Eqs. (102)-(105); G_e = Z3^ST, U_e = eigenvectors of rho(ST) (not printed in the paper).
G6: the S4' cases beyond the Littlest Seesaw of Shang, Lu, Ding and King, arXiv:2601.09598 (cases A, B are in G1):
  S4p_C, S4p_D  S4', 2RHN, Eqs. (4.24)-(4.27), Table 3; flavour basis (U_l = 1).

Every model is written in the paper's own form m_nu = sum_k c_k y_k y_k^T (c_k complex, meV), with y_k the Dirac
direction of the named heavy state N_k in the lepton-doublet basis of the printed m_nu (Clebsch-Gordan ordering
already applied) and U_l the paper's charged-lepton diagonalisation, applied as m -> B m B^T with B = P U_l^dagger
(CONVENTIONS.md). The paper's overall seesaw minus sign is a common phase of all columns and changes no observable
or CP invariant. Every heavy-mass ratio is free (PLAN Section 4): each Dirac column carries its own coupling, so a
change of M_k is absorbed by rescaling column k, and Yhat = v Y diag(M)^(-1/2) has columns sqrt(c_k) y_k fixed by
the light fit. The Yukawa passed to ULYSSES is i*Y, as in model.TwoRHNModel and A5's h_matrix.

Admission (PLAN Section 2; models/reproducers/G5_G6.md): admitted, each with exactly one passing element of the
convention set, are S4_A, S4_C, S4p_C and S4p_D (MODELS). S4_W6, S4_3RHN, A4_2RHN and A4_3RHN are not reproducible
as printed; two of them reproduce after a single change outside the convention set and are kept in PENDING (not for
the leptogenesis stage) pending a human ruling. Scope flags: S4_C (tau_e = -1) and S4p_C/D (tau_sol = 2 or 0) put a
modulus at a cusp, which SCOPE.md excludes; they are admitted here as rebuilds, and the ruling is open.
Interface (as model.TwoRHNModel): m.basis() is the chosen element; m.yukawa(conv, *M) takes one mass per named state
(m.states order) and returns (i*Y 3x3 with columns sorted by mass, sorted masses, state names in that order).
"""
from dataclasses import dataclass, field
import itertools
import numpy as np
from .conventions import V, angles, _ordered_eigensystem

PI = np.pi
w = np.exp(2j * PI / 3)
s2, s3, s6 = np.sqrt(2.0), np.sqrt(3.0), np.sqrt(6.0)
PERMS = list(itertools.permutations(range(3)))


def majorana_phases(m):
    """Majorana phases (units of pi, in [0, 2)) for m = U diag(m_i) U^T with U = diag(phases) V(delta) P.

    Returns dict with alpha21, alpha31 (PDG: P = diag(1, e^{i a21/2}, e^{i a31/2})) and beta of 2601.09598 Eq. (4.19)
    (P = diag(e^{i a/2}, e^{i beta/2}, 1)), i.e. beta = alpha21 - alpha31 shifted to the same convention.
    """
    mm, U, order = _ordered_eigensystem(m)
    D = U.conj().T @ m @ U.conj()
    U = U * np.exp(0.5j * np.angle(np.diag(D)))
    s12, s13, s23, d, _, _ = angles(m)
    dr = np.radians(d)
    a = np.angle
    a21 = (2 * (a(U[0, 1]) - a(U[0, 0]))) / PI % 2
    a31 = (2 * (a(U[0, 2]) - a(U[0, 0])) + 2 * dr) / PI % 2
    beta = (2 * (a(U[0, 1]) - a(U[0, 2])) - 2 * dr) / PI % 2
    return dict(alpha21=a21, alpha31=a31, beta=beta)


def observables(m):
    s12, s13, s23, d, ms, order = angles(m)
    out = dict(s12=s12, s13=s13, s23=s23, d=d / 180 % 2, m1=ms[0], m2=ms[1], m3=ms[2], mbb=abs(m[0, 0]), order=order)
    out.update(majorana_phases(m))
    return out


@dataclass
class SeesawModel:
    """m_nu = sum_k c_k y_k y_k^T in the paper's basis; named heavy states; charged-lepton variants."""
    name: str
    states: tuple                 # names of the heavy states, e.g. ('atm', 'sol') or ('atm', 'sol', 'dec')
    ys: list                      # Dirac directions y_k (length-3 complex)
    cs: list                      # coefficients c_k (complex, meV)
    Ul: dict                      # label -> paper's charged-lepton matrix U_l (B = P U_l^dagger)
    pred: dict = field(default_factory=dict)   # paper's quoted observables (d, beta, alpha in units of pi)
    params: dict = field(default_factory=dict)  # quoted best-fit inputs (for the tolerance)
    source: str = ''
    eqs: str = ''
    flags: tuple = ()
    chosen: tuple = None          # (U_l label, permutation, conjugation) chosen at admission
    susy: bool = True             # both papers are supersymmetric (superpotentials with H_u, H_d)
    tan_beta: float = 10.0        # not stated in either paper: pipeline default (CONVENTIONS)

    @property
    def n_rhn(self):
        return len(self.states)

    def mnu(self):
        return sum(c * np.outer(np.asarray(y, complex), np.asarray(y, complex)) for c, y in zip(self.cs, self.ys))

    def elements(self):
        """The pre-listed convention set: 6 permutations x overall conjugation x the U_l variants."""
        for ul in self.Ul:
            for perm in PERMS:
                for conj in (False, True):
                    B = np.eye(3)[list(perm)] @ np.asarray(self.Ul[ul], complex).conj().T
                    yield dict(ul=ul, perm=perm, conj=conj, B=B)

    def mnu_flavour(self, conv):
        m = conv['B'] @ self.mnu() @ conv['B'].T
        return m.conj() if conv['conj'] else m

    def basis(self):
        """The chosen element of the convention set, fixed at admission (CONVENTIONS: final once chosen)."""
        ul, perm, conj = self.chosen
        for conv in self.elements():
            if conv['ul'] == ul and conv['perm'] == tuple(perm) and conv['conj'] == conj:
                return conv
        raise KeyError(f'{self.name}: chosen convention element not in the set')

    # --- Yukawa builder ---
    def yhat(self, conv=None):
        """Yhat = v Y diag(M)^(-1/2), 3 x n, columns in named-state order, in GeV^(1/2) (Yhat Yhat^T = m_nu in GeV).

        Mass independent (every ratio is free). Note: compare CP invariants of Yhat in sqrt(meV) units (divide by
        1e-6); in GeV units dedup.same_fit's absolute floor (1e-3 of the largest feature) swamps them (report).
        """
        conv = conv or self.basis()
        cols = []
        for c, y in zip(self.cs, self.ys):
            col = conv['B'] @ np.asarray(y, complex) * np.sqrt(complex(c) * 1e-12)   # sqrt(GeV)
            cols.append(col.conj() if conv['conj'] else col)
        return np.array(cols).T

    def columns(self, conv, *M):
        """i*Y columns for the named states, given their masses (GeV), as A5's h_matrix."""
        Yh = self.yhat(conv)
        return [1j * Yh[:, k] * np.sqrt(M[k]) / V for k in range(self.n_rhn)]

    def yukawa(self, conv, *M):
        """3x3 i*Y with columns ordered by mass (third column zero for 2RHN) and the sorted masses."""
        if len(M) != self.n_rhn:
            raise ValueError(f'{self.name}: needs {self.n_rhn} masses, in the order {self.states}')
        cols = self.columns(conv, *M)
        idx = np.argsort(M)
        h = np.zeros((3, 3), complex)
        for j, k in enumerate(idx):
            h[:, j] = cols[k]
        return h, tuple(float(M[k]) for k in idx), tuple(self.states[k] for k in idx)


# ----------------------------------------------------------------------------------------------------------------
# G5: arXiv:1910.03460
# ----------------------------------------------------------------------------------------------------------------
I3 = np.eye(3, dtype=complex)
# Eq. (81): U_e for G_e = Z4^{ST^2}, tau_e = -1 (real, so U_e and U_e* coincide)
Ue81 = np.array([[2 * s3, 2 * s3, -2 * s3], [-3 - s3, 2 * s3, -3 + s3], [3 - s3, 2 * s3, 3 + s3]], complex) / 6
# A4 3RHN, G_e = Z3^ST: U_e diagonalises rho_3(ST). Eq. (96) gives T = diag(1, w^2, w); the forms of Eq. (97) and the
# alignments of Table 5 transform with T = diag(1, w, w^2) (= Eq. 96 conjugated). The two choices give U_e and U_e*,
# so both are in the convention set.
_A4S = np.array([[-1, 2, 2], [2, -1, 2], [2, 2, -1]], complex) / 3


def _eigvecs(R):
    ev, U = np.linalg.eig(R)
    o = np.argsort(np.angle(ev))
    U = U[:, o]
    return U / np.linalg.norm(U, axis=0)


Ue_A4_ST_eq96 = _eigvecs(_A4S @ np.diag([1, w ** 2, w]))      # with Eq. (96) as printed
Ue_A4_ST_tab5 = _eigvecs(_A4S @ np.diag([1, w, w ** 2]))      # with the T that Eq. (97) / Table 5 obey


def _w6_sol(r1, e1, r2, e2, YI, YII):
    return r1 * np.exp(1j * PI * e1) * np.asarray(YI, complex) + r2 * np.exp(1j * PI * e2) * np.asarray(YII, complex)


def build_g5(name, p):
    """Model from the quoted inputs p (so the tolerance can vary them)."""
    if name == 'S4_A':
        # printed m_nu below Eq. (78) (page 17): columns (1, 1-sqrt6, 1+sqrt6) and (1, 1-i sqrt3, 1+i sqrt3)
        ys = [[1, 1 - s6, 1 + s6], [1, 1 - 1j * s3, 1 + 1j * s3]]
        cs = [p['ma'], p['ma'] * p['r'] * np.exp(1j * PI * p['eta'])]
        return dict(states=('atm', 'sol'), ys=ys, cs=cs, Ul={'1': I3}, eqs='Table 3, Eq. (77), m_nu on p.17, Table 4')
    if name == 'S4_C':
        # Eq. (83)
        ys = [[1, (1 - s6) * w ** 2, (1 + s6) * w], [0, 0, 1]]
        cs = [p['ma'], p['ma'] * p['r'] * np.exp(1j * PI * p['eta'])]
        return dict(states=('atm', 'sol'), ys=ys, cs=cs, Ul={'Ue81': Ue81}, eqs='Table 3, Eqs. (81)-(84), Table 4')
    if name == 'S4_W6':
        # Eqs. (86)-(88); first components normalised to 1 as printed
        YI = [1, (1 + s6) * w ** 2, (1 - s6) * w]
        YII = [1, (1 - np.sqrt(1.5)) * w ** 2, (1 + np.sqrt(1.5)) * w]
        ys = [[0, 1, -1], _w6_sol(p['r1'], p['eta1'], p['r2'], p['eta2'], YI, YII)]
        return dict(states=('atm', 'sol'), ys=ys, cs=[p['ma'], p['ma']], Ul={'1': I3}, eqs='Eqs. (85)-(90)')
    if name == 'S4_3RHN':
        # Eq. (94): columns (0,1,-1), (1, 1-sqrt6, 1+sqrt6), (1, i w^2/sqrt2, i w/sqrt2)
        ys = [[0, 1, -1], [1, 1 - s6, 1 + s6], [1, 1j * w ** 2 / s2, 1j * w / s2]]
        cs = [p['ma'], p['ma'] * p['r1'] * np.exp(1j * PI * p['eta1']), p['ma'] * p['r2'] * np.exp(1j * PI * p['eta2'])]
        return dict(states=('atm', 'sol', 'dec'), ys=ys, cs=cs, Ul={'1': I3}, eqs='Eqs. (91)-(95)')
    if name == 'A4_2RHN':
        # Table 5: Y3^(2)((-1+i)/2) = (1, (1+sqrt3) w, (-2-sqrt3) w^2); Y3I^(6)(i) = (1, 1-sqrt3, sqrt3-2),
        # Y3II^(6)(i) = (1, -2-sqrt3, 1+sqrt3); m_nu of the form of Eq. (88)
        Ya = [1, (1 + s3) * w, (-2 - s3) * w ** 2]
        YI = [1, 1 - s3, s3 - 2]
        YII = [1, -2 - s3, 1 + s3]
        ys = [Ya, _w6_sol(p['r1'], p['eta1'], p['r2'], p['eta2'], YI, YII)]
        return dict(states=('atm', 'sol'), ys=ys, cs=[p['ma'], p['ma']], Ul={'1': I3},
                    eqs='Eqs. (100)-(101), Table 5, Eq. (88)')
    if name == 'A4_3RHN':
        # Eq. (103): columns (1, sqrt3-2, 1-sqrt3), (1,1,1), (1,-1/2,1)
        ys = [[1, s3 - 2, 1 - s3], [1, 1, 1], [1, -0.5, 1]]
        cs = [p['ma'], p['ma'] * p['r1'] * np.exp(1j * PI * p['eta1']), p['ma'] * p['r2'] * np.exp(1j * PI * p['eta2'])]
        return dict(states=('atm', 'sol', 'dec'), ys=ys, cs=cs,
                    Ul={'Ue(T of Table 5)': Ue_A4_ST_tab5, 'Ue(T of Eq. 96)': Ue_A4_ST_eq96},
                    eqs='Eqs. (102)-(105), Table 5')
    raise KeyError(name)


G5_PARAMS = {
    'S4_A': dict(eta=0.818, ma=2.166, r=1.722),
    'S4_C': dict(eta=0.533, ma=4.352, r=7.334),
    'S4_W6': dict(ma=20.362, r1=0.826, eta1=-0.588, r2=0.427, eta2=0.062),
    'S4_3RHN': dict(ma=16.629, r1=0.150, r2=0.877, eta1=1.313, eta2=0.787),
    'A4_2RHN': dict(ma=2.090, r1=0.982, eta1=1.354, r2=0.385, eta2=1.683),
    'A4_3RHN': dict(ma=48.353, r1=0.705, eta1=0.066, r2=0.859, eta2=1.037),
}
G5_PRED = {   # d, beta, alpha in units of pi, as quoted (d mapped to [0, 2) in admission)
    'S4_A': dict(s13=0.0227, s12=0.318, s23=0.591, d=-0.369, beta=-0.564, m1=0.0, m2=8.697, m3=50.166, mbb=2.241, chi2=3.804),
    'S4_C': dict(s13=0.0226, s12=0.346, s23=0.596, d=-0.365, beta=-0.608, m1=0.0, m2=8.565, m3=50.312, mbb=2.543, chi2=11.188),
    'S4_W6': dict(s13=0.0224, s12=0.310, s23=0.563, d=-0.413, beta=0.556, m1=0.0, m2=8.597, m3=50.279),
    'S4_3RHN': dict(s13=0.0224, s12=0.310, s23=0.563, d=-0.635, alpha21=0.813, alpha31=-0.547, m1=3.830, m2=9.411, m3=50.425),
    'A4_2RHN': dict(s13=0.0224, s12=0.310, s23=0.563, d=-0.399, beta=-0.124, m1=0.0, m2=8.597, m3=50.279),
    'A4_3RHN': dict(s13=0.0224, s12=0.310, s23=0.563, d=-0.353, alpha21=-0.676, alpha31=-1.551, m1=72.207, m2=72.717, m3=87.988),
}

# ----------------------------------------------------------------------------------------------------------------
# G6: arXiv:2601.09598, S4' cases C and D (flavour basis, U_l = 1; Eqs. 4.26, 4.27)
# ----------------------------------------------------------------------------------------------------------------


def build_g6(name, p):
    if name == 'S4p_C':
        # Eq. (4.26): atm column (2sqrt2-3, 1, (2sqrt2-2) i) [= P213 of Eq. 4.24], sol column (1, -1, sqrt2)
        ys = [[2 * s2 - 3, 1, (2 * s2 - 2) * 1j], [1, -1, s2]]
    elif name == 'S4p_D':
        # Eq. (4.27): atm column (2sqrt2-3, (2sqrt2-2) i, 1) [= P321 of Eq. 4.25], sol column (1, -sqrt2, -1)
        ys = [[2 * s2 - 3, (2 * s2 - 2) * 1j, 1], [1, -s2, -1]]
    else:
        raise KeyError(name)
    cs = [p['ma'], p['ma'] * p['r'] * np.exp(1j * PI * p['eta'])]
    return dict(states=('atm', 'sol'), ys=ys, cs=cs, Ul={'1': I3}, eqs='Table 2, Eqs. (4.22)-(4.27), Table 3')


G6_PARAMS = {
    'S4p_C': dict(ma=26.626, r=0.148, eta=1.156),
    'S4p_D': dict(ma=26.663, r=0.148, eta=0.843),
}
G6_PRED = {
    'S4p_C': dict(s12=0.333, s13=0.02232, s23=0.465, d=1.481, beta=1.454, m1=0.0, m2=8.578, m3=50.322, mbb=3.267, chi2=7.602),
    'S4p_D': dict(s12=0.333, s13=0.02233, s23=0.535, d=1.518, beta=0.547, m1=0.0, m2=8.561, m3=50.334, mbb=3.260, chi2=15.244),
}

FLAGS = {
    'S4_C': ('scope: tau_e = -1 is a cusp (SCOPE.md excludes cusps); human ruling needed',),
    'S4_W6': ('low predictivity (5 real parameters)',),
    'S4_3RHN': ('low predictivity (5 real parameters)', 'supersymmetric 3RHN: SM proxy'),
    'A4_2RHN': ('low predictivity (5 real parameters)',),
    'A4_3RHN': ('low predictivity (5 real parameters)', 'supersymmetric 3RHN: SM proxy',
                'U_e not printed: built from rho(ST); U_e vs U_e* both in the convention set'),
    'S4p_C': ('scope: tau_sol = 2 (or 0) is a cusp (SCOPE.md excludes cusps); human ruling needed',
              'near-mirror of S4p_D (mu<->tau swap plus CP conjugation)'),
    'S4p_D': ('scope: tau_sol = 2 (or 0) is a cusp (SCOPE.md excludes cusps); human ruling needed',
              'near-mirror of S4p_C (mu<->tau swap plus CP conjugation)'),
}


def make(name, params=None, chosen=None, Ul=None):
    if name in G5_PARAMS:
        p = dict(G5_PARAMS[name]); p.update(params or {})
        b = build_g5(name, p); pred = G5_PRED[name]; src = 'arXiv:1910.03460'
    else:
        p = dict(G6_PARAMS[name]); p.update(params or {})
        b = build_g6(name, p); pred = G6_PRED[name]; src = 'arXiv:2601.09598'
    return SeesawModel(name=name, states=b['states'], ys=b['ys'], cs=b['cs'], Ul=Ul or b['Ul'], pred=pred, params=p,
                       source=src, eqs=b['eqs'], flags=FLAGS.get(name, ()), chosen=chosen)


# Admission outcome (models/reproducers/G5_G6.md): the unique passing element of the pre-listed convention set.
CHOSEN = {
    'S4_A': ('1', (0, 2, 1), True),
    'S4_C': ('Ue81', (0, 1, 2), True),
    'S4p_C': ('1', (0, 1, 2), True),
    'S4p_D': ('1', (0, 1, 2), True),
}
ADMITTED = list(CHOSEN)
MODELS = {k: make(k, chosen=CHOSEN[k]) for k in ADMITTED}

# NOT admitted (not reproducible as printed). Kept only so that a human ruling can promote them; the leptogenesis
# stage must not import these. Each reproduces the paper's quoted observables only after a change that the pre-listed
# convention set does not allow (see the report):
#   A4_2RHN: m_a = 2.290 meV instead of the printed 2.090 (a one-digit misprint; every other input unchanged).
#   A4_3RHN: U_l = 1 (charged-lepton modulus at a T-fixed point, G_e = Z3^T) instead of the stated G_e = Z3^ST.
PENDING = {
    'A4_2RHN [m_a=2.290]': make('A4_2RHN', params=dict(ma=2.290), chosen=('1', (0, 2, 1), True)),
    'A4_3RHN [U_l=1]': make('A4_3RHN', Ul={'1': I3}, chosen=('1', (0, 1, 2), True)),
}
