# Vendored unchanged from a5-modular-leptogenesis commit 1221b18, file code/uls_fix.py (sha256 c9031cb8f7a3f2e0...).
# Only the import line below the header may differ, to load sibling modules from this package.
"""Fix for a bug in ULYSSES 3.0.2 etab2BE2F.fast_RHS: the tau-perp (e+mu) equation uses only eps_mumu
in the source while its washout uses P_e+P_mu. The correct source is eps_mumu+eps_ee (as ULYSSES's own
etab1BE2F does: epsbb = epsee+epsmm). Import this module (or call apply()) before running 2BE2F.
Found by the independent referee check for v1.1 (docs/independent_check_susy.md)."""
import numpy as np
import ulysses.etab2BE2F as _m
from numba import jit
_orig=_m.fast_RHS
@jit
def fixed_RHS(y0,eps1tt,eps1mm,eps1ee,eps1tm,eps1te,eps1me,eps2tt,eps2mm,eps2ee,eps2tm,eps2te,eps2me,d1,d2,w1,w2,n1eq,n2eq,C):
    N1, N2, Ntt, Nbb = y0
    c1t,c1m,c1e,c2t,c2m,c2e = C
    rhs1=-d1*(N1-n1eq); rhs2=-d2*(N2-n2eq)
    rhs3=eps1tt*d1*(N1-n1eq)+eps2tt*d2*(N2-n2eq)-w1*(c1t*np.conjugate(c1t))*Ntt-w2*(c2t*np.conjugate(c2t))*Ntt
    rhs4=(eps1mm+eps1ee)*d1*(N1-n1eq)+(eps2mm+eps2ee)*d2*(N2-n2eq)-w1*(c1m*np.conjugate(c1m)+c1e*np.conjugate(c1e))*Nbb-w2*(c2m*np.conjugate(c2m)+c2e*np.conjugate(c2e))*Nbb
    return [rhs1,rhs2,rhs3,rhs4]
def apply(): _m.fast_RHS=fixed_RHS
def revert(): _m.fast_RHS=_orig
apply()
