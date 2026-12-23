import numpy as np, itertools
from encoder import *
def Ul(n): d=C[n]; return UL[d['L']] if d['G']=='ST' else np.eye(3,dtype=complex)
def takagi_U(m):
    """U with m = U diag(mi) U^T, columns ordered by PDG labels; returns U, masses (eV units of input), ordering."""
    H=m@m.conj().T; w,V=np.linalg.eigh(H); w=np.clip(w,0,None)
    d=np.diag(V.conj().T@m@V.conj())
    ph=np.where(np.abs(d)>1e-12*np.abs(d).max(),np.sqrt(d/np.abs(np.where(d==0,1,d))),1)
    V=V*ph; mi=np.sqrt(w)
    # ascending mi; decide NO/IO
    if mi[2]**2-mi[1]**2 > mi[1]**2-mi[0]**2: order='NO'; idx=[0,1,2]
    else: order='IO'; idx=[1,2,0]   # ascending m3,m1,m2 -> labels 1,2,3 = asc[1],asc[2],asc[0]
    return V[:,idx],mi[idx],order
def obs(m):
    U,mi,order=takagi_U(m)
    s13=abs(U[0,2])**2; c13=1-s13
    s12=abs(U[0,1])**2/c13; s23=abs(U[1,2])**2/c13
    J=np.imag(U[1,2]*U[0,1]*np.conj(U[1,1])*np.conj(U[0,2]))
    t12,t13,t23=[np.arcsin(np.sqrt(x)) for x in (s12,s13,s23)]
    Jmax=np.sin(t12)*np.cos(t12)*np.sin(t23)*np.cos(t23)*np.sin(t13)*np.cos(t13)**2
    # cos delta from |U_mu1|^2
    cd=(abs(U[1,0])**2-np.sin(t12)**2*np.cos(t23)**2-np.cos(t12)**2*np.sin(t23)**2*np.sin(t13)**2)/(2*np.sin(t12)*np.cos(t12)*np.sin(t23)*np.cos(t23)*np.sin(t13))
    d=np.arctan2(J/Jmax,cd)%(2*np.pi)
    if order=='NO': b=(np.angle(U[0,1]**2*np.conj(U[0,2])**2)-2*d)%(2*np.pi)
    else: b=np.angle(U[0,1]**2*np.conj(U[0,0])**2)%(2*np.pi)
    mee=abs(np.sum(U[0,:]**2*mi))
    mA,mB=(mi[1],mi[2]) if order=='NO' else (mi[0],mi[1])
    return dict(order=order,s13=s13,s12=s12,s23=s23,d=d/np.pi,b=b/np.pi,mA=mA,mB=mB,mee=mee,t12=np.degrees(t12),t13=np.degrees(t13),t23=np.degrees(t23))
def elements(n):
    """Pre-listed convention set: 6 P x {U_l, U_l*} x {no conj, overall conj}. (Y vs Y^T: n/a for 3x2 Y; no stated rephasing.)"""
    out=[]
    for P in PERM:
        for uc in (0,1):
            U=Ul(n).conj() if uc else Ul(n)
            B=PERM[P]@U.conj().T
            for cj in (0,1): out.append((P,uc,cj,B))
    return out
def apply(B,cj,X,sym=True):
    Y=B@X@B.T if sym else B@X
    return Y.conj() if cj else Y
