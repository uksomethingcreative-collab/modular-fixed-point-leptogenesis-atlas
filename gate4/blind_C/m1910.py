import numpy as np
from a4forms import Y2 as A4Y2, Y6 as A4Y6
s6, s3 = np.sqrt(6), np.sqrt(3); w = np.exp(2j * np.pi / 3)
def e(x): return np.exp(1j * np.pi * x)
VA = np.array([0, 1, -1], complex)
def B(p):   # Eq. 79: ma (0,1,-1)^2 + ms e^{i eta} (1,1-s6,1+s6)^2
    vs = np.array([1, 1 - s6, 1 + s6], complex)
    return np.column_stack([np.sqrt(p['ma']) * VA, np.sqrt(p['ma'] * p['r'] * e(p['eta'])) * vs]), np.ones(2), ['N_atm', 'N_sol']
def S4W6(p):  # Eqs. 86-89
    YI = np.array([1, (1 + s6) * w**2, (1 - s6) * w]); YII = np.array([1, (1 - np.sqrt(1.5)) * w**2, (1 + np.sqrt(1.5)) * w])
    Ys = p['r1'] * e(p['eta1']) * YI + p['r2'] * e(p['eta2']) * YII
    return np.sqrt(p['ma']) * np.column_stack([VA, Ys]), np.ones(2), ['N_atm', 'N_sol']
_ya = A4Y2((-1 + 1j) / 2); YATM_A4 = _ya / _ya[0]
_I, _II = A4Y6(1j); YI_A4, YII_A4 = _I / _I[0], _II / _II[0]
def A42(p):   # Eqs. 100-101 with Eq. 88
    Ys = p['r1'] * e(p['eta1']) * YI_A4 + p['r2'] * e(p['eta2']) * YII_A4
    return np.sqrt(p['ma']) * np.column_stack([YATM_A4, Ys]), np.ones(2), ['N_atm', 'N_sol']
def S43(p):   # Eq. 94 (r1, r2 relative to ma)
    vs = np.array([1, 1 - s6, 1 + s6], complex); vd = np.array([1, 1j * w**2 / np.sqrt(2), 1j * w / np.sqrt(2)])
    return np.sqrt(p['ma']) * np.column_stack([VA, np.sqrt(p['r1'] * e(p['eta1'])) * vs, np.sqrt(p['r2'] * e(p['eta2'])) * vd]), np.ones(3), ['N_atm', 'N_sol', 'N_dec']
def A43(p):   # Eq. 103
    va = np.array([1, -2 + s3, 1 - s3], complex); vs = np.ones(3, complex); vd = np.array([1, -0.5, 1], complex)
    return np.sqrt(p['ma']) * np.column_stack([va, np.sqrt(p['r1'] * e(p['eta1'])) * vs, np.sqrt(p['r2'] * e(p['eta2'])) * vd]), np.ones(3), ['N_atm', 'N_sol', 'N_dec']
# sanity: explicit matrices of Eq. 94 / 103
def S43_explicit(p):
    M1 = np.array([[0, 0, 0], [0, 1, -1], [0, -1, 1]], complex)
    M2 = np.array([[1, 1 - s6, 1 + s6], [1 - s6, 7 - 2 * s6, -5], [1 + s6, -5, 7 + 2 * s6]], complex)
    M3 = 0.5 * np.array([[2, np.sqrt(2) * 1j * w**2, np.sqrt(2) * 1j * w], [np.sqrt(2) * 1j * w**2, -w, -1], [np.sqrt(2) * 1j * w, -1, -w**2]])
    return p['ma'] * (M1 + p['r1'] * e(p['eta1']) * M2 + p['r2'] * e(p['eta2']) * M3)
