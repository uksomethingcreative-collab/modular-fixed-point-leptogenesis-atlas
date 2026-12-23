import numpy as np
w = np.exp(2j * np.pi / 3)
def dlogeta(t, N=400):
    """d/dt log eta(t) = 2 pi i (1/24 - sum n q^n/(1-q^n))"""
    q = np.exp(2j * np.pi * t); n = np.arange(1, N + 1)
    return 2j * np.pi * (1 / 24 - np.sum(n * q**n / (1 - q**n)))
def Y2(t):
    # Feruglio 1706.08749 / paper Eq. 97 with eta'(x)/eta(x) = dlogeta(x) (derivative wrt the argument)
    a, b, c, d = dlogeta(t / 3), dlogeta((t + 1) / 3), dlogeta((t + 2) / 3), dlogeta(3 * t)
    Y1 = 1j / (2 * np.pi) * (a + b + c - 27 * d)
    Y2_ = -1j / np.pi * (a + w**2 * b + w * c)
    Y3 = -1j / np.pi * (a + w * b + w**2 * c)
    return np.array([Y1, Y2_, Y3])
def Y6(t):
    Y1, Y2_, Y3 = Y2(t)
    I = np.array([Y1**3 + 2 * Y1 * Y2_ * Y3, Y1**2 * Y2_ + 2 * Y2_**2 * Y3, Y1**2 * Y3 + 2 * Y3**2 * Y2_])
    II = np.array([Y3**3 + 2 * Y1 * Y2_ * Y3, Y3**2 * Y1 + 2 * Y1**2 * Y2_, Y3**2 * Y2_ + 2 * Y2_**2 * Y1])
    return I, II
if __name__ == '__main__':
    t = 3j; q = np.exp(2j * np.pi * t)
    print('check Y1 ~ 1+12q:', Y2(t)[0], 1 + 12 * q + 36 * q**2)
    s3 = np.sqrt(3)
    y = Y2(1j); print('Y2(i)/Y1:', y / y[0], ' expect (1, 1-s3, s3-2)=', 1 - s3, s3 - 2)
    I, II = Y6(1j); print('Y6I(i):', I / I[0]); print('Y6II(i):', II / II[0], ' expect (1,-2-s3,1+s3)')
    y = Y2((-1 + 1j) / 2); print('Y2((-1+i)/2):', np.round(y / y[0], 6))
    print('  (1+s3)w =', (1 + s3) * w, ' (-2-s3)w^2 =', (-2 - s3) * w**2, ' (1-s3)w=', (1 - s3) * w, '(s3-2)w^2=', (s3 - 2) * w**2)
