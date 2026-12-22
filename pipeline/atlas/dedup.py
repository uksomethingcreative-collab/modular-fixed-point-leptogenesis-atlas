"""De-duplication by basis-invariant, scale-normalised quantities (docs/PLAN.md Section 4).

Yhat = v Y diag(M)^(-1/2) in the heavy-mass basis; two fits of one structure are merged only if these invariants
agree to 1% relative or 1e-3 of the largest, whichever is larger: the moduli |Yhat_{alpha i}|, |(Yhat^dag Yhat)_ij|
and the flavoured CP invariants. Rows are the charged-lepton mass states (e, mu, tau), so they are never permuted;
heavy states may be permuted and re-signed but not freely rephased. Every listed quantity is unchanged by
rephasing a lepton row or re-signing a heavy column, so the comparison is basis independent.
"""
import itertools
import numpy as np


def yhat(Y, M, v=174.0):
    return v * np.asarray(Y, complex) @ np.diag(1 / np.sqrt(np.asarray(M, float)))


def _features(Yh):
    """Invariants of Yhat under lepton rephasing and heavy-state re-signing, for one ordering of the heavy states.
    Returns three families (moduli, |Yhat^dag Yhat|, CP invariants), which carry different powers of Yhat."""
    hh = Yh.conj().T @ Yh; n = Yh.shape[1]
    mod = list(np.abs(Yh).ravel()); hhm = [abs(hh[i, j]) for i in range(n) for j in range(n)]
    f = []
    for a in range(3):
        for i in range(n):
            for j in range(n):
                if i != j:
                    f.append(np.imag(np.conj(Yh[a, i]) * Yh[a, j] * hh[i, j]))
                    f.append(np.imag(np.conj(Yh[a, i]) * Yh[a, j] * hh[j, i]))
    return [np.array(mod), np.array(hhm), np.array(f)]


def same_fit(Y1, M1, Y2, M2, rtol=0.01, atol_frac=1e-3):
    """True if two cases have the same Yhat up to rephasing and heavy-state permutation (PLAN Section 4)."""
    A = yhat(Y1, M1); B = yhat(Y2, M2)
    A = A[:, ~np.all(np.isclose(A, 0), axis=0)]; B = B[:, ~np.all(np.isclose(B, 0), axis=0)]
    if A.shape != B.shape:
        return False
    fa = _features(A)
    # The absolute floor is 1e-3 of the largest member of each family: the families scale as Yhat, Yhat^2 and Yhat^4,
    # so one floor across families would never compare the CP invariants (fix of 2026-12-22, reported by G5/G6).
    for perm in itertools.permutations(range(B.shape[1])):
        fb = _features(B[:, list(perm)])
        if all(np.all(np.abs(x - y) <= np.maximum(rtol * np.abs(x), atol_frac * max(np.abs(x).max(), 1e-300)))
               for x, y in zip(fa, fb)):
            return True
    return False
