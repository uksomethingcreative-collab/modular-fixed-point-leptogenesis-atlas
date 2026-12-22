"""Group G1: CSD(1 +- sqrt6) Littlest (Modular) Seesaw cases, as atlas models.

Rebuilt by the G1 reproducer (models/reproducers/G1.md). Every case has two right-handed neutrinos with a diagonal
M_R (2103.16311: diagonal to the paper's own approximation, Eq. 39-41) and the light matrix
    m_nu = m_a y_atm y_atm^T + m_s e^{i pi eta} y_sol y_sol^T,
y_atm = (0, 1, -1), y_sol = (1, n, 2 - n) with n = 1 +- sqrt6, transcribed literally from each paper's own light
mass matrix (not from the quoted alignment vectors, which differ from the m_nu rows by the S4 Clebsch-Gordan row
swap 2 <-> 3). Charged-lepton mixing U_l is the identity for the low-scale cases; for 2103.16311 it is Eq. (51); for
2309.15901 it is rebuilt from the lower-triangular Y_l of Eqs. (24b), (34), (35).

MODELS holds the admitted cases and the convention-ambiguous candidates (flag 'convention-ambiguous'), each at its
paper benchmark. PENDING holds 1910.03460 case B, which passes admission only under the looser reading of the
last-digit tolerance (see the report); it is not in MODELS until the human rules.

Each model's admitted convention (permutation P of the charged-lepton basis, overall conjugation) is stored in
`admitted` and returned by basis(); it equals the best-scoring element of TwoRHNModel.convention_scores (checked in
_check()). For 2103.16311 and 2309.15901 the admitted element is "conjugate the paper's m_nu, then rotate by the
paper's U_l"; in TwoRHNModel's parametrisation (rotate, then conjugate) this is U_l -> U_l^*, which is how it is
stored here.

Heavy masses. Every ratio is free (PLAN Section 4) except 2103.16311, whose ratio M_sol/M_atm = phi~^2 M1^(0)/M1^(8)
(phi~ = 0.1, Eq. 39) is natural-range: scan M_sol/M_atm in [1e-3, 1e-1] (O(1) coefficient ratio in [0.1, 10]),
central value 1e-2. Yhat does not depend on the heavy masses for any G1 model (M_R diagonal), so
yukawa(conv, M_atm, M_sol) gives the heavy-mass-basis Yukawa (times i, as ULYSSES wants) at any scanned point.
"""
from dataclasses import dataclass, field
import numpy as np
from .model import TwoRHNModel
from .conventions import V

s6 = np.sqrt(6.0)
ATM = np.array([0, 1, -1], complex)
SOL_P = np.array([1, 1 + s6, 1 - s6], complex)   # (1, n, 2-n), n = 1 + sqrt6
SOL_M = np.array([1, 1 - s6, 1 + s6], complex)   # (1, n, 2-n), n = 1 - sqrt6 (= "flipped" 1 + sqrt6)
I3 = np.eye(3, dtype=complex)

# 2103.16311 Eq. (51): charged-lepton diagonalisation matrix at the best fit (4 digits as printed)
UL_2103 = np.array([[-0.2763 + 0.9247j, -0.0750 + 0.2510j, 0.000063 - 0.00021j],
                    [0.2520 - 0.0308j, -0.9284 + 0.1135j, 0.2446 - 0.0299j],
                    [-0.0643, 0.2379, 0.9692]], complex)


def _ul_2309():
    """2309.15901: U_l from Y_l Y_l^dag, Y_l lower triangular (Eq. 24b, rows = L), eps from Eq. (34), y's from Eq. (35)."""
    eT, eF = 4.877e-2, 1.224e-2
    c = lambda a, ph: a * np.exp(1j * ph)
    Yl = np.array([[c(1.0740, 2.48) * eF ** 3, 0, 0],
                   [c(1.0000, 2.62) * eF ** 2 * eT, c(2.9497, -0.389) * eF ** 2, 0],
                   [c(1.0000, 0.495) * eF * eT ** 2, c(4.0000, 0.490) * eF * eT, c(0.54344, 1.31) * eF]])
    return np.linalg.eigh(Yl @ Yl.conj().T)[1]


UL_2309 = _ul_2309()


@dataclass
class G1Model(TwoRHNModel):
    admitted: tuple = ((0, 1, 2), False)       # (perm, conj) chosen at admission (final; CONVENTIONS)
    status: str = 'admitted'                   # 'admitted' | 'convention-ambiguous' | 'pending ruling'
    ratio_class: str = 'free'                  # 'free' | 'natural-range'
    ratio_range: tuple = None                  # (min, max) of M_sol/M_atm for natural-range
    ratio_central: float = None
    labels: tuple = ()                         # e.g. ('paper-fit', 'high-scale Yukawa, not run')
    tan_beta: float = 10.0
    n_free: int = 3                            # free real parameters in the light fit (see report)
    notes: str = ''

    def basis(self):
        perm, conj = self.admitted
        for c in self.convention_scores():
            if tuple(c['perm']) == tuple(perm) and c['conj'] == conj:
                return c
        raise RuntimeError('admitted convention not found')

    def yhat(self):
        """Yhat = v Y diag(M)^(-1/2) (columns atm, sol), independent of the heavy masses; v = V as in A5."""
        conv = self.basis()
        ca, cs = self.columns(conv, 1.0, 1.0)
        return V * np.column_stack([ca, cs]) / 1j

    def benchmark_yukawa(self, M_atm=None, M_sol=None):
        """Heavy-mass-basis i*Y and masses at a reference point (natural-range: the central ratio, M_atm = 1e12 GeV)."""
        if M_atm is None:
            M_atm = 1e12
        if M_sol is None:
            M_sol = M_atm * (self.ratio_central if self.ratio_central else 0.1)
        return self.yukawa(self.basis(), M_atm, M_sol)


def _m(name, ys, m_a, r, eta, pred, src, Ul=I3, **kw):
    return G1Model(name=name, y_atm=ATM.copy(), y_sol=np.array(ys, complex), Ul=Ul, m_a=m_a, r=r, eta=eta,
                   pred=pred, source=src, **kw)


GUT = ('paper-fit', 'high-scale Yukawa, not run')

MODELS = {
    # 2211.00654 Table 4, n = 1+sqrt6, NuFit 5.1 with SK (chi2 1.87); r = mb/ma, mb = 2.30 meV
    '2211.00654_CSD(1+sqrt6)': _m('2211.00654_CSD(1+sqrt6)', SOL_P, 2.30 / 0.074, 0.074, 1.24,
        dict(s12=np.sin(np.radians(34.33)) ** 2, s13=np.sin(np.radians(8.62)) ** 2, s23=np.sin(np.radians(42.03)) ** 2,
             d=257 / 180, m2=np.sqrt(74.2), m3=np.sqrt(2510), mbb=2.30),
        'arXiv:2211.00654 Eq. (14)-(15), Table 4 (with SK)', admitted=((0, 1, 2), True)),
    # 2211.00654 Table 4, n = 1-sqrt6, with SK (chi2 25.79): the no-SK row (chi2 4.96) is not reproducible as printed
    '2211.00654_CSD(1-sqrt6)': _m('2211.00654_CSD(1-sqrt6)', SOL_M, 2.33 / 0.077, 0.077, 0.74,
        dict(s12=np.sin(np.radians(34.28)) ** 2, s13=np.sin(np.radians(8.82)) ** 2, s23=np.sin(np.radians(46.76)) ** 2,
             d=277 / 180, m2=np.sqrt(71.5), m3=np.sqrt(2520), mbb=2.33),
        'arXiv:2211.00654 Eq. (14)-(15), Table 4 (with SK)', admitted=((0, 1, 2), True),
        notes='benchmark is the with-SK row; the paper\'s lower-chi2 no-SK row fails the mass test (flagged)'),
    # 2304.05958 Table 5, without SK (the paper's best fit), Eq. (39)
    '2304.05958_CSD(1-sqrt6)': _m('2304.05958_CSD(1-sqrt6)', SOL_M, 31.47, 2.28 / 31.47, 1.24,
        dict(s12=np.sin(np.radians(34.34)) ** 2, s13=np.sin(np.radians(8.54)) ** 2, s23=np.sin(np.radians(48.31)) ** 2,
             d=284 / 180, m2=np.sqrt(74.2), m3=np.sqrt(2510), mbb=2.28),
        'arXiv:2304.05958 Eq. (39), Table 5 (without SK)', admitted=((0, 1, 2), False)),
    # 2312.09010 Table 2 natural fit, Eq. (31) (flipped CSD(1+sqrt6) = (1, 1-sqrt6, 1+sqrt6)); M_e taken diagonal
    '2312.09010_natural': _m('2312.09010_natural', SOL_M, 31.47, 2.32 / 31.47, 1.24,
        dict(s12=np.sin(np.radians(34.34)) ** 2, s13=np.sin(np.radians(8.54)) ** 2, s23=np.sin(np.radians(48.31)) ** 2,
             d=284 / 180, m2=np.sqrt(74.2), m3=np.sqrt(2510), mbb=2.32),
        'arXiv:2312.09010 Eq. (31), Table 2 (natural fit)', admitted=((0, 1, 2), False), labels=GUT, tan_beta=10.0,
        notes='off-diagonal M_e entries only bounded (<0.7), set to zero (paper: predictions practically identical)'),
    # 2601.09598 Table 3, S4' cases A and B, Eqs. (4.15), (4.16) (charged-lepton diagonal basis)
    '2601.09598_S4p_A': _m('2601.09598_S4p_A', SOL_M, 30.991, 0.074, 0.750,
        dict(s12=0.318, s13=0.02260, s23=0.544, d=1.561, m2=8.520, m3=50.362, mbb=2.308),
        'arXiv:2601.09598 Eq. (4.15), Table 3', admitted=((0, 1, 2), True)),
    '2601.09598_S4p_B': _m('2601.09598_S4p_B', SOL_P, 31.092, 0.074, 1.247,
        dict(s12=0.318, s13=0.02250, s23=0.454, d=1.436, m2=8.542, m3=50.347, mbb=2.305),
        'arXiv:2601.09598 Eq. (4.16), Table 3', admitted=((0, 1, 2), True)),
    # 2103.16311 Eq. (41), Table 4 (ms/ma, eta), Eq. (48) (ma), Eq. (51) (U_l); GUT-scale fit with charged-lepton corrections
    '2103.16311': _m('2103.16311', SOL_M, 22.896, 0.1374, 1.3330,
        dict(s12=0.30402, s13=0.02219, s23=0.57302, d=197.01325 / 180, m2=8.61394, m3=50.17078, mbb=3.366),
        'arXiv:2103.16311 Eqs. (41), (48), (51), Tables 4-5', Ul=UL_2103.conj(), admitted=((0, 1, 2), True),
        ratio_class='natural-range', ratio_range=(1e-3, 1e-1), ratio_central=1e-2, labels=GUT, tan_beta=10.0,
        n_free=22, notes='M_R off-diagonal M1\'^(6) phi~^3 neglected as in the paper (Eq. 40); low-predictivity by strict count'),
    # 2309.15901 Eq. (33), (35): n = 1+sqrt6 benchmark; m_a not printed (fixed here by chi2 over the scale only)
    '2309.15901_CSD(1+sqrt6)_conjfirst': _m('2309.15901_CSD(1+sqrt6)_conjfirst', SOL_P, 31.339, 0.07317, 1.2378,
        dict(s12=0.3181, s13=0.02227, s23=0.4510, d=253.74 / 180, m2=8.612, m3=50.067, mbb=2.292),
        'arXiv:2309.15901 Eqs. (24b), (33)-(35)', Ul=UL_2309.conj(), admitted=((0, 1, 2), True),
        status='convention-ambiguous', labels=GUT, tan_beta=5.0, n_free=12,
        notes='only chi2 ~ 1.9 is quoted; pred here = our rebuild (not the paper\'s); m_a not printed'),
    '2309.15901_CSD(1+sqrt6)_rotfirst': _m('2309.15901_CSD(1+sqrt6)_rotfirst', SOL_P, 31.339, 0.07317, 1.2378,
        dict(s12=0.3181, s13=0.02226, s23=0.4642, d=257.17 / 180, m2=8.612, m3=50.067, mbb=2.292),
        'arXiv:2309.15901 Eqs. (24b), (33)-(35)', Ul=UL_2309, admitted=((0, 1, 2), True),
        status='convention-ambiguous', labels=GUT, tan_beta=5.0, n_free=12,
        notes='only chi2 ~ 1.9 is quoted; pred here = our rebuild (not the paper\'s); m_a not printed'),
}

PENDING = {
    # 1910.03460 Table 4 case B, Eq. (79): delta misses the strict (+-half digit) tolerance by 0.23 deg
    '1910.03460_B': _m('1910.03460_B', SOL_M, 31.355, 0.074, 0.758,
        dict(s12=0.318, s13=0.0223, s23=0.553, d=2 - 0.426, m2=8.610, m3=50.264, mbb=2.300),
        'arXiv:1910.03460 Eq. (79), Table 4', admitted=((0, 1, 2), True), status='pending ruling'),
}


def _check():
    """The stored convention must be the best-scoring element of the pre-listed set, as in A5."""
    for d in (MODELS, PENDING):
        for k, m in d.items():
            best = m.convention_scores()[0]
            assert (tuple(best['perm']), best['conj']) == (tuple(m.admitted[0]), m.admitted[1]), k
