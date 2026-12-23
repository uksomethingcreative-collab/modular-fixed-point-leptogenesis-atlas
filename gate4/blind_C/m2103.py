import numpy as np
s6 = np.sqrt(6)
def cp(m, ph): return m * np.exp(1j * np.pi * ph)
GLOBAL = dict(a1=cp(54.7737, .05954), a2=cp(61.1089, 1.01548), b1=cp(2.2516, .004161), b2=cp(2.1808, .9956),
              a1p=cp(54.4400, 1.05652), a2p=cp(55.7477, .02208), b1p=cp(2.2924, 1.01751), b2p=cp(2.1003, 1.9799),
              e=cp(.5470, 1.05092), ep=cp(.1625, 1.9962), gp=.3494, r=.1374, eta=1.3330)
LM1 = dict(a1=cp(54.6783, .04920), a2=cp(56.3682, 1.005474), b1=cp(2.3851, .003877), b2=cp(1.9880, .9795),
           a1p=cp(57.8501, 1.02773), a2p=cp(58.1969, .01443), b1p=cp(2.2578, 1.00004372), b2p=cp(2.0927, 1.9788),
           e=cp(.5067, 1.08775), ep=cp(.1507, .2359), gp=.3441, r=.1357, eta=1.3321)
LM2 = dict(a1=cp(54.8850, .05932), a2=cp(60.1485, 1.0321), b1=cp(2.1891, .004274), b2=cp(2.1371, .9949),
           a1p=cp(55.9912, 1.03818), a2p=cp(56.1061, .02192), b1p=cp(2.2935, 1.01113), b2p=cp(2.04182, 1.9794),
           e=cp(.5201, 1.01137), ep=cp(.1631, .04043), gp=.3510, r=.1405, eta=1.3325)
PHI = 0.1
def Ystruct(a1, a2, b1, b2, e, g, f=PHI):
    return np.array([[0, (a1 + a2) * f**3, 0], [(a1 - a2) * f**3, (b1 + b2) * f, e * f**2], [(b1 - b2) * f, 0, g]], complex)
def Ye(p):
    return Ystruct(p['a1'], p['a2'], p['b1'], p['b2'], p['e'], 1.0) - 3 * Ystruct(p['a1p'], p['a2p'], p['b1p'], p['b2p'], p['ep'], p['gp'])
def Ul(p):
    Y = Ye(p); w, U = np.linalg.eigh(Y @ Y.conj().T); return U[:, np.argsort(w)], np.sqrt(w[np.argsort(w)])
def Yhat(p, ma=1.0):
    va = np.array([0, 1, -1], complex); vs = np.array([1, 1 - s6, 1 + s6], complex)
    return np.column_stack([np.sqrt(ma) * va, np.sqrt(p['r'] * ma * np.exp(1j * np.pi * p['eta'])) * vs]), np.ones(2)
