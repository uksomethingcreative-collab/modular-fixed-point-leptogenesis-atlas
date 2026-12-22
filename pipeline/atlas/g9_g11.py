"""Groups G9 (modulus + flavon tier), G10 (region-validated) and G11 (extended sector, low predictivity) as atlas cases.

Rebuilt by the G9-G11 reproducer (models/reproducers/G9_G11.md). Papers:
  G9   arXiv:1812.05620 (de Anda, King, Perdomo; A4 SU(5) on T2/Z2, tau = omega, 2 RHN, mu-tau reflection)
       arXiv:2511.16348 Model B (Jiang, Ouyang, Zhou; S4, tau_l = tau_T plus two neutrino flavons, 3 RHN)
       arXiv:2511.16348 Model A: census only (non-viable in its own paper, Sec. IV B); not rebuilt.
  G10  arXiv:2212.10666, k_N = 0 (Abbas, Khalil; A4, three moduli, 3 exactly degenerate RHN)
  G11  arXiv:2111.05674, tau = i (Kobayashi, Okada, Orikasa; A4, 3 heavy Majorana fermions, one is dark matter)

Every case is encoded the same way. In the paper's own flavour basis the light mass matrix is
    m_nu = s * D R^-1 D^T            (s in GeV; D the Dirac 'shape', R the right-handed 'shape'),
the charged-lepton mixing is U_l, and the convention element chosen at admission (PLAN Section 2) is stored in
`conv` (charged-lepton permutation, overall conjugation, Y vs Y^T, U_l vs U_l*). The mass-basis, scale-normalised
Yukawa is (CONVENTIONS, Takagi rule R = W diag(r) W^T)
    Yhat = sqrt(s) * B D W* diag(r)^(-1/2)       (conjugated if conv['conj']),   B = P U_l^dagger,
so that m_nu(charged-lepton mass basis) = Yhat Yhat^T, and at heavy masses M the Yukawa is
Y = Yhat diag(M)^(1/2) / v with v = 174 GeV (the SM normalisation m_D/174 GeV that run.eta_sm and run.eta_mssm
take, as in a5.py). For a model whose heavy-mass ratios are *fixed*, the benchmark masses are M_scale * r, and then
Y = sqrt(s M_scale) B D W* / v exactly. For *free* ratios, `M_bench` holds the benchmark masses and Yhat does not
change when they are scanned.

Dictionaries:
  MODELS   admitted cases: 2111.05674 IH (low predictivity, lean mode) and 2511.16348 Model B (structure-level
           admission, zero at tree level, run=False).
  PENDING  cases rebuilt and pre-screened but NOT admitted under the strict test (see the report): kept so that
           a human ruling can admit them without re-transcription. Do not run them unless that ruling is recorded.
  CENSUS_ONLY  2511.16348 Model A.
Zero-at-tree-level cases carry prescreen='zero at tree level' and run=False (PLAN Section 5): not run further.
"""
from dataclasses import dataclass, field
import numpy as np
from .conventions import V, angles, takagi

PI = np.pi
w = np.exp(2j * PI / 3)
r2, r3, r6 = np.sqrt(2.0), np.sqrt(3.0), np.sqrt(6.0)


# ----------------------------------------------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------------------------------------------
def _dlogeta(t, N=400):
    q = np.exp(2j * PI * t); n = np.arange(1, N + 1)
    return 2j * PI * (1 / 24 - np.sum(n * q ** n / (1 - q ** n)))


def a4_weight2_triplet(t):
    """A4 (Gamma_3) weight-2 triplet (y1, y2, y3) of 2212.10666 Eq. (3.2), normalised to y1 = 1 + 12q + ...
    tau = None means tau = i*infinity: (1, 0, 0). Checks: tau = i gives (1, 1 - sqrt3, -2 + sqrt3) (Eq. 4.2);
    tau = omega gives (1, omega, -omega^2/2) (Eq. 4.5)."""
    if t is None:
        return np.array([1, 0, 0], complex)
    a, b, c, d = _dlogeta(t / 3), _dlogeta((t + 1) / 3), _dlogeta((t + 2) / 3), _dlogeta(3 * t)
    return np.array([1j / (2 * PI) * (a + b + c - 27 * d),
                     -1j / PI * (a + w ** 2 * b + w * c),
                     -1j / PI * (a + w * b + w ** 2 * c)])


def takagi_any(R):
    """Takagi factorisation R = W diag(r) W^T, r ascending, that also handles exactly degenerate R.

    conventions.takagi fixes phases from the diagonal of W^dag R W*, which fails inside a degenerate subspace
    (for 2212.10666's M_R it returns masses (1, 0, 0)). For a real symmetric R the eigenvectors with a factor i on
    negative eigenvalues are used instead; otherwise conventions.takagi. The result is always checked."""
    R = np.asarray(R, complex)
    if np.allclose(R.imag, 0):
        ev, O = np.linalg.eigh(R.real)
        idx = np.argsort(np.abs(ev)); ev, O = ev[idx], O[:, idx]
        W = O * np.where(ev < 0, 1j, 1.0); r = np.abs(ev)
    else:
        W, r = takagi(R)
    if not np.allclose(W @ np.diag(r) @ W.T, R, atol=1e-12 * np.abs(R).max()):
        raise ValueError('Takagi check failed')
    return W, r


def majorana_and_mee(m):
    """(alpha21, alpha31) in degrees, PDG form U = V(theta, delta) diag(1, e^{i a21/2}, e^{i a31/2}), and m_ee,
    for m = U diag(m_i) U^T in the charged-lepton mass basis (same eigen-system as conventions.angles)."""
    from .conventions import _ordered_eigensystem
    s12, s13, s23, d, ms, o = angles(m)
    w_, U, o = _ordered_eigensystem(m)
    D = U.conj().T @ m @ U.conj(); U = U * np.exp(0.5j * np.angle(np.diag(D)))
    a21 = np.degrees(2 * (np.angle(U[0, 1]) - np.angle(U[0, 0]))) % 360
    a31 = np.degrees(2 * (np.angle(U[0, 2]) + np.radians(d) - np.angle(U[0, 0]))) % 360
    return a21, a31, abs(np.sum(U[0] ** 2 * w_))


# ----------------------------------------------------------------------------------------------------------------
# the model class
# ----------------------------------------------------------------------------------------------------------------
@dataclass
class SeesawCase:
    name: str
    source: str
    D: np.ndarray                 # 3 x n Dirac shape, rows (L_1, L_2, L_3) of the paper's flavour basis
    R: np.ndarray                 # n x n right-handed shape (the matrix whose inverse enters the paper's seesaw)
    s: float                      # GeV, m_nu = s D R^-1 D^T in the paper's basis (overall sign dropped: +-i per column)
    Ul: np.ndarray                # paper's charged-lepton mixing (columns ascending charged-lepton mass)
    conv: dict                    # perm, conj, transpose, ul_conj (chosen at admission, final)
    heavy_names: list             # names of the heavy states in the order of D's columns
    ratio_class: str              # 'free', 'fixed' or 'natural-range' (PLAN Section 4)
    M_scale: float = None         # GeV; fixed ratios: masses = M_scale * r
    M_bench: tuple = None         # GeV; free ratios: benchmark masses for the columns *in D's order*
    status: str = ''
    prescreen: str = ''
    run: bool = True
    susy: bool = False
    tanb: float = None
    n_free: int = None
    flags: list = field(default_factory=list)
    pred: dict = field(default_factory=dict)
    notes: str = ''

    def B(self):
        Ul = self.Ul.conj() if self.conv.get('ul_conj') else self.Ul
        return np.eye(3)[list(self.conv['perm'])] @ Ul.conj().T

    def _D(self):
        return np.asarray(self.D, complex).T if self.conv.get('transpose') else np.asarray(self.D, complex)

    def mnu_paper(self):
        D = self._D(); return self.s * D @ np.linalg.inv(self.R) @ D.T

    def mnu(self):
        """m_nu (GeV) in the charged-lepton mass basis under the chosen convention."""
        m = self.B() @ self.mnu_paper() @ self.B().T
        return m.conj() if self.conv.get('conj') else m

    def _mass_basis(self):
        """(Yhat with columns in D's order but Takagi-rotated, r, names) before sorting by mass."""
        W, r = takagi_any(self.R)
        Yh = np.sqrt(self.s) * self.B() @ self._D() @ W.conj() @ np.diag(1 / np.sqrt(r))
        if self.conv.get('conj'):
            Yh = Yh.conj()
        return Yh, r

    def masses(self):
        """Heavy masses (GeV) at the benchmark, ascending, with their names."""
        Yh, r = self._mass_basis()
        if self.ratio_class == 'free':
            M = np.asarray(self.M_bench, float)
            names = list(self.heavy_names)
        else:
            M = self.M_scale * r
            names = ['N%d' % (i + 1) for i in range(len(r))] if len(r) != len(self.heavy_names) else list(self.heavy_names)
        idx = np.argsort(M)
        return M[idx], [names[i] for i in idx]

    def yhat(self, drop_zero=True):
        """Yhat = v Y diag(M)^(-1/2) (GeV^1/2) in the heavy-mass basis, columns ascending in benchmark mass.
        For free ratios D's columns are already mass eigenstates (R diagonal) and M_bench orders them."""
        Yh, r = self._mass_basis()
        if self.ratio_class == 'free':
            M = np.asarray(self.M_bench, float)
        else:
            M = self.M_scale * r
        idx = np.argsort(M); Yh = Yh[:, idx]
        if drop_zero:
            keep = ~np.all(np.isclose(Yh, 0, atol=1e-30), axis=0)
            Yh = Yh[:, keep]
        return Yh

    def yukawa(self, M=None):
        """(Y, M): Y = Yhat diag(M)^(1/2) / 174 GeV (rows e, mu, tau; columns heavy states ascending), active
        states only. M defaults to the benchmark; for free ratios any M (ascending, same named order) may be given."""
        Yh = self.yhat()
        if M is None:
            M, _ = self.masses()
        M = np.asarray(M, float)
        return Yh @ np.diag(np.sqrt(M)) / V, M

    def h_matrix(self, M=None):
        """i*Y padded to 3 columns (third column zero for two active states), as a5_lepto.h_matrix / run.py."""
        Y, M = self.yukawa(M)
        h = np.zeros((3, 3), complex); h[:, :Y.shape[1]] = 1j * Y
        return h, M

    def observables(self):
        m = self.mnu()
        s12, s13, s23, d, ms, o = angles(m)
        a21, a31, mee = majorana_and_mee(m)
        return dict(s12=s12, s13=s13, s23=s23, d=d, order=o, m_meV=ms * 1e12, a21=a21, a31=a31,
                    mee_meV=mee * 1e12, sum_meV=ms.sum() * 1e12)


# ----------------------------------------------------------------------------------------------------------------
# G9a. 1812.05620 (Table V fit 1).  Eqs. (39)-(43); Table VIII predictions.
# ----------------------------------------------------------------------------------------------------------------
def alpha6(y):
    """Eq. (39): effective alignment of Y_3,2^(6)(omega) = (-1, 2w, 2w^2) after the (phi psi)_1 Clebsch (2<->3)."""
    return y * np.array([-1, 2 * w ** 2, 2 * w])


def beta6(y1, y2, y3):
    """Eq. (39): y1, y2 real, y3 purely imaginary (A4 x| Z2 generalised CP)."""
    return np.array([2 * y2 + y3 * (2 * w ** 2 - 2 * w), y1 + y2 * (4 * w + 1) - y3, y1 + y2 * (4 * w ** 2 + 1) + y3])


def _case_1812(fit=1):
    y, y1, y2, y3 = {1: (-1.28, 0.66, -1.05, 1.07j), 2: (-1.00, -1.00, -0.08, 0.08j)}[fit]
    D = np.column_stack([beta6(y1, y2, y3), alpha6(y)])         # columns (N_a, N_s), Eq. (40) without xi, v_u
    R = np.eye(2)                                               # light-fit form: prefactors absorbed (see report)
    m0 = D @ D.T
    ms = np.sqrt(np.abs(np.linalg.eigvalsh(m0 @ m0.conj().T)))
    s = np.sqrt(2.525e-3 / (ms[2] ** 2 - ms[0] ** 2)) * 1e-9  # GeV: Delta m^2_31 of Table VIII (m3 = 50.25 meV)
    return SeesawCase(
        name='1812.05620-fit%d' % fit, source='arXiv:1812.05620 Eqs. (39)-(43), Table V fit %d, Table VIII' % fit,
        D=D, R=R, s=s, Ul=np.eye(3, dtype=complex),
        conv=dict(perm=(0, 1, 2), conj=False, transpose=False, ul_conj=False),
        heavy_names=['N_a', 'N_s'], ratio_class='free',
        M_bench=(1e10, 1e13),   # paper Sec. III E: M1 ~ 1e10 (N_a, suppressed by xi~^3), M2 ~ 1e13 GeV (N_s)
        susy=True, tanb=5.0, n_free=4,
        status=('NOT ADMITTED (strict): every quoted observable reproduces except m_ee (3.68 vs 2.587 meV), which '
                'is inconsistent with the paper\'s own Table VIII; pending human ruling') if fit == 1 else
               'NOT REPRODUCIBLE: no real relative weight of the two terms reproduces Table VIII',
        prescreen='flavoured only', run=False,
        flags=['modulus + flavon tier', 'paper-fit point (no running)', 'convention (0,2,1)+conj gives the identical Yukawa'],
        pred=dict(t12=33.82, t13=8.610, t23=45.03, d=270.0, dm21=7.390e-5, dm31=2.525e-3, m2=8.597, m3=50.25,
                  sum=58.85, a23=180.0, mee=2.587))


# ----------------------------------------------------------------------------------------------------------------
# G9b. 2511.16348 Model B: Eqs. (34), (38), (40)-(41), (48)-(50). No numerical best fit in the paper.
# ----------------------------------------------------------------------------------------------------------------
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)


def MR_2511B(b1, b2, b3):
    """Eq. (41)."""
    return (b1 * P23 + b2 * np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]])
            + b3 * np.array([[0, 1, -1], [1, 2, 0], [-1, 0, -2]]))


B_REP_2511B = (1.0, 0.36292916 + 0.04864527j, 0.00152034 - 0.12387355j)   # reproducer-constructed NO point


def _case_2511B():
    R = MR_2511B(*B_REP_2511B)
    m0 = P23 @ np.linalg.inv(R) @ P23.T
    ms = np.sqrt(np.abs(np.linalg.eigvalsh(m0 @ m0.conj().T)))
    s = np.sqrt(2.513e-3 / (ms[2] ** 2 - ms[0] ** 2)) * 1e-9
    return SeesawCase(
        name='2511.16348-B', source='arXiv:2511.16348 Model B, Eqs. (34), (38)-(41), (48)-(50), (61), (63), (65)',
        D=P23, R=R, s=s, Ul=np.eye(3, dtype=complex),
        conv=dict(perm=(0, 1, 2), conj=False, transpose=False, ul_conj=False),
        heavy_names=['N1', 'N2', 'N3'], ratio_class='fixed', M_scale=1e13,
        susy=True, tanb=10.0, n_free=5,
        status=('ADMITTED at structure level: Eqs. (5), (48)-(50), (61), (63), first line of (65) reproduced to machine '
                'precision (Eq. 62 as printed is a misprint); the paper quotes no numerical best fit, so the point is '
                'reproducer-constructed (NuFIT 6.0 NO central s13^2, s23^2, Dm21/Dm31); flagged for the human'),
        prescreen='zero at tree level', run=False,
        flags=['modulus + flavon tier', 'low predictivity (5 real parameters)', 'SUSY 3RHN (SM proxy if ever run)',
               'Dirac = y_D P23: Y^dag Y = |y_D|^2 1 in every heavy basis'])


# ----------------------------------------------------------------------------------------------------------------
# G10. 2212.10666, k_N = 0: Eqs. (5.3)-(5.14), Table 2, Figs. 1-2.
# ----------------------------------------------------------------------------------------------------------------
TAU = {'omega': w, 'i': 1j, '-1/2+i/2': -0.5 + 0.5j, '1/2+i/2': 0.5 + 0.5j, 'i_inf': None}


def mD_2212(tau_nu, g, phi):
    """Eq. (5.8) with g1 = 1, g2/g1 = g e^{i phi} (Eq. 5.14)."""
    y1, y2, y3 = a4_weight2_triplet(TAU[tau_nu]) / a4_weight2_triplet(TAU[tau_nu])[0]
    g1, g2 = 1.0, g * np.exp(1j * phi)
    return np.array([[2 * g1 * y1, (-g1 + g2) * y3, (-g1 - g2) * y2],
                     [(-g1 - g2) * y3, 2 * g1 * y2, (-g1 + g2) * y1],
                     [(-g1 + g2) * y2, (-g1 - g2) * y1, 2 * g1 * y3]])


MR_2212 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)    # Eq. (5.8), times Lambda


def Ul_2212(tau_l, lam=(0.06, 1.8e-5, 1.0)):
    """Left-handed charged-lepton mixing from M_l = m_l^dag m_l, m_l = diag(lambda) x circulant(y) (Eqs. 5.3-5.5),
    columns ascending mass. Only which lambda is e, mu, tau matters (the permutation search covers it)."""
    y1, y2, y3 = a4_weight2_triplet(TAU[tau_l]) / a4_weight2_triplet(TAU[tau_l])[0]
    C = np.array([[y1, y3, y2], [y2, y1, y3], [y3, y2, y1]])
    m = np.diag(lam) @ C
    _, U = np.linalg.eigh(m.conj().T @ m)
    return U


def _case_2212(tau_l='omega', tau_nu='i', g=2.50, phi=0.0, perm=(1, 2, 0)):
    D = mD_2212(tau_nu, g, phi)
    case = SeesawCase(
        name='2212.10666-kN0', source='arXiv:2212.10666 Sec. 5.2 (k_N = 0), Eqs. (5.3)-(5.14), Table 2, Fig. 1',
        D=D, R=MR_2212, s=1.0, Ul=Ul_2212(tau_l),
        conv=dict(perm=perm, conj=False, transpose=True, ul_conj=False),
        heavy_names=['N1', 'N2', 'N3'], ratio_class='fixed', M_scale=1e13,
        susy=True, tanb=10.0, n_free=3,
        status=('NOT REPRODUCIBLE (strict, region-validated): NO regions exist inside the paper\'s boxes but are '
                'much narrower (g in [2.48, 2.54] vs [2.35, 2.68]); no IO point at all'),
        prescreen='zero at tree level', run=False,
        flags=['region-validated', 'exactly degenerate heavy states (A4 singlet contraction of a triplet N^c)',
               'representative point (tau_l = omega, tau_nu = i, g = 2.50, phi = 0) inside our NO region'])
    m = case.mnu_paper(); B = case.B(); mm = B @ m @ B.T
    ms = np.sqrt(np.abs(np.linalg.eigvalsh(mm @ mm.conj().T)))
    case.s = np.sqrt(2.525e-3 / (ms[2] ** 2 - ms[0] ** 2)) * 1e-9
    return case


# ----------------------------------------------------------------------------------------------------------------
# G11. 2111.05674, tau = i: Eqs. (II.14), (II.17)-(II.20), Tables IV (NH) and V (IH).
# ----------------------------------------------------------------------------------------------------------------
T2111 = {
    'NH': dict(Me=np.array([[0.0586, 0, 0.00385 + 0.00943j], [-0.00718 + 0.00193j, 0.999, 0],
                            [0, -0.00187 + 0.0347j, 0.000253]]),
               mD=np.array([[0, 0.0161, 0.0148 - 0.589j], [0, -0.324, 0.00542 + 0.00912j],
                            [0, 0.158 - 0.0659j, 0.173]]),
               MN=np.array([[-0.00370, 0, 0], [0, -0.00700 - 0.0962j, 0.0808 - 0.137j],
                            [0, 0.0808 - 0.137j, 0.224 + 0.00388j]]),
               k2=1.25e-22,
               pred=dict(atm=2.47e-3, sol=7.94e-5, s12=0.520, s23=0.759, s13=0.146, d=211, a21=128, sum=58.6, mee=3.17)),
    'IH': dict(Me=np.array([[0.0594, 0, -0.00258 + 0.000803j], [-0.0242 + 0.00188j, 0.999, 0],
                            [0, 0.0265 + 0.00177j, 0.000259]]),
               mD=np.array([[0, -0.185, 0.000992 - 0.0428j], [0, -0.201, 0.0278 + 0.00309j],
                            [0, -0.000833 + 0.00434j, -0.238]]),
               MN=np.array([[0.00390, 0, 0], [0, 0.0592 - 0.0695j, -0.0116 + 0.00427j],
                            [0, -0.0116 + 0.00427j, 0.0134 - 0.0735j]]),
               k2=3.79e-21,
               pred=dict(atm=2.43e-3, sol=7.84e-5, s12=0.561, s23=0.735, s13=0.153, d=284, a21=352, sum=97.9, mee=47.5)),
}


def Ul_2111(Me):
    """V_eL: M_e = V_eL D_e V_eR^dag (rows L_L, columns right-handed), columns ascending mass."""
    _, U = np.linalg.eigh(Me @ Me.conj().T)
    return U


def _case_2111(h='IH'):
    t = T2111[h]
    kappa = np.sqrt(t['k2'])                      # GeV (Eq. II.19 gives kappa^2 in GeV^2)
    # active 2x2 block only: N_R1 (the dark matter X_R) has a zero Dirac column and does not mix (Eq. II.18)
    D = t['mD'][:, 1:]; R = t['MN'][1:, 1:]
    W, r = takagi_any(R)
    case = SeesawCase(
        name='2111.05674-' + h, source='arXiv:2111.05674 Sec. II B, D; Eqs. (II.14), (II.17)-(II.19); Table %s'
        % ('IV' if h == 'NH' else 'V'),
        D=D, R=R, s=kappa, Ul=Ul_2111(t['Me']),
        conv=dict(perm=(0, 1, 2), conj=True, transpose=False, ul_conj=False),
        heavy_names=['N_a', 'N_b'], ratio_class='free',
        M_bench=tuple(V ** 2 / kappa * r),          # v'/sqrt2 * Takagi values, v' = v_H^2/(sqrt2 kappa)
        susy=False, n_free=16,
        status=('ADMITTED (benchmark; within last-digit tolerance (a): theta12 and delta are very sensitive to the '
                '3-digit inputs)') if h == 'IH' else
               'NOT REPRODUCIBLE: Delta m^2_sol/Delta m^2_atm = 0.0187 vs 0.0321; theta13, delta, sum also off',
        prescreen='', run=(h == 'IH'),
        flags=['extended sector (dark-matter N_R1 = X_R, gauged U(1)_B-L)', 'low predictivity: lean mode',
               'indicative row (PLAN Section 1)', 'free ratio: Yhat taken at the paper benchmark',
               'X_R mass = 0.0039 * v\'/sqrt2 lies below both active states but has zero Yukawa'],
        pred=t['pred'])
    case.M_X = V ** 2 / kappa * abs(t['MN'][0, 0])
    return case


# ----------------------------------------------------------------------------------------------------------------
_ib = _case_2111('IH'); _ib.prescreen = 'non-zero'
MODELS = {'2111.05674-IH': _ib, '2511.16348-B': _case_2511B()}

PENDING = {
    '1812.05620-fit1': _case_1812(1),
    '2212.10666-kN0': _case_2212(),
}
NOT_REPRODUCIBLE = {
    '1812.05620-fit2': _case_1812(2),
    '2111.05674-NH': _case_2111('NH'),
}
CENSUS_ONLY = {'2511.16348-A': 'S4, tau_nu = tau_SU plus charged-lepton flavons; the paper (Sec. IV B, Eqs. 58-60) '
                               'shows it cannot fit theta13 with both mass splittings. Not rebuilt.'}
