"""Model rebuilds from the papers (shard C). Each builder returns (Yhat, M) in the paper's symmetry basis,
with m_nu = Yhat diag(1/M) Yhat^T in eV (Yhat columns = sqrt(coefficient) * alignment, M = 1),
plus the names of the heavy states (columns)."""
import numpy as np
s6 = np.sqrt(6.0)
w = np.exp(2j * np.pi / 3)

def csd(ma, mb, phase_rad, n):
    """m = ma (0,1,-1)(0,1,-1)^T + mb e^{i phase} (1,n,2-n)(1,n,2-n)^T  [2211.00654 Eq.15, 2304.05958 Eq.39]."""
    va = np.array([0, 1, -1], complex); vs = np.array([1, n, 2 - n], complex)
    Y = np.column_stack([np.sqrt(ma) * va, np.sqrt(mb * np.exp(1j * phase_rad)) * vs])
    return Y, np.ones(2)

def csd_flipped(ma, mb, phase_rad, n):
    """2312.09010 Eq.31: second term (1, 2-n, n) with n = 1+sqrt6 (flipped CSD)."""
    va = np.array([0, 1, -1], complex); vs = np.array([1, 2 - n, n], complex)
    Y = np.column_stack([np.sqrt(ma) * va, np.sqrt(complex(mb) * np.exp(1j * phase_rad)) * vs])
    return Y, np.ones(2)
