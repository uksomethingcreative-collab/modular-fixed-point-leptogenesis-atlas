# Vendored from a5-modular-leptogenesis commit 1221b18, file susy_dme/mssm_dme.py (sha256 ac52ed5494bb6f6b...).
# Atlas changes (gate 2, 22 December 2026; see gate2/REPORT.md), all marked "ATLAS":
#  1. import path, to load sibling modules from this package;
#  2. K1, K2 computed as kve(n,x) e^-x (smooth, underflow to exactly 0) instead of mydme's hard cut at x = 600;
#  3. a heavy species i is switched off once r_i z > RZ_CUT (= 50), where its equilibrium abundance and all its
#     source and washout terms are below e^-50 relative to their size at decay; without this, the numerical
#     Jacobian of the stiff N_i equation breaks the Radau solver for M2/M1 >~ 300. Kept as an option, OFF by
#     default (RZ_CUT = inf), because change 4 removes the cause;
#  4. the exact Jacobian is passed to the Radau solver (the equations are linear in the abundances), replacing
#     scipy's finite-difference Jacobian, whose adaptive step overflowed for large mass ratios;
#  5. m*_MSSM = 1.0e-3 eV * sqrt(228.75/106.75) * sin^2(beta): the sin^2(beta) (from m* = 8 pi v_u^2 H / M^2) was
#     missing in A5, so K_MSSM was too small by sin^2(beta) (about 4% at tan b = 5, 1% at 10, 20% at 2).
#     Found by the gate-2 audit (referee/gate2_B2_audit.md). This one changes the physics, not just the numerics.
# Changes 2 and 4 alter only the numerics; change 5 corrects a physics error. Gate 1 is re-run after each.
"""MSSM version of the independent density-matrix solver (check/dme_check/mydme.py), two heavy neutrinos N_i and
their sneutrinos, Maxwell-Boltzmann statistics, T = 0 CP asymmetries (Covi-Roulet-Vissani MSSM form).
With susy=False it is mydme.solve exactly (validated against ULYSSES 2DME to <=0.1%, note Section 9.7).

MSSM changes, each switchable for the systematics study:
 * CP asymmetry: vertex+LNV self-energy loop function f_MSSM(x)=sqrt(x)[2/(1-x)-ln((1+x)/x)] replaces f_SM; the
   lepton-number-conserving self-energy term doubles (2/3 -> 4/3). Yukawas h = m_D/v_u (v_u = 174 sin b), so
   eps grows by 1/sin^2 b at fixed light masses.  Hierarchical limit: eps_MSSM = 2 eps_SM.
 * Heavy states: N and N~ (2 dof each), same T=0 eps. Each decays to two channels (l H_u, l~ H~_u), so
   Gamma_N = 2 Gamma_SM(v_u); D is computed with K_dec = 2 m~/m*.  Washout: lepton+slepton asymmetry with
   mu_l = mu_l~ (superequilibrium) and equal MB dof, so per species the doubled rate meets a halved chemical
   potential; each of N, N~ washes out with W(K), m~/m*, total 2 W(K). Source: two species x eps x D (N-Neq).
 * m* uses H with g* = 228.75: m*_MSSM = 1.08e-3 eV * sqrt(228.75/106.75) = 1.58e-3 eV (in m~ with v_u).
 * Decoherence: Gamma_tau,mu proportional to y^2 T with y_l = m_l/(v cos b): x (1+tan^2 b); H with g* = 228.75.
 * eta_B = n_species * 0.013 * ((8/23)/(28/79)) * (106.75/228.75) * Tr n   (a_sph and photon dilution, MSSM).
 Not included (as in the SM 2DME runs): scatterings, spectator/A-matrix effects, thermal masses, superequilibrium
 breaking. wfac rescales the total sneutrino-era washout for the systematic study (1 = standard)."""
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mydme import xi, MPL, MTAU, MMU
from scipy.special import kve as _kve
def K1(x): return float(_kve(1, x) * np.exp(-x))   # ATLAS change 2
def K2(x): return float(_kve(2, x) * np.exp(-x))   # ATLAS change 2
RZ_CUT = np.inf   # ATLAS change 3 (switched off: not needed once change 4 is in)
from scipy.integrate import solve_ivp
from scipy.special import kve
V=174.0
def fC(y):
    # loop function; series in u=1/y for large y (direct form loses all precision once y>~1e6)
    if y>1e4:
        u=1/y; return np.sqrt(y)*(-1.5*u-5/6*u**2-13/12*u**3)
    return np.sqrt(y)*(1+1/(1-y)-(1+y)*np.log1p(1/y))
def fS(y):
    if y>1e4:
        u=1/y; return np.sqrt(y)*(-3*u-1.5*u**2-7/3*u**3)
    return np.sqrt(y)*(2/(1-y)-np.log1p(1/y))
def eps_matrix(h,M,i,susy):
    hh=h.conj().T@h; E=np.zeros((3,3),complex)
    for j in range(len(M)):
        if j==i: continue
        x=(M[j]/M[i])**2
        a=np.outer(h[:,i],h[:,j].conj())*hh[j,i]; b=np.outer(h[:,i],h[:,j].conj())*hh[i,j]
        t1=xi(x)/np.sqrt(x)*(fS(x)/fC(x) if susy else 1.0)          # = -(2/3) f(x)
        t2=(4/3 if susy else 2/3)/(x-1)
        E+=1j*(a-a.conj().T)*t1 + 1j*t2*(b-b.conj().T)
    return 3/(32*np.pi*hh[i,i].real)*E
def solve(h_sm,M,init=0,susy=False,tanb=10.0,wfac=1.0,gfac=8e-3,zmin=1e-3,zmax=1e3,rtol=1e-9,atol=1e-14,flav=True,N0=None,decouple2=False):
    """h_sm: 3x2 Yukawa in the SM normalisation (m_D/174 GeV), from a5_lepto.h_matrix; M: (M1,M2), M1 lighter."""
    h_sm=np.asarray(h_sm,complex)[:,:2]; M=np.asarray(M,float)[:2]
    if susy:
        sb=np.sin(np.arctan(tanb)); h=h_sm/sb; gstar=228.75; ns=2
        mstar=1.0e-12*np.sqrt(gstar/106.75)*sb**2   # GeV; ATLAS change 5: m* = 8 pi v_u^2 H/M^2 carries sin^2 b (gate-2 audit)
        conv=0.013*((8/23)/(28/79))*(106.75/228.75); yfac=1+tanb**2
    else:
        h=h_sm; gstar=106.75; ns=1; mstar=1.0e-12; conv=0.013; yfac=1.0
    hhs=h_sm.conj().T@h_sm
    mt=[hhs[i,i].real*V**2/M[i] for i in range(2)]                 # m~_i, invariant
    Kw=[mt[i]/mstar for i in range(2)]                              # washout K per species
    Kd=[(2 if susy else 1)*Kw[i] for i in range(2)]                 # relaxation of N (and N~)
    r=[M[i]/M[0] for i in range(2)]
    eps=[eps_matrix(h,M,i,susy) for i in range(2)]
    hh=h.conj().T@h; P=[np.outer(h[:,i],h[:,i].conj())/hh[i,i].real for i in range(2)]
    H1=1.66*np.sqrt(gstar)*M[0]**2/MPL
    gt=gfac*(MTAU/V)**2*yfac*M[0]/H1 if flav else 0.0
    gm=gfac*(MMU/V)**2*yfac*M[0]/H1 if flav else 0.0
    It=np.diag([0,0,1.]).astype(complex); Im_=np.diag([0,1.,0]).astype(complex)
    Neq=lambda i,z: 3/8*(r[i]*z)**2*K2(r[i]*z)
    D=lambda K,i,z: K*r[i]**2*z*kve(1,r[i]*z)/kve(2,r[i]*z)     # scaled Bessel ratio: exact for all z (mydme cuts K1, K2 at z=600)
    W=lambda K,i,z: K*r[i]/4*(r[i]*z)**3*K1(r[i]*z)
    cm=lambda A,B: A@B-B@A
    def rhs(z,y):
        N=y[:2]; n=(y[2:11]+1j*y[11:20]).reshape(3,3); dN=np.zeros(2); dn=np.zeros((3,3),complex)
        for i in range(1 if decouple2 else 2):
            if r[i]*z > RZ_CUT: continue   # ATLAS change 3
            dN[i]=-D(Kd[i],i,z)*(N[i]-Neq(i,z))
            dn+=ns*eps[i]*D(Kd[i],i,z)*(N[i]-Neq(i,z)) - wfac*ns*0.5*W(Kw[i],i,z)*(P[i]@n+n@P[i])
        dn-=gt*cm(It,cm(It,n))+gm*cm(Im_,cm(Im_,n))
        return np.concatenate([dN,dn.real.ravel(),dn.imag.ravel()])
    y0=np.zeros(20)
    if init==1: y0[0]=Neq(0,zmin); y0[1]=Neq(1,zmin)
    if N0 is not None: y0[0]=N0[0]; y0[1]=N0[1]     # per species, in units where relativistic equilibrium = 3/4
    def jac(z,y):   # ATLAS change 4: the system is linear in y, so its exact Jacobian is A(z) = rhs(z, e_k) - rhs(z, 0)
        f0=rhs(z,np.zeros(20)); J=np.empty((20,20))
        for k in range(20):
            e=np.zeros(20); e[k]=1.0; J[:,k]=rhs(z,e)-f0
        return J
    s=solve_ivp(rhs,(zmin,zmax),y0,method='Radau',rtol=rtol,atol=atol,jac=jac)
    return conv*np.trace((s.y[2:11,-1]+1j*s.y[11:20,-1]).reshape(3,3)).real
