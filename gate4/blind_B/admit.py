"""Admission (PLAN Sec. 2 with A5-A7) for shard B. Writes results/<key>.json (admission part)."""
import numpy as np, json, os, itertools, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import CASES, OBSNAMES, perm, P132, Ul3, Ul3p, S3, T3, S3p, T3p
HERE = os.path.dirname(os.path.abspath(__file__))
PERMS = ["123","132","213","231","312","321"]

def mnu_paper(cs, ma, r, eta_pi):
    A, S = cs["A"].astype(complex), cs["S"].astype(complex)
    if cs["cg"]: A, S = P132@A, P132@S
    return ma*np.outer(A,A) + r*ma*np.exp(1j*np.pi*eta_pi)*np.outer(S,S)

def observables(m):
    w, V = np.linalg.eigh(m@m.conj().T)
    mk = np.sqrt(np.clip(w,0,None))
    U = V.copy()
    for k in range(3):
        if mk[k] > 1e-9*mk[2]:
            z = U[:,k].conj()@m@U[:,k].conj()
            U[:,k] *= np.exp(1j*np.angle(z)/2)
    s13sq = abs(U[0,2])**2
    s12sq = abs(U[0,1])**2/(1-s13sq); s23sq = abs(U[1,2])**2/(1-s13sq)
    s12,c12,s23,c23,s13,c13 = [np.sqrt(x) for x in (s12sq,1-s12sq,s23sq,1-s23sq,s13sq,1-s13sq)]
    J = np.imag(U[1,2]*U[0,1]*np.conj(U[1,1])*np.conj(U[0,2]))
    sd = J/(c12*s12*c23*s23*c13**2*s13)
    cd = (abs(U[1,0])**2 - s12sq*c23**2 - c12**2*s23sq*s13sq)/(2*s12*c12*s23*c23*s13)
    delta = np.angle(cd+1j*sd) % (2*np.pi)
    beta = (np.angle(U[0,1]**2*np.conj(U[0,2])**2) - 2*delta) % (2*np.pi)
    mbb = abs(np.sum(U[0,:]**2*mk))
    return np.array([s12sq,s13sq,s23sq,delta/np.pi,beta/np.pi,mk[1],mk[2],mbb]), mk[0]

def transform(cs, m, P, ulconj, conj):
    Ul = cs["Ul"].conj() if ulconj else cs["Ul"]
    B = perm(P) @ Ul.conj().T
    mp = B@m@B.T
    return (mp.conj() if conj else mp), B

TESTED = [0,1,2,3,5,6,7]   # s12, s13, s23, delta, m2, m3, mbb (beta not in the PLAN list; recorded only)
HALF = np.array([5e-4,5e-6,5e-4,5e-4,5e-4,5e-4,5e-4,5e-4])

def diff(x, y, k):
    dd = x-y
    if k in (3,4): dd = (dd+1) % 2 - 1
    return abs(dd)

def tolerance(cs, P, ulc, cj, base, obs_paper):
    ma, r, e = cs["fit"]
    devs = np.zeros(8)
    for sg in itertools.product([-1,1],repeat=3):
        o,_ = observables(transform(cs, mnu_paper(cs, ma+sg[0]*5e-4, r+sg[1]*5e-4, e+sg[2]*5e-4), P, ulc, cj)[0])
        devs = np.maximum(devs, [diff(o[k],base[k],k) for k in range(8)])
    b = np.zeros(8)
    for k,name in enumerate(OBSNAMES):
        if k in (0,1,2):
            th = np.arcsin(np.sqrt(obs_paper[k])); b[k] = np.sin(2*th)*np.radians(0.5)
        elif k in (3,4): b[k] = 0.5/180
        else: b[k] = 0.01*obs_paper[k]
    return np.maximum(devs+HALF, b), devs

def admit(key):
    cs = CASES[key]; ma, r, e = cs["fit"]; obs_p = np.array(cs["obs"])
    m = mnu_paper(cs, ma, r, e)
    ulcs = [False, True] if np.iscomplexobj(cs["Ul"]) and np.abs(cs["Ul"].imag).max() > 0 else [False]
    rows = []
    for P in PERMS:
        for ulc in ulcs:
            for cj in [False, True]:
                mp, B = transform(cs, m, P, ulc, cj)
                o, m1 = observables(mp)
                tol, devs = tolerance(cs, P, ulc, cj, o, obs_p)
                d = np.array([diff(o[k], obs_p[k], k) for k in range(8)])
                ok = all(d[k] <= tol[k] for k in TESTED)
                rows.append(dict(P=P, Ul_conj=ulc, conj=cj, obs=o.tolist(), dev=d.tolist(), tol=tol.tolist(),
                                 pass_=bool(ok), worst=float(max(d[k]/tol[k] for k in TESTED)), m1=float(m1),
                                 beta_match=bool(d[4] <= tol[4])))
    passing = [x for x in rows if x["pass_"]]
    return rows, passing

if __name__ == "__main__":
    # sanity: U_l diagonalises rho(ST)
    for nm,U,S,T in [("3",Ul3,S3,T3),("3'",Ul3p,S3p,T3p)]:
        D = U.conj().T@(S@T)@U
        print(nm, "unitary", np.abs(U.conj().T@U-np.eye(3)).max(), "offdiag", np.abs(D-np.diag(np.diag(D))).max())
    keys = sys.argv[1:] or list(CASES)
    for key in keys:
        rows, passing = admit(key)
        best = min(rows, key=lambda x: x["worst"])
        print(key, "passing:", [(x["P"],x["Ul_conj"],x["conj"],round(x["worst"],3)) for x in passing],
              "best:", best["P"], best["Ul_conj"], best["conj"], round(best["worst"],3))
        print("   paper:", np.round(CASES[key]["obs"],5)); print("   ours :", np.round(best["obs"],5))
