"""CP asymmetries, washout and the tree-level CP pre-screen (docs/PLAN.md Section 5).

Conventions: Y has rows (e, mu, tau) and columns N_i in the heavy-mass basis (CONVENTIONS); the asymmetry is the
SM type-I one at T = 0 (vertex + self-energy, lepton-number-violating and -conserving terms), as in A5's validated
density-matrix solver (`solvers/mydme.eps_matrix`, which this module wraps).
"""
import numpy as np
from .conventions import V
from .solvers.mydme import eps_matrix as _eps_matrix_sm

MSTAR_SM = 1.08e-12      # GeV (1.08e-3 eV), equilibrium neutrino mass, SM
DEGENERATE_RTOL = 1e-9   # heavy masses closer than this (relative) count as exactly degenerate


def eps_matrices(Y, M):
    """Full flavoured asymmetry matrices eps^(i)_{alpha beta} for each heavy state i (list of 3x3)."""
    Y = np.asarray(Y, complex); M = np.asarray(M, float)
    keep = [j for j in range(len(M)) if not np.allclose(Y[:, j], 0)]
    out = []
    for i in range(len(M)):
        if i not in keep:
            out.append(np.zeros((3, 3), complex)); continue
        out.append(_eps_matrix_sm(Y, M, i))
    return out


def eps_flavoured(Y, M, i=0):
    """Diagonal (flavoured) asymmetries eps_{i alpha}, alpha = e, mu, tau."""
    return np.real(np.diag(eps_matrices(Y, M)[i]))


def washout(Y, M, i=0, mstar=MSTAR_SM, v=V):
    """K_{i alpha} = m~_{i alpha} / m*, with m~_{i alpha} = v^2 |Y_{alpha i}|^2 / M_i."""
    Y = np.asarray(Y, complex)
    return v ** 2 * np.abs(Y[:, i]) ** 2 / M[i] / mstar


def davidson_ibarra(M1, m_light, v=V):
    """Upper bound on |eps_1| in the hierarchical limit: 3 M1 (m3 - m1) / (16 pi v^2), masses in GeV."""
    m = np.sort(np.asarray(m_light, float))
    return 3 * M1 * (m[-1] - m[0]) / (16 * np.pi * v ** 2)


def invariants(Y):
    """Basis-independent CP invariants for the pre-screen (PLAN Section 5)."""
    Y = np.asarray(Y, complex); hh = Y.conj().T @ Y; n = Y.shape[1]
    unfl = {(i, j): np.imag(hh[i, j] ** 2) for i in range(n) for j in range(n) if i < j}
    fl = {}
    for a in range(3):
        for i in range(n):
            for j in range(n):
                if i != j:
                    fl[(a, i, j, 'ij')] = np.imag(np.conj(Y[a, i]) * Y[a, j] * hh[i, j])
                    fl[(a, i, j, 'ji')] = np.imag(np.conj(Y[a, i]) * Y[a, j] * hh[j, i])
    return unfl, fl


def degenerate_pairs(M, rtol=DEGENERATE_RTOL):
    M = np.asarray(M, float)
    return [(i, j) for i in range(len(M)) for j in range(i + 1, len(M)) if abs(M[i] - M[j]) <= rtol * max(M[i], M[j])]


def prescreen(Y, M, m_light):
    """Tree-level CP status: 'zero at tree level', 'flavoured only' or 'non-zero'.

    Degeneracy is tested first: the mutual terms of a degenerate pair are set to zero (the basis inside a degenerate
    subspace is arbitrary) and only the remaining terms are evaluated. An element counts as zero below 1e-12 of
    the Davidson-Ibarra value at the same M1.
    """
    Y = np.asarray(Y, complex); M = np.asarray(M, float)
    active = [j for j in range(len(M)) if not np.allclose(Y[:, j], 0)]
    Ya, Ma = Y[:, active], M[active]
    pairs = degenerate_pairs(Ma)
    thr = 1e-12 * davidson_ibarra(Ma.min(), m_light)
    hh = Ya.conj().T @ Ya
    full_max, unfl_max = 0.0, 0.0
    for i in range(len(Ma)):
        E = np.zeros((3, 3), complex)
        for j in range(len(Ma)):
            if j == i or (min(i, j), max(i, j)) in pairs:
                continue
            Yp = Ya[:, [i, j]]; Mp = Ma[[i, j]]
            E += _eps_matrix_sm(Yp, Mp, 0)
        full_max = max(full_max, np.abs(E).max())
        unfl_max = max(unfl_max, abs(np.real(np.trace(E))))
    if len(pairs) and len(pairs) == len(Ma) * (len(Ma) - 1) // 2:
        return 'zero at tree level', dict(reason='fully degenerate', pairs=pairs, max_eps=0.0)
    if full_max < thr:
        return 'zero at tree level', dict(reason='all flavoured asymmetries vanish', pairs=pairs, max_eps=full_max)
    if unfl_max < thr:
        return 'flavoured only', dict(pairs=pairs, max_eps=full_max, max_unflavoured=unfl_max)
    return 'non-zero', dict(pairs=pairs, max_eps=full_max, max_unflavoured=unfl_max)
