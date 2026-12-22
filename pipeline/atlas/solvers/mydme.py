# Vendored unchanged from a5-modular-leptogenesis commit 1221b18, file check/dme_check/mydme.py (sha256 7286900238e419d5...).
# Only the import line below the header may differ, to load sibling modules from this package.
"""Independent flavour-covariant density-matrix solver for two decaying heavy Majorana neutrinos.
Equations (Blanchet, Di Bari, Jones, Marzola 1112.4528; Moffat, Pascoli, Turner 1804.05066), z = M1/T:
  dN_i/dz = -D_i (N_i - N_i^eq)
  dn/dz   = sum_i [ eps^(i) D_i (N_i - N_i^eq) - 1/2 W_i {P^(i), n} ]
            - (Gamma_tau/(H z)) [I_tau,[I_tau,n]] - (Gamma_mu/(H z)) [I_mu,[I_mu,n]]
 n = N^{B-L}_{alpha beta} per photon-normalised comoving volume, N^eq(z->0)=3/4, eta_B = 0.013 Tr n.
 Yukawa convention: lbar h Phi~ N, m_nu = -v^2 h M^-1 h^T (v=174 GeV).
 eps convention: diagonal = Di Bari form = -(Covi-Roulet-Vissani with h)."""
import numpy as np
from scipy.special import kn
from scipy.integrate import solve_ivp

V=174.0; MSTAR=1.0e-12; GSTAR=106.75; MPL=1.22e19
MTAU=1.77686; MMU=0.1056584

def K1(x): return kn(1,x) if x<600 else 0.0
def K2(x): return kn(2,x) if x<600 else 1e-300

def xi(x):
    # series in u=1/x for large x: the direct form cancels catastrophically once x>~1e6
    if x>1e4:
        u=1/x; return 1+5/9*u+13/18*u**2
    return 2/3*x*((1+x)*np.log1p(1/x)-(2-x)/(1-x))

def eps_matrix(h,M,i):
    hh=h.conj().T@h; E=np.zeros((3,3),complex)
    for j in range(len(M)):
        if j==i or np.allclose(h[:,j],0): continue
        x=(M[j]/M[i])**2
        a=np.outer(h[:,i],h[:,j].conj())*hh[j,i]       # h_ai h*_bj (h^dag h)_ji
        b=np.outer(h[:,i],h[:,j].conj())*hh[i,j]       # h_ai h*_bj (h^dag h)_ij
        E+= 1j*(a-a.conj().T)*xi(x)/np.sqrt(x) + (2j/3)/(x-1)*(b-b.conj().T)
    return 3/(32*np.pi*hh[i,i].real)*E

def eps_diag_check(h,M,i):
    """Di Bari scalar form for the diagonal, for a consistency test."""
    hh=h.conj().T@h; out=np.zeros(3)
    for j in range(len(M)):
        if j==i or np.allclose(h[:,j],0): continue
        x=(M[j]/M[i])**2
        for a in range(3):
            out[a]+=3/(16*np.pi*hh[i,i].real)*(np.imag(h[a,i].conj()*h[a,j]*hh[i,j])*xi(x)/np.sqrt(x)
                     +2/3*np.imag(h[a,i].conj()*h[a,j]*hh[j,i])/(x-1))
    return out

def solve(h,M,init=0,gfac_tau=8e-3,gfac_mu=8e-3,zmin=1e-3,zmax=1e3,flav=True,rtol=1e-9,atol=1e-14,ret_sol=False):
    """h: 3x2 (or 3xn) Yukawa, M: masses with M[0] the lightest; only first two used."""
    h=np.asarray(h,complex)[:,:2]; M=np.asarray(M,float)[:2]
    hh=h.conj().T@h
    Kp=[(hh[i,i].real*V**2/M[i])/MSTAR for i in range(2)]
    r=[M[i]/M[0] for i in range(2)]
    eps=[eps_matrix(h,M,i) for i in range(2)]
    P=[np.outer(h[:,i],h[:,i].conj())/hh[i,i].real for i in range(2)]
    H1=1.66*np.sqrt(GSTAR)*M[0]**2/MPL
    yt=MTAU/V; ym=MMU/V
    gt=gfac_tau*yt**2*M[0]/H1 if flav else 0.0
    gm=gfac_mu*ym**2*M[0]/H1 if flav else 0.0
    It=np.diag([0,0,1.]).astype(complex); Im_=np.diag([0,1.,0]).astype(complex)
    def Neq(i,z): zz=r[i]*z; return 3/8*zz**2*K2(zz)
    def D(i,z): zz=r[i]*z; return Kp[i]*r[i]**2*z*K1(zz)/K2(zz)
    def W(i,z): zz=r[i]*z; return Kp[i]*r[i]/4*zz**3*K1(zz)
    def comm(A,B): return A@B-B@A
    def unpack(y): return y[0:2], (y[2:11]+1j*y[11:20]).reshape(3,3)
    def rhs(z,y):
        N,n=unpack(y); dN=np.zeros(2); dn=np.zeros((3,3),complex)
        for i in range(2):
            dN[i]=-D(i,z)*(N[i]-Neq(i,z))
            dn+=eps[i]*D(i,z)*(N[i]-Neq(i,z)) - 0.5*W(i,z)*(P[i]@n+n@P[i])
        dn-= gt*comm(It,comm(It,n)) + gm*comm(Im_,comm(Im_,n))
        return np.concatenate([dN,dn.real.ravel(),dn.imag.ravel()])
    y0=np.zeros(20)
    if init==1: y0[0]=Neq(0,zmin); y0[1]=Neq(1,zmin)
    sol=solve_ivp(rhs,(zmin,zmax),y0,method='Radau',rtol=rtol,atol=atol,dense_output=ret_sol)
    N,n=unpack(sol.y[:,-1])
    eta=0.013*np.trace(n).real
    return (eta,sol) if ret_sol else eta

def solve_1f(h,M,init=0):
    """Unflavoured sanity limit (no decoherence, trace equation equivalent)."""
    return solve(h,M,init,flav=False)
