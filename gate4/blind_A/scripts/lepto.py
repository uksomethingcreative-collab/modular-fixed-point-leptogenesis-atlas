import numpy as np, sys, os, time
sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../pipeline/atlas/solvers')))
import mssm_dme
from admit import *
V=174.0; TANB=10.0; SB=np.sin(np.arctan(TANB))
def yukawa_paper(n,Ma,Ms,eta=None,ma=None,r=None):
    t=T7[n]; eta=t['eta'] if eta is None else eta; ma=(t['ma'] if ma is None else ma)*1e-12  # GeV
    r=t['r'] if r is None else r
    d=C[n]; va=vec(d['L'],d['atm']); vs=vec(d['L'],d['sol'])
    return np.column_stack([np.sqrt(ma*Ma)*va, np.sqrt(ma*r*Ms)*np.exp(0.5j*np.pi*eta)*vs])/V
def eta_B(Y,Ma,Ms):
    """Y columns (atm, sol) in SM normalisation; returns eta_B and max|Y/sinb|"""
    if Ma<=Ms: h=Y; M=(Ma,Ms)
    else: h=Y[:,::-1]; M=(Ms,Ma)
    return mssm_dme.solve(h,M,susy=True,tanb=TANB), np.abs(Y).max()/SB
