"""Blind shard B: rebuild of arXiv:2601.09598 cases from the paper alone.
Light-neutrino matrix (paper Eq. 3.11): M_nu = ma A A^T + ms e^{i eta} S S^T, with A, S the Dirac columns in the
basis where the paper's U_l acts (CG rearrangement P132 included, paper Sec. 3 and Eq. 4.15)."""
import numpy as np
s2, s5 = np.sqrt(2), np.sqrt(5)
ph = lambda k: np.exp(1j*np.pi*k/5)          # e^{i k pi/5}
phi = (1+s5)/2
P132 = np.array([[1,0,0],[0,0,1],[0,1,0]], float)

# ---- A5 representation matrices (Appendix B, Eq. B.2) ----
w5 = np.exp(2j*np.pi/5)
S3 = np.array([[1,-s2,-s2],[-s2,-phi,1/phi],[-s2,1/phi,-phi]])/s5
T3 = np.diag([1,w5,w5**4])
S3p = np.array([[-1,s2,s2],[s2,-1/phi,phi],[s2,phi,-1/phi]])/s5
T3p = np.diag([1,w5**2,w5**3])

# ---- U_l for gamma_l = ST (Eqs. 5.12, 5.13) ----
a, b = np.sqrt(75+30*s5), np.sqrt(75-15*s5)
Ul3 = np.array([[2*a*ph(4), 2*b*ph(4), 2*b*ph(-1)],
                [2*b*ph(-2), (15+a)*ph(3), (15-a)*ph(3)],
                [2*b, 15-a, 15+a]])/30
c, d = np.sqrt(75+15*s5), np.sqrt(75-30*s5)
Ul3p = np.array([[2*c*ph(-2), 2*c*ph(3), 2*d*ph(-2)],
                 [(15+d)*ph(1), (15-d)*ph(1), 2*c*ph(-4)],
                 [15-d, 15+d, 2*c]])/30

# ---- alignment building blocks ----
r1090m, r1090p = np.sqrt(1090-58*s5), np.sqrt(1090+58*s5)
r85m, r85p = np.sqrt(85-38*s5), np.sqrt(85+38*s5)
r30m, r30p = np.sqrt(30-6*s5), np.sqrt(30+6*s5)
q = 22*s2
A148, A214 = (11+11*s5-r1090m)/q, (11+11*s5+r1090m)/q      # 0.148, 2.140
A685, A156 = (11-11*s5+r1090p)/q, (-11+11*s5+r1090p)/q     # 0.685, 1.560
B558, B316 = (1-s5-2*r85m)/(2*s2), (1-s5+2*r85m)/(2*s2)   # -0.558, -0.316
C585, C855 = (-3+s5+r30m)/(4*s2), (3-s5+r30m)/(4*s2)       # 0.585, 0.855
D239, D209 = (-3-s5+r30p)/(4*s2), -(3+s5+r30p)/(4*s2)      # 0.239, -2.090
E8, E10 = (-1-s5+2*r85p)/(2*s2), (1+s5+2*r85p)/(2*s2)      # 8.075, 10.363
G = (1-s5)/(2*s2)                                          # -0.437
H = (1+s5)/(2*s2)                                          # 1.144

I3 = np.eye(3)
# S4' flavour basis (Eqs. 4.13-4.16): Uℓ = 1 there; vectors as entering M_nu (Eq. 4.15/4.16, CG applied)
CASES = {
 "2601.09598_S4p_A": dict(rep="S4'", Ul=I3, Pl="123", cg=False,
     A=np.array([0,1,-1.]), S=np.array([1,1-np.sqrt(6),1+np.sqrt(6)]),
     fit=(30.991,0.074,0.750), obs=(0.318,0.02260,0.544,1.561,1.544,8.520,50.362,2.308)),
 "2601.09598_S4p_B": dict(rep="S4'", Ul=I3, Pl="123", cg=False,
     A=np.array([0,1,-1.]), S=np.array([1,1+np.sqrt(6),1-np.sqrt(6)]),
     fit=(31.092,0.074,1.247), obs=(0.318,0.02250,0.454,1.436,0.461,8.542,50.347,2.305)),
 "2601.09598_A5_I": dict(rep="3", Ul=Ul3, Pl="321", cg=True,
     A=np.array([1,(-3+11j)/(13*s2),(-3+11j)/(13*s2)]), S=np.array([1,D239,D209]),
     fit=(26.749,0.090,1.223), obs=(0.295,0.02221,0.486,1.381,1.220,8.577,50.323,3.591)),
 "2601.09598_A5_II": dict(rep="3", Ul=Ul3, Pl="231", cg=True,
     A=np.array([1,A148*ph(-4),A214*ph(4)]), S=np.array([1,H*ph(4),H*ph(-4)]),
     fit=(7.596,0.609,1.313), obs=(0.305,0.02233,0.485,1.019,0.318,8.589,50.314,3.213)),
 "2601.09598_A5_III": dict(rep="3", Ul=Ul3, Pl="231", cg=True,
     A=np.array([1,A685*ph(2),A156*ph(3)]), S=np.array([1,G,G]),
     fit=(11.223,1.047,1.331), obs=(0.305,0.02233,0.512,1.155,1.895,8.576,50.324,3.521)),
 "2601.09598_A5_IV": dict(rep="3'", Ul=Ul3p, Pl="321", cg=True,
     A=np.array([1,B558,B316]), S=np.array([1,C585*ph(4),C855*ph(1)]),
     fit=(38.658,0.169,1.348), obs=(0.303,0.02231,0.456,1.438,1.047,8.578,50.323,3.642)),
 "2601.09598_A5_V": dict(rep="3", Ul=Ul3, Pl="231", cg=True,
     A=np.array([1,A148*ph(4),A214*ph(-4)]), S=np.array([1,C585*ph(2),C855*ph(3)]),
     fit=(8.457,0.749,1.177), obs=(0.295,0.02238,0.512,1.616,0.774,8.603,50.302,3.606)),
 "2601.09598_A5_VI": dict(rep="3'", Ul=Ul3p, Pl="231", cg=True,
     A=np.array([1,-B558*ph(1),-B316*ph(-1)]), S=np.array([1,C585*ph(2),C855*ph(3)]),
     fit=(38.658,0.169,0.652), obs=(0.303,0.02232,0.544,1.562,0.953,8.572,50.326,3.641)),
 "2601.09598_A5_VII": dict(rep="3", Ul=Ul3, Pl="312", cg=True,
     A=np.array([1,A156*ph(-3),A685*ph(-2)]), S=np.array([1,G,G]),
     fit=(11.219,1.050,0.670), obs=(0.305,0.02231,0.487,1.844,0.104,8.596,50.309,3.521)),
 "2601.09598_A5_VIII": dict(rep="3'", Ul=Ul3p, Pl="321", cg=True,
     A=np.array([1,B558,B316]), S=np.array([1,C855*ph(-3),C585*ph(-2)]),
     fit=(37.369,0.230,0.328), obs=(0.305,0.02244,0.575,1.197,1.460,8.571,50.327,3.602)),
 "2601.09598_A5_IX": dict(rep="3", Ul=Ul3, Pl="321", cg=True,
     A=np.array([1,A685*ph(2),A156*ph(3)]), S=np.array([1,G,G]),
     fit=(10.899,1.113,1.686), obs=(0.305,0.02222,0.514,1.981,1.683,8.597,50.308,3.215)),
 "2601.09598_A5_XI": dict(rep="3'", Ul=I3, Pl="132", cg=True,
     A=np.array([1,E8*ph(1),E10*ph(4)]), S=np.array([1,D239,D209]),
     fit=(0.309,11.252,0.347), obs=(0.329,0.02211,0.447,1.507,1.244,8.606,50.300,3.625)),
 "2601.09598_A5_XII": dict(rep="3'", Ul=I3, Pl="123", cg=True,
     A=np.array([1,E8*ph(3),E10*ph(2)]), S=np.array([1,D239*ph(4),-D209*ph(1)]),
     fit=(0.309,11.248,1.652), obs=(0.329,0.02207,0.552,1.493,0.757,8.610,50.297,3.624)),
 "2601.09598_A5_XIV": dict(rep="3'", Ul=I3, Pl="123", cg=True,
     A=np.array([1,E8*ph(-3),E10*ph(-2)]), S=np.array([1,D239,D209]),
     fit=(0.309,8.255,0.434), obs=(0.334,0.02154,0.568,1.347,0.690,8.627,50.283,2.632)),
}
OBSNAMES = ["s12sq","s13sq","s23sq","delta_pi","beta_pi","m2","m3","mbb"]

def perm(p):
    """Paper's P_{ijk} (Eq. 3.8): row r has a 1 in column p[r]-1... read off Eq. 3.8: P231 = [[0,1,0],[0,0,1],[1,0,0]]."""
    M = np.zeros((3,3)); idx = [int(ch)-1 for ch in p]
    for r, col in enumerate(idx): M[r, col] = 1
    return M
