"""Groups G2 and G3 (TM1 from S4 moduli) as atlas models. Reproducer report: models/reproducers/G2_G3.md.

G2: TM1 from two S4 moduli, three heavy neutrinos (King and Zhou 1908.02770; King and Zhou 2103.02633, SU(5);
Jiang, Ouyang and Zhou 2511.16348 Model C). tau_l = omega (charged leptons diagonal), tau_nu = tau_SU = -1/2 + i/2.
The Dirac matrix is y_D P23 (1908 Eq. 39, 2103 Eq. 21, 2511 Eq. 44) and M_R = a E1 + b E2 + c(sqrt2 E3 - sqrt3 E4)
(1908 Eq. 42 = 2103 Eq. 24 = 2511 Eq. 46). In the heavy-mass basis Y = y_D P23 W*, with W unitary, so Y^dag Y =
|y_D|^2 * 1 and every tree-level CP asymmetry vanishes identically: all three G2 cases are "zero at tree level"
(PLAN Section 5). They are included so the atlas can list them; they are not to be run.
Only 2103.02633 gives a best-fit point (Eqs. 40-41). 1908.02770 and 2511.16348 (C) give regions only; their
'representative' points below are reproducer choices taken from our own scan of each paper's region (see report),
not paper benchmarks. Heavy-mass ratios are fixed: M_i = y_D^2 v_u^2 / m_i.

G3: TM1 from three S4 moduli, two heavy neutrinos (de Medeiros Varzielas, King and Zhou 1906.02208), best fit of
Table 3. Dirac columns P23 Y_A(tau_A), P23 Y_B(tau_B) (Eqs. 54, 59), mass basis via V (Eqs. 61-62), mu_i = v_u^2/M_i
(Eq. 63, couplings absorbed as printed). The ratio M_N2/M_N1 = mu1/mu2 is fixed under the paper's printed Eq. 62
(see the report's open question on the Dirac-coupling ratio).

Yukawa returned for ULYSSES is h = i*Y (CONVENTIONS), Y with rows (e, mu, tau) in the charged-lepton mass basis and
columns the heavy mass states. All four papers are supersymmetric; Yhat uses v_u (PLAN Section 4); the 3-state
models would run as SM proxy (CONVENTIONS), but G2 is not run.
"""
from dataclasses import dataclass, field
import numpy as np
from scipy.optimize import brentq
from .model import TwoRHNModel
from .conventions import V, takagi

r2, r3, r6 = np.sqrt(2.0), np.sqrt(3.0), np.sqrt(6.0)
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)
UTBM = np.array([[2 / r6, 1 / r3, 0], [-1 / r6, 1 / r3, 1 / r2], [-1 / r6, 1 / r3, -1 / r2]])
_E1 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]); _E2 = np.array([[0, 1, 1], [1, 1, 0], [1, 0, 1]])
_E3 = np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]]); _E4 = np.array([[0, 1, -1], [1, 2, 0], [-1, 0, -2]])


def MR_abc(a, b, c):
    """1908.02770 Eq. (42) (= 2103.02633 Eq. (24) = 2511.16348 Eq. (46) with c1, c2, c3)."""
    return a * _E1 + b * _E2 + c * r2 * _E3 - c * r3 * _E4


def _block(th, a1, a2, m2, m3):
    th, a1, a2 = np.radians([th, a1, a2]); c, s = np.cos(th), np.sin(th)
    Vb = np.array([[c * np.exp(1j * a1), s * np.exp(-1j * a2)], [-s * np.exp(1j * a2), c * np.exp(-1j * a1)]])
    return Vb.conj() @ np.diag([1 / m2, 1 / m3]) @ Vb.conj().T


def solve_m1(th, a1, a2, d21, d31):
    """Normal ordering: the m1 roots of the TM1 mass sum rule (1908 Eq. 51) given the splittings (eV^2)."""
    def g(x):
        m2, m3 = np.sqrt(x * x + d21), np.sqrt(x * x + d31)
        B = _block(th, a1, a2, m2, m3)
        return 1 / x - abs(2 * B[0, 1] - B[1, 1])
    xs = np.logspace(-4.5, 0.5, 600); gv = [g(x) for x in xs]; out = []
    for i in range(len(xs) - 1):
        if np.sign(gv[i]) != np.sign(gv[i + 1]):
            r = brentq(g, xs[i], xs[i + 1], xtol=1e-15)
            out.append((r, np.sqrt(r * r + d21), np.sqrt(r * r + d31)))
    return out


def MR_from_TM1(th, a1, a2, masses):
    """M_R (units 1/eV, i.e. y_D^2 v_u^2 = 1) from the TM1 parametrisation (1908 Eqs. 44-47); checks the Eq. (42) form."""
    m1, m2, m3 = masses
    Dp = np.diag([1.0, -1.0])
    blk = -(Dp @ _block(th, a1, a2, m2, m3) @ Dp)
    alpha, gamma, beta = blk[0, 0], blk[0, 1], blk[1, 1]
    T = np.zeros((3, 3), complex); T[1:, 1:] = blk; T[0, 0] = -beta - 2 * gamma
    MR = UTBM @ T @ UTBM.T
    c = -gamma / (3 * r2); bma = beta - 3 * r2 * c; b = (alpha + bma) / 3; a = b - bma
    if not np.allclose(MR, MR_abc(a, b, c), atol=1e-9 * np.abs(MR).max()):
        raise ValueError('M_R not of the Eq. (42) form')
    return MR, (a, b, c)


@dataclass
class TM1ThreeRHNModel:
    """Y = P23 (charged-lepton flavour basis), M_R from (theta_R, alpha_1, alpha_2, splittings); 3 heavy states."""
    name: str
    par: tuple                       # (theta_R deg, alpha_1 deg, alpha_2 deg, Dm21 eV^2, Dm31 eV^2), NO
    Ul: np.ndarray = field(default_factory=lambda: np.eye(3, dtype=complex))
    conj: bool = False               # convention element chosen at admission (permutation is the identity)
    status: str = ''
    pred: dict = field(default_factory=dict)
    source: str = ''
    tan_beta: float = 10.0

    def __post_init__(self):
        roots = solve_m1(*self.par)
        if len(roots) != 1:
            raise ValueError('expected exactly one sum-rule root')
        self.m_light = np.array(roots[0])                      # eV, (m1, m2, m3)
        self.MR, self.abc = MR_from_TM1(self.par[0], self.par[1], self.par[2], roots[0])
        W, d = takagi(self.MR)                                 # d = 1/m_i (1/eV), ascending
        self.W, self.d = W, d
        B = self.Ul.conj().T                                   # B = P Ul^dag with P = 1
        Yraw = B @ P23 @ W.conj() @ np.diag(1 / np.sqrt(d))    # sqrt(eV); m_nu = -Yraw Yraw^T
        if self.conj:
            Yraw = Yraw.conj()
        self.yhat_raw = Yraw * np.sqrt(1e-9)                   # sqrt(GeV)

    def mnu(self):
        """Light-neutrino matrix in the charged-lepton mass basis (eV), as admitted."""
        return -(self.yhat_raw @ self.yhat_raw.T) * 1e9

    def yhat(self):
        """Yhat = v Y diag(M)^-1/2 (sqrt GeV); columns by heavy mass ascending. With M_i = y_D^2 v_u^2 / m_i the named states
        are, for normal ordering, (N3, N2, N1), N_i paired with light m_i (1908 Eq. 40)."""
        return 1j * self.yhat_raw

    def mass_ratios(self):
        """Fixed heavy-mass ratios M_i / M_lightest = d_i / d_0 (= m_light,j / m_light,i for the paired light states)."""
        return self.d / self.d[0]

    def yukawa(self, M1):
        """h = i*Y (3x3, columns N by mass) and the three heavy masses (GeV) for lightest heavy mass M1."""
        M = M1 * self.mass_ratios()
        Y = self.yhat() @ np.diag(np.sqrt(M)) / V
        return 1j * Y, M


# --- G2 ---
_e1, _e2 = 0.1553, 0.03259                                     # 2103.02633 Eq. (37)
_yl = dict(ee=0.366354, mm=2.52094, tt=0.293129, me=-0.260999, te=-0.828426)   # Eq. (40)
_Ye = np.conj(np.array([[_yl['ee'] * _e1 * _e2 ** 3, 0, 0],
                        [_yl['me'] * _e1 ** 2 * _e2 ** 2, _yl['mm'] * _e1 * _e2 ** 2, 0],
                        [_yl['te'] * _e2 ** 4, 0, _yl['tt'] * _e1 ** 2]], complex))   # Eq. (14), rows L (e, mu, tau)
_w, _Ul2103 = np.linalg.eigh(_Ye @ _Ye.conj().T)

G2 = {
    '2103.02633': TM1ThreeRHNModel(
        name='2103.02633', par=(14.87, 119.97, 46.94, 7.073e-5, 2.506e-3), Ul=_Ul2103, conj=False,
        status='admitted; zero at tree level; GUT-scale (paper-fit); low predictivity',
        pred=dict(t12=34.353, t13=8.522, t23=48.472, d=285.55, mlight=0.0597, mee=0.0537),
        source='arXiv:2103.02633 Eqs. (20)-(24), (37), (40)-(41)'),
    '1908.02770': TM1ThreeRHNModel(
        name='1908.02770', par=(14.89, 303.21, 215.75, 7.461e-5, 2.551e-3), conj=False,
        status='region-validated (NuFIT 4.0); representative point is a reproducer choice; zero at tree level; '
               'low predictivity',
        source='arXiv:1908.02770 Eqs. (37)-(42), (53)'),
    '2511.16348-C': TM1ThreeRHNModel(
        name='2511.16348-C', par=(14.98, 90.67, 6.34, 7.451e-5, 2.511e-3), conj=False,
        status='region-validated (NuFIT 6.0, Fig. 3-4); representative point is a reproducer choice; zero at tree '
               'level; low predictivity',
        source='arXiv:2511.16348 Eqs. (42)-(47), Figs. 3-4'),
}

# --- G3 ---
_w3 = np.exp(2j * np.pi / 3)
_A = np.array([-1, 2 * _w3 ** 2, 2 * _w3]); _B = np.array([0, -1, 1])   # P23 Y_A(tau_A), P23 Y_B(tau_B)


def _g3_columns(a1, a2, th):
    a1, a2, th = np.radians([a1, a2, th])
    c = np.cos(th) * np.exp(1j * a1); s = np.sin(th) * np.exp(1j * a2)
    Vm = np.array([[c, np.conj(s)], [-s, np.conj(c)]])                    # Eq. (61), alpha_3 = 0
    MD = np.column_stack([_A, _B]) @ Vm                                    # Eq. (62)
    return MD[:, 0], MD[:, 1]


_c1, _c2 = _g3_columns(64.53, 20.38, 43.01)                               # Table 3, BF
# slot 'atm' = paper's N1 (mu1 = 6.33 meV), slot 'sol' = paper's N2 (mu2 = 11.4 meV); eta = 0.
G3 = {
    '1906.02208': TwoRHNModel(
        name='1906.02208', y_atm=_c1, y_sol=_c2, Ul=np.eye(3, dtype=complex), m_a=6.33, r=11.4 / 6.33, eta=0.0,
        pred=dict(s12=np.sin(np.radians(34.33)) ** 2, s13=np.sin(np.radians(8.61)) ** 2,
                  s23=np.sin(np.radians(49.6)) ** 2, d=290 / 180, m2=8.60, m3=50.2, mbb=2.06),
        source='arXiv:1906.02208 Eqs. (54), (59)-(63), Table 3 (BF)'),
}
# Fixed heavy ratio under the paper's Eq. (62): M_N2 / M_N1 = mu1 / mu2 (N2 is the lighter state).
G3_FIXED_RATIO = {'1906.02208': dict(M_sol_over_M_atm=6.33 / 11.4, names=('N1 (paper, mu1)', 'N2 (paper, mu2)'),
                                     ratio_class='fixed (as printed); natural-range if the Dirac-coupling ratio '
                                                 'is freed (open question)', tan_beta=10.0)}


def g3_yukawa(M_lightest, key='1906.02208'):
    """h = i*Y and (M1, M2) for G3 at its fixed ratio, with the admitted convention."""
    m = G3[key]; conv = m.basis()
    r = G3_FIXED_RATIO[key]['M_sol_over_M_atm']           # < 1: N2 ('sol' slot) is the lighter
    return m.yukawa(conv, M_atm=M_lightest / r, M_sol=M_lightest)


MODELS = {**{'G2:' + k: v for k, v in G2.items()}, **{'G3:' + k: v for k, v in G3.items()}}
RUN = {'G3:1906.02208': True, 'G2:2103.02633': False, 'G2:1908.02770': False, 'G2:2511.16348-C': False}
