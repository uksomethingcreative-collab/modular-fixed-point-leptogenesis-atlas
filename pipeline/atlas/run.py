"""Leptogenesis runners: ULYSSES (SM) and the A5 MSSM density-matrix solver.

ULYSSES must be importable (3.0.2, or the upstream fixed release); importing this module applies the A5 fix for
the 2BE2F solver. Two heavy states: third column zero and M3 = 10^18.5 GeV, as in A5.
"""
import numpy as np
import ulysses
from .solvers import uls_fix  # noqa: F401  (applies the 2BE2F fix on import)
from .solvers import mssm_dme

M3_DECOUPLED = 18.5


def ulysses_params(h, M):
    p = {'m': -30, 'M1': np.log10(M[0]), 'M2': np.log10(M[1]),
         'M3': np.log10(M[2]) if len(M) > 2 else M3_DECOUPLED}
    for i in range(3):
        for j in range(3):
            p['Y%d%d_mag' % (i + 1, j + 1)] = abs(h[i, j])
            p['Y%d%d_phs' % (i + 1, j + 1)] = np.angle(h[i, j])
    return p


def eta_sm(h, M, model='2DME', init=None):
    """eta_B from ULYSSES. init=None leaves ULYSSES's default (vanishing abundance), as A5's main scan did."""
    kw = dict(which_param='manual')
    if init is not None:
        kw['initial_abundance'] = init
    u = ulysses.selectModel(model, **kw)
    u.setParams(ulysses_params(h, M))
    return float(np.real(u.EtaB))


def eta_mssm(h, M, init=0, tanb=10.0, **kw):
    """eta_B from the A5 MSSM density-matrix solver (two heavy states; h in the SM normalisation m_D/174 GeV).

    The solver takes the A5 h_matrix (with its factor i); this is the same matrix passed to ULYSSES.
    """
    return float(mssm_dme.solve(h, list(M[:2]), init, susy=True, tanb=tanb, **kw))
