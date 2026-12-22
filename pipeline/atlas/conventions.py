"""Conventions of pipeline/CONVENTIONS.md, as code.

PMNS convention: m_nu = U diag(m_i) U^T (as A5's a5_lepto.angles), PDG parametrisation, Jarlskog
J = Im(U_mu3 U_e2 U*_mu2 U*_e3). Mass states are labelled as in the PDG: m2 > m1 with Delta m^2_21 the small
splitting; for inverted ordering the ascending order m3 < m1 < m2 is relabelled (A5's code assumed normal).
"""
import numpy as np

V = 174.0            # GeV, m_D = V * Y
ETA_OBS = 6.1e-10    # target baryon asymmetry, used everywhere


def _ordered_eigensystem(m):
    """Eigenvectors of m m^dagger with columns ordered as PDG states (1, 2, 3); returns (masses, U, ordering)."""
    w, U = np.linalg.eigh(m @ m.conj().T)          # ascending |m_i|^2
    w = np.sqrt(np.abs(w))
    d = np.diff(w ** 2)                            # splittings between neighbours in ascending order
    if d[0] < d[1]:                                # small splitting at the bottom: normal ordering
        return w, U, 'NO'
    idx = [1, 2, 0]                                # ascending (m3, m1, m2) -> (m1, m2, m3)
    return w[idx], U[:, idx], 'IO'


def angles(m):
    """(s12^2, s13^2, s23^2, delta in degrees [0,360), masses (m1,m2,m3), ordering) for m = U d U^T."""
    w, U, order = _ordered_eigensystem(m)
    s13 = abs(U[0, 2]); c13 = np.sqrt(1 - s13 ** 2)
    s12 = abs(U[0, 1]) / c13; s23 = abs(U[1, 2]) / c13
    c12, c23 = np.sqrt(1 - s12 ** 2), np.sqrt(1 - s23 ** 2)
    J = np.imag(U[1, 2] * U[0, 1] * np.conj(U[1, 1]) * np.conj(U[0, 2]))
    sd = J / (c12 * s12 * c23 * s23 * c13 ** 2 * s13)
    cd = -(abs(U[2, 0]) ** 2 - (s12 * s23) ** 2 - (c12 * c23 * s13) ** 2) / (2 * s12 * s23 * c12 * c23 * s13)
    return s12 ** 2, s13 ** 2, s23 ** 2, np.degrees(np.arctan2(sd, cd)) % 360, w, order


def takagi(M):
    """Takagi factorisation of a complex symmetric matrix: M = W diag(d) W^T, W unitary, d >= 0 ascending.

    CONVENTIONS: with the paper's seesaw written m = v^2 Y M^-1 Y^T, the mass-basis Yukawa is Y W*.
    """
    M = np.asarray(M, complex)
    # SVD-based Autonne-Takagi: M = U S V^H with M symmetric gives Z = U^H V* unitary, symmetric and commuting with S,
    # so W = U Z^(1/2) satisfies M = W S W^T. Valid for degenerate masses too (fix of 2026-12-22, reported by G9-G11:
    # the earlier eigh-plus-phase version failed when masses were exactly degenerate).
    from scipy.linalg import sqrtm
    U, S, Vh = np.linalg.svd(M)
    Z = U.conj().T @ Vh.T
    W = U @ sqrtm(Z)
    order = np.argsort(S)
    W = W[:, order]; d = S[order]
    if not np.allclose(W @ np.diag(d) @ W.T, M, atol=1e-10 * max(np.abs(M).max(), 1e-300)):
        raise ValueError('Takagi factorisation failed')
    return W, d


def mass_basis_yukawa(Y, M):
    """Apply the CONVENTIONS Takagi rule; returns (Y_mass, masses) and checks the light mass matrix is rebuilt."""
    W, d = takagi(M)
    Ym = np.asarray(Y, complex) @ W.conj()
    lhs = Y @ np.linalg.inv(M) @ Y.T
    rhs = Ym @ np.diag(1 / d) @ Ym.T
    if not np.allclose(lhs, rhs, rtol=1e-9, atol=1e-12 * np.abs(lhs).max()):
        raise ValueError('Takagi check failed: light mass matrix not rebuilt')
    return Ym, d
