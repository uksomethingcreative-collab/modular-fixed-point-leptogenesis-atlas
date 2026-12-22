"""Validation gate 3 (docs/PLAN.md Section 8): unit tests. Each test returns (name, passed, detail)."""
import numpy as np
from atlas import cp, dedup
from atlas.conventions import mass_basis_yukawa, takagi
from atlas.a5 import MODELS

RNG = np.random.default_rng(20261222)
M_LIGHT = np.array([0.0, 8.6e-12, 50.3e-12])   # GeV, NO with m1 = 0 (typical of the atlas models)


def _rand_unitary(n):
    z = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def test_takagi_degenerate():
    """Takagi factorisation with exactly degenerate masses (2212.10666-like and a degenerate pair)."""
    ok = True
    for d in ([2.0, 2.0, 2.0], [1.0, 1.0, 3.0]):
        q = _rand_unitary(3); M = q @ np.diag(d) @ q.T
        W, dd = takagi(M)
        ok &= np.allclose(dd, sorted(d)) and np.allclose(W @ W.conj().T, np.eye(3)) and np.allclose(W @ np.diag(dd) @ W.T, M)
    return 'Takagi with degenerate masses', bool(ok), 'masses and rebuild correct for full and pair degeneracy'


def test_unitary_dirac_zero():
    """Dirac matrix proportional to a unitary matrix: every flavoured asymmetry vanishes."""
    U = 0.05 * _rand_unitary(3); M = np.array([1e10, 3e11, 2e12])
    st, info = cp.prescreen(U, M, M_LIGHT)
    mx = max(np.abs(E).max() for E in cp.eps_matrices(U, M))
    return 'unitary Dirac matrix -> zero at tree level', st == 'zero at tree level', \
        '%s; max |eps_ab| = %.1e' % (st, mx)


def test_permutation_dirac_zero():
    """Dirac matrix a permutation (P23) times a constant, as suspected in groups G2/G4: zero at tree level."""
    P = 0.02 * np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex) * np.exp(0.7j)
    M = np.array([1e10, 5e10, 4e11])
    st, info = cp.prescreen(P, M, M_LIGHT)
    return 'permutation Dirac matrix -> zero at tree level', st == 'zero at tree level', st


def test_real_hh_flavoured_only():
    """Y^dag Y real with complex Y: unflavoured asymmetry zero, flavoured ones non-zero."""
    O = np.linalg.qr(RNG.normal(size=(3, 3)))[0]          # real orthogonal
    D = np.diag([0.01, 0.03, 0.2])
    U = _rand_unitary(3)                                   # Y = U D O^T  ->  Y^dag Y = O D^2 O^T, real
    Y = U @ D @ O.T; M = np.array([1e10, 4e10, 3e11])
    hh = Y.conj().T @ Y
    st, info = cp.prescreen(Y, M, M_LIGHT)
    unfl = max(abs(np.real(np.trace(E))) for E in cp.eps_matrices(Y, M))
    fl = max(np.abs(np.diag(E)).max() for E in cp.eps_matrices(Y, M))
    ok = st == 'flavoured only' and np.allclose(hh.imag, 0, atol=1e-15) and fl > 1e6 * max(unfl, 1e-30)
    return 'Y^dag Y real -> flavoured only', ok, '%s; max |eps_i| = %.1e, max |eps_ia| = %.1e' % (st, unfl, fl)


def test_degenerate_full_zero():
    Y = 0.01 * (RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)))
    st, info = cp.prescreen(Y, np.array([1e11, 1e11, 1e11]), M_LIGHT)
    return 'three exactly degenerate states -> zero at tree level', st == 'zero at tree level', st


def test_degenerate_pair_third_survives():
    """A degenerate pair among three: the pair's mutual terms are dropped, the third state's terms survive."""
    Y = 0.01 * (RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)))
    st, info = cp.prescreen(Y, np.array([1e11, 1e11, 5e11]), M_LIGHT)
    return 'degenerate pair + third state -> not zero', st == 'non-zero' and info['pairs'] == [(0, 1)], \
        '%s, pairs %s' % (st, info['pairs'])


def test_davidson_ibarra():
    """|eps_1| <= Davidson-Ibarra in the hierarchical limit, over random Casas-Ibarra points (m1 = 0)."""
    viol = 0; worst = 0.0
    for _ in range(300):
        M = np.array([1e10, 1e10 * 10 ** RNG.uniform(2, 4), 1e10 * 10 ** RNG.uniform(4.5, 6)])
        z = RNG.uniform(-2, 2, 3) + 1j * RNG.uniform(-2, 2, 3)
        c, s = np.cos(z), np.sin(z)
        R = np.array([[1, 0, 0], [0, c[0], s[0]], [0, -s[0], c[0]]]) @ \
            np.array([[c[1], 0, s[1]], [0, 1, 0], [-s[1], 0, c[1]]]) @ \
            np.array([[c[2], s[2], 0], [-s[2], c[2], 0], [0, 0, 1]])
        U = _rand_unitary(3)
        Y = U @ np.diag(np.sqrt(M_LIGHT)) @ R @ np.diag(np.sqrt(M)) / 174.0   # v^2 Y M^-1 Y^T = U m U^T
        if np.abs(Y).max() > 1:
            continue
        e1 = abs(np.real(np.trace(cp.eps_matrices(Y, M)[0])))
        di = cp.davidson_ibarra(M[0], M_LIGHT)
        worst = max(worst, e1 / di); viol += e1 > di * (1 + 1e-3)
    return 'Davidson-Ibarra bound (hierarchical)', viol == 0, 'max |eps_1|/DI = %.3f over random points' % worst


def test_takagi():
    """Takagi factorisation of a non-diagonal complex symmetric M_R and the light-mass rebuild check."""
    A = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)); MR = 1e11 * (A + A.T)
    W, d = takagi(MR)
    ok1 = np.allclose(W @ np.diag(d) @ W.T, MR, rtol=1e-10, atol=1e-6 * np.abs(MR).max()) and np.all(d > 0)
    Y = 0.01 * (RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)))
    try:
        Ym, dd = mass_basis_yukawa(Y, MR); ok2 = True
    except ValueError:
        ok2 = False
    return 'Takagi factorisation + m_nu rebuild', ok1 and ok2, 'M = W D W^T: %s; rebuild: %s; masses %s' % (
        ok1, ok2, np.array2string(d, precision=3))


def test_planted_duplicate():
    """Case VIII entered twice, the second in another basis (lepton rephasing, heavy relabelling, re-signing):
    must be merged; case VIII against case VII must not be."""
    m = MODELS['VIII']; c = m.basis()
    Y, M = m.yukawa(c, 2e10, 3e11)
    Y, M = Y[:, :2], np.array(M)
    ph = np.diag(np.exp(1j * RNG.uniform(0, 6, 3)))
    Y2 = ph @ Y[:, ::-1] @ np.diag([1, -1]); M2 = M[::-1]
    Y3, M3 = MODELS['VII'].yukawa(MODELS['VII'].basis(), 2e10, 3e11); Y3, M3 = Y3[:, :2], np.array(M3)
    a = dedup.same_fit(Y, M, Y2, M2); b = dedup.same_fit(Y, M, Y3, M3)
    # scale independence: the same model at other heavy masses has the same Yhat
    Y4, M4 = m.yukawa(c, 7e11, 4e10); c_ = dedup.same_fit(Y, M, Y4[:, :2], np.array(M4))
    return 'planted duplicate merged, distinct models kept apart', a and not b and c_, \
        'VIII vs VIII(other basis): %s; VIII vs VII: %s; VIII at other masses: %s' % (a, b, c_)


TESTS = [test_unitary_dirac_zero, test_permutation_dirac_zero, test_real_hh_flavoured_only, test_degenerate_full_zero,
         test_degenerate_pair_third_survives, test_davidson_ibarra, test_takagi, test_planted_duplicate]
