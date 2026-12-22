"""The A5 modular fixed-point cases X-XIV (Shang, Lu, Ding and King, arXiv:2601.09598, Section 5.1.2) as atlas models.

Same structure as a5.py. Rebuilt by the G7 reproducer (models/reproducers/G7_X-XIV.md); all five admitted.
Charged-lepton stabiliser gamma_l = T, so U_l = 1 (Eq. 5.14). L ~ 3', N_atm^c ~ (1, 0), N_sol^c ~ (1, 2) (Eq. 5.11c);
Y_atm = Y_3'^(2)(tau_atm), Y_sol = Y_3'^(4)(tau_sol). The alignment vectors are the exact surds of Eqs. 5.35, 5.37,
5.39, 5.41, 5.43 (not the 3-digit approximations). m_a (meV), r = m_s/m_a, eta (units of pi) and the predictions are
Table 5. 'P' is the paper's charged-lepton permutation P_l; the convention search (model.convention_scores) picks
the equivalent element of the pre-listed set itself, which differs from P_l by the Clebsch-Gordan P132 of Eq. 3.15
(X: 321, XI: 123, XII: 132, XIII: 231, XIV: 132, all with overall conjugation).
"""
import numpy as np
from .model import TwoRHNModel
pi = np.pi; e = lambda x: np.exp(1j * pi * x)
s5 = np.sqrt(5.0); r2 = np.sqrt(2.0)
# tau_S = i, Y_3'^(2): (1, a_m, a_p) ~ (1, -0.558, -0.316)
a_m = (1 - s5 - 2 * np.sqrt(85 - 38 * s5)) / (2 * r2)
a_p = (1 - s5 + 2 * np.sqrt(85 - 38 * s5)) / (2 * r2)
# images of tau_S, Y_3'^(2): moduli (1, 8.075, 10.363)
b2 = (-1 - s5 + 2 * np.sqrt(85 + 38 * s5)) / (2 * r2)
b3 = (1 + s5 + 2 * np.sqrt(85 + 38 * s5)) / (2 * r2)
# images of tau_ST, Y_3'^(4): entries -2.090 and 0.239
c_big = -(3 + s5 + np.sqrt(30 + 6 * s5)) / (4 * r2)
c_small = (-3 - s5 + np.sqrt(30 + 6 * s5)) / (4 * r2)

cases = {
 'X':   dict(Ya=[1, a_m, a_p], Ys=[1, c_big, c_small], P='312', eta=1.659, r=0.212, ma=24.879,
             pred=dict(s12=0.269, s13=0.02230, s23=0.489, d=1.214, beta=0.034, m2=8.577, m3=50.323, mbb=2.639), chi2=8.443),
 'XI':  dict(Ya=[1, b2 * e(1/5), b3 * e(4/5)], Ys=[1, c_small, c_big], P='132', eta=0.347, r=11.252, ma=0.309,
             pred=dict(s12=0.329, s13=0.02211, s23=0.447, d=1.507, beta=1.244, m2=8.606, m3=50.300, mbb=3.625), chi2=10.640),
 'XII': dict(Ya=[1, b2 * e(3/5), b3 * e(2/5)], Ys=[1, c_small * e(4/5), -c_big * e(1/5)], P='123', eta=1.652, r=11.248, ma=0.309,
             pred=dict(s12=0.329, s13=0.02207, s23=0.552, d=1.493, beta=0.757, m2=8.610, m3=50.297, mbb=3.624), chi2=18.454),
 'XIII':dict(Ya=[1, a_m, a_p], Ys=[1, c_big, c_small], P='213', eta=0.343, r=0.215, ma=24.765,
             pred=dict(s12=0.269, s13=0.02205, s23=0.509, d=1.783, beta=1.968, m2=8.610, m3=50.297, mbb=2.627), chi2=21.992),
 'XIV': dict(Ya=[1, b2 * e(-3/5), b3 * e(-2/5)], Ys=[1, c_small, c_big], P='123', eta=0.434, r=8.255, ma=0.309,
             pred=dict(s12=0.334, s13=0.02154, s23=0.568, d=1.347, beta=0.690, m2=8.627, m3=50.283, mbb=2.632), chi2=24.340),
}
Ul = np.eye(3, dtype=complex)   # gamma_l = T (Eq. 5.14)

MODELS = {k: TwoRHNModel(name=k, y_atm=np.array(c['Ya'], complex), y_sol=np.array(c['Ys'], complex), Ul=Ul,
                         m_a=c['ma'], r=c['r'], eta=c['eta'], pred=c['pred'], source='arXiv:2601.09598')
          for k, c in cases.items()}
