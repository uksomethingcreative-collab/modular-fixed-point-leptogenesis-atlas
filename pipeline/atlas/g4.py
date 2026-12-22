"""Group G4: TM2 from two A4 moduli, Dirac matrix proportional to P23, three heavy neutrinos.

Sources: de Medeiros Varzielas and Lourenco, arXiv:2107.04042 (Table V); Zhang and Zhou, arXiv:2401.17810 (Table 3,
cases A, B, C). Rebuilt by the G4 reproducer (models/reproducers/G4.md).

Structure common to every case. tau_nu = tau_S = i; M_D = y_D v_u P23 (2107.04042 Eq. 51; 2401.17810 Eq. 24);
M_R has the S-invariant texture
    M_R = M0 A3 + g P23 + g' R13,   A3 = [[2,-1,-1],[-1,2,-1],[-1,-1,2]], R13 = antidiagonal permutation
(2401.17810 Eq. 37; 2107.04042 Eq. 50 with c3/3 = M0, c1 = g, c1' = g'), and m_nu = -M_D M_R^-1 M_D^T.
Because M_D is a permutation, the mass-basis Yukawa is y_D P23 W* with W unitary (Takagi of M_R), so
Y^dag Y = |y_D|^2 1 exactly: every tree-level CP asymmetry vanishes (PLAN Section 5: "zero at tree level") at every
parameter point. The heavy masses are M_i = (y_D v_u)^2 / m_i: every heavy-mass ratio is FIXED by the light fit (one
common Dirac coupling cannot rescale single columns). Five free real parameters in the light fit: low predictivity.

Admission (see the report):
  * 2107.04042 NO and IO: admitted, unique convention (charged-lepton permutation identity, U_l = 1, overall
    conjugation). In MODELS.
  * 2401.17810 A, B, C (NO and IO): NOT reproducible from Table 3 as printed (Table 3's (g, g') do not give Table 3's
    observables through Eq. 37 or the paper's own Eq. 44). With g' -> -g' every fit reproduces uniquely (paper's U_l,
    no extra permutation, no conjugation). That sign reading lies outside the pre-listed convention set, so these fits
    are kept in PENDING_RULING, not in MODELS, until the human rules.

Units: Yhat in sqrt(eV) (Yhat Yhat^T = m_nu in the charged-lepton mass basis, after the chosen convention); heavy
masses in GeV. yukawa(M1) returns (h, M) with h = i Y the matrix passed to ULYSSES (CONVENTIONS), Y = Yhat diag(M)^(1/2)/v
(SM-proxy normalisation, v = 174 GeV; these are supersymmetric 3RHN models, so any run is "SM proxy").
"""
from dataclasses import dataclass, field
import numpy as np
from .conventions import V, takagi, angles

D2R = np.pi / 180
S3 = np.sqrt(3.0)
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)
R13 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], complex)
A3 = np.array([[2, -1, -1], [-1, 2, -1], [-1, -1, 2]], complex)
P = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], complex)          # 2401.17810 Eq. 29
UTBM = np.array([[np.sqrt(2 / 3), 1 / S3, 0], [-1 / np.sqrt(6), 1 / S3, -1 / np.sqrt(2)],
                 [-1 / np.sqrt(6), 1 / S3, 1 / np.sqrt(2)]], complex)   # 2107.04042 Eq. 1


def mr_2107(theta, a1, a2, m1, m3):
    """2107.04042: M_R in units (y_D v_u)^2 = 1 eV (so M_i = 1/m_i in eV^-1) from Table V's (theta, alpha1, alpha2 in
    degrees; m1, m3 in eV), via Eqs. 53, 55-57. The (2,2) entry of U_TBM^T M_R U_TBM is fixed by the texture (Eq. 53),
    which is the paper's mass sum rule Eq. 57; the result has exactly the Eq. 50 texture."""
    th, a1, a2 = theta * D2R, a1 * D2R, a2 * D2R
    c, s = np.cos(th), np.sin(th)
    Vr = np.array([[c * np.exp(-1j * a1), 0, s * np.exp(1j * a2)], [0, 1, 0],
                   [s * np.exp(-1j * a2), 0, -c * np.exp(1j * a1)]])          # Eq. 55
    X = Vr.conj() @ np.diag([1 / m1, 0, 1 / m3]) @ Vr.conj().T               # Eq. 56, M2 entry set below
    X[1, 1] = (X[0, 0] - X[2, 2]) / 2 + S3 * X[0, 2]                         # Eq. 53
    return UTBM @ X @ UTBM.T


def mr_2401(g, gp):
    """2401.17810 Eq. 37 (tau_nu = tau_S1), M0 = 1."""
    return A3 + g * P23 + gp * R13


@dataclass
class P23SeesawModel:
    name: str
    MR: np.ndarray            # paper's M_R in units (y_D v_u)^2 = 1 eV, i.e. light m_nu = -P23 MR^-1 P23 in eV
    Ul: np.ndarray            # paper's charged-lepton left rotation (M_l = U_l M_l^diag)
    perm: tuple               # chosen charged-lepton permutation on top of U_l (CONVENTIONS: B = P U_l^dag)
    conj: bool                # chosen overall conjugation
    pred: dict = field(default_factory=dict)
    source: str = ''
    status: str = ''
    labels: tuple = ()

    def B(self):
        return np.eye(3)[list(self.perm)] @ self.Ul.conj().T

    def mnu(self):
        """Light mass matrix (eV) in the charged-lepton mass basis, chosen convention applied."""
        m = -P23 @ np.linalg.inv(self.MR) @ P23.T
        B = self.B(); m = B @ m @ B.T
        return m.conj() if self.conj else m

    def yhat(self):
        """Yhat (sqrt eV), rows e, mu, tau; columns heavy states ascending in mass; and the heavy masses (eV^-1 units)."""
        W, d = takagi(self.MR)
        Yh = 1j * self.B() @ P23 @ W.conj() @ np.diag(1 / np.sqrt(d))     # Yhat Yhat^T = mnu() (before conj)
        if self.conj:
            Yh = Yh.conj()
        o = np.argsort(d)
        Yh, d = Yh[:, o], d[o]
        assert np.allclose(Yh @ Yh.T, self.mnu(), atol=1e-12 * np.abs(self.mnu()).max())
        return Yh, d

    def ratios(self):
        """Fixed heavy-mass ratios M_i / M_1 (ascending)."""
        _, d = self.yhat()
        return d / d[0]

    def partner_light_mass(self):
        """Light mass (eV) paired with each heavy state (M_i = (y_D v_u)^2 / m_i)."""
        _, d = self.yhat()
        return 1 / d

    def yukawa(self, M1):
        """(h, M): h = i Y in the heavy-mass basis (CONVENTIONS), M the three heavy masses (GeV) at lightest mass M1."""
        Yh, _ = self.yhat()
        M = M1 * self.ratios()
        Y = Yh * np.sqrt(1e-9) * np.sqrt(M) / V          # sqrt(eV) -> sqrt(GeV)
        return 1j * Y, M

    def observables(self):
        s12, s13, s23, d, w, order = angles(self.mnu())
        return dict(s12=s12, s13=s13, s23=s23, d=d, m=w, order=order, mee=abs(self.mnu()[0, 0]))


_L = ('3RHN', 'supersymmetric (SM proxy)', 'zero at tree level', 'low predictivity (5 real parameters)',
      'heavy-mass ratios fixed')

MODELS = {
    '2107.04042_NO': P23SeesawModel(
        name='2107.04042_NO', MR=mr_2107(10.51, -67.60, -24.26, 0.0141, 0.0521), Ul=np.eye(3, dtype=complex),
        perm=(0, 1, 2), conj=True, source='arXiv:2107.04042 Table V (NO, paper best fit, chi2 = 9.41)',
        status='Admitted', labels=_L,
        pred=dict(t12=35.72, t23=49.4, t13=8.56, d=224, dm21=7.42e-5, dm31=2.514e-3, mbb=0.0131, chi2=9.41)),
    '2107.04042_IO': P23SeesawModel(
        name='2107.04042_IO', MR=mr_2107(10.56, -95.56, -38.93, 0.0546, 0.0236), Ul=np.eye(3, dtype=complex),
        perm=(0, 1, 2), conj=True, source='arXiv:2107.04042 Table V (IO, chi2 = 12.2; not the paper best fit)',
        status='Admitted', labels=_L,
        pred=dict(t12=35.73, t23=48.4, t13=8.61, d=237, dm21=7.42e-5, dm32=-2.496e-3, mbb=0.0174, chi2=12.2)),
}

# 2401.17810 Table 3: (|g|, arg g, |g'|, arg g') as printed, m_lightest (eV), and the printed predictions.
_T3 = {
    ('A', 'NO'): ((5.08, 6.04, 1.42, 3.49), 0.0126, dict(t12=35.72, t23=49.28, t13=8.58, d=134, al=0.0295, mee=0.0139, a21=354.9, a31=209.8, r2=3.386, r3=4.101, chi2=8.80)),
    ('B', 'NO'): ((1.76, 3.31, 2.46, 5.97), 0.0108, dict(t12=35.72, t23=49.11, t13=8.57, d=228, al=0.0295, mee=0.0022, a21=183.6, a31=335.8, r2=3.706, r3=4.732, chi2=8.80)),
    ('C', 'NO'): ((1.39, 2.37, 2.66, 3.28), 0.0030, dict(t12=35.72, t23=49.35, t13=8.58, d=225, al=0.0296, mee=0.0036, a21=319.8, a31=248.6, r2=5.497, r3=16.527, chi2=8.83)),
    ('A', 'IO'): ((3.91, 1.81, 0.37, 5.48), 0.0658, dict(t12=35.73, t23=49.44, t13=8.60, d=224, al=-0.0297, mee=0.0759, a21=313.6, a31=105.5, r2=1.005, r3=1.256, chi2=8.75)),
    ('B', 'IO'): ((0.78, 0.15, 1.63, 3.99), 0.0329, dict(t12=35.73, t23=49.57, t13=8.59, d=222, al=-0.0298, mee=0.0517, a21=303.0, a31=329.5, r2=1.011, r3=1.818, chi2=8.76)),
    ('C', 'IO'): ((1.92, 6.23, 5.55, 5.74), 0.0231, dict(t12=35.73, t23=49.60, t13=8.59, d=222, al=-0.0297, mee=0.0535, a21=1.6, a31=157.9, r2=1.012, r3=2.384, chi2=8.75)),
}
_UL = {'A': np.eye(3, dtype=complex), 'B': P @ P, 'C': P}      # Eqs. 30-33: tau_l = tau_T1 (A), tau_T2 (B, C)


def _mr_2401_scaled(gm, gph, gpm, gpph, ml, sign):
    """M_R of Eq. 37 with g' -> sign * g', scaled so that the lightest light mass equals Table 3's m_lightest."""
    MR = mr_2401(gm * np.exp(1j * gph), sign * gpm * np.exp(1j * gpph))
    w = np.sort(np.linalg.svd(-P23 @ np.linalg.inv(MR) @ P23, compute_uv=False))
    return MR * w[0] / ml


PENDING_RULING = {
    '2401.17810_%s_%s' % (c, o): P23SeesawModel(
        name='2401.17810_%s_%s' % (c, o), MR=_mr_2401_scaled(*gg, ml, sign=-1), Ul=_UL[c], perm=(0, 1, 2), conj=False,
        source="arXiv:2401.17810 Table 3, case %s %s, read with g' -> -g'" % (c, o),
        status="Not reproducible as printed; reproduces uniquely with g' -> -g' (needs a ruling)", labels=_L, pred=pr)
    for (c, o), (gg, ml, pr) in _T3.items()}
