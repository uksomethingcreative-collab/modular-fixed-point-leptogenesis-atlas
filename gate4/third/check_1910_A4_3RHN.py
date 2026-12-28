"""Third agent: 1910.03460 A4 3RHN (Sec. 5, Eqs. 96, 102-105). Own transcription.
(1) Is rho(ST) diagonal in the paper's A4 basis (Eq. 96)? -> U_e for G_e = Z3^ST.
(2) Observables with U_e = 1 and with U_e = eigvecs(rho(ST)), all 6 permutations x conj; quoted Eq. (105).
(3) Tolerance per PLAN S2 + R1 (joint corners of the +-1/2-digit input box) + A6 (c)."""
import numpy as np, itertools, json
w = np.exp(2j*np.pi/3); s3 = np.sqrt(3)
S = np.array([[-1,2,2],[2,-1,2],[2,2,-1]])/3; T = np.diag([1, w**2, w])
ST = S@T
print('rho(ST) =\n', np.round(ST,3), '\n diagonal?', np.allclose(ST, np.diag(np.diag(ST))))
ev, Ue_ST = np.linalg.eig(ST); print('eigenvalues', np.round(ev,4)); print('|U_e(ST)|', np.round(np.abs(Ue_ST),4))
A = np.array([[1,-2+s3,1-s3],[-2+s3,7-4*s3,-5+3*s3],[1-s3,-5+3*s3,4-2*s3]])
B = np.ones((3,3)); C = np.array([[1,-.5,1],[-.5,.25,-.5],[1,-.5,1]])
def mnu(ma,r1,e1,r2,e2): return ma*(A + r1*np.exp(1j*np.pi*e1)*B + r2*np.exp(1j*np.pi*e2)*C)
def takagi(m):
    W, V = np.linalg.eigh(m.conj().T@m); V = V[:, np.argsort(W)]
    d = np.diag(V.T@m@V); V = V*np.exp(-0.5j*np.angle(d)); return V, np.abs(np.diag(V.T@m@V))
def obs(U, mm):
    s13 = abs(U[0,2])**2; s12 = abs(U[0,1])**2/(1-s13); s23 = abs(U[1,2])**2/(1-s13)
    t12,t13,t23 = (np.arcsin(np.sqrt(x)) for x in (s12,s13,s23))
    J = np.imag(U[0,1]*U[1,2]*np.conj(U[0,2])*np.conj(U[1,1]))
    sd = J/(np.cos(t12)*np.sin(t12)*np.cos(t23)*np.sin(t23)*np.cos(t13)**2*np.sin(t13))
    cd = (abs(U[1,0])**2-(np.sin(t12)*np.cos(t23))**2-(np.cos(t12)*np.sin(t23)*np.sin(t13))**2)/(2*np.sin(t12)*np.cos(t23)*np.cos(t12)*np.sin(t23)*np.sin(t13))
    d = np.degrees(np.arctan2(sd,cd))
    return dict(s12=s12,s13=s13,s23=s23,delta=d,m1=mm[0],m2=mm[1],m3=mm[2])
def build(p, Ue, perm, conj):
    m = mnu(*p); m = m.conj() if conj else m
    Un, mm = takagi(m); U = (Ue.conj().T@Un)[list(perm),:]
    return obs(U, mm)
p0 = (48.353,.705,.066,.859,1.037); dp = (.0005,.0005,.0005,.0005,.0005)
q = dict(s12=.310,s13=.0224,s23=.563,delta=-0.353*180,m1=72.207,m2=72.717,m3=87.988)
digit_out = dict(s12=.0005,s13=.00005,s23=.0005,delta=0.0005*180,m1=.0005,m2=.0005,m3=.0005)
def angdiff(a,b): return (a-b+180)%360-180
def test(Ue, perm, conj):
    o0 = build(p0,Ue,perm,conj); dev={}
    corners=[build(tuple(x+s*d for x,s,d in zip(p0,sg,dp)),Ue,perm,conj) for sg in itertools.product((-1,1),repeat=5)]
    res={}
    for k in q:
        if k=='delta':
            # convention: compare both delta and -delta (sign convention of our J); keep better
            dv=min(abs(angdiff(o0[k],q[k])),abs(angdiff(-o0[k],q[k])))
            a=max(abs(angdiff(c[k],o0[k])) for c in corners)
        else:
            dv=abs(o0[k]-q[k]); a=max(abs(c[k]-o0[k]) for c in corners)
        if k in('s12','s13','s23'):
            th=lambda x: np.degrees(np.arcsin(np.sqrt(x)))
            b_tol=abs(th(q[k]+1e-9)-th(q[k]))/1e-9*0+None if False else None
            # (b) 0.5 deg on the angle -> convert to sin^2 tolerance
            t=np.radians(th(q[k])); b=np.sin(2*t)*np.radians(0.5)
        elif k=='delta': b=0.5
        else: b=0.01*q[k]
        tol=max(a+digit_out[k], b)
        res[k]=dict(rebuilt=o0[k],quoted=q[k],dev=dv,tol=tol,tol_a=a,pass_=bool(dv<=tol))
    return res, all(r['pass_'] for r in res.values())
out={}
for lab,Ue in (('U_e=1',np.eye(3)),('U_e=eig rho(ST)',Ue_ST)):
    npass=0
    for perm in itertools.permutations(range(3)):
        for conj in (False,True):
            r,ok=test(Ue,perm,conj); npass+=ok
            out[f'{lab} perm={perm} conj={conj}']=dict(passed=ok,detail=r)
            if ok or (lab=='U_e=1' and perm==(0,1,2)):
                print(lab,perm,conj,'PASS' if ok else 'fail',{k:(round(v['rebuilt'],4),round(v['dev'],4),round(v['tol'],4)) for k,v in r.items()})
    best=min((sum(v['dev']/v['tol'] for v in d['detail'].values()),k) for k,d in out.items() if k.startswith(lab))
    print(lab,'passing elements:',npass,' best (sum dev/tol):',round(best[0],2),best[1])
json.dump(out,open('check_1910_A4_3RHN.json','w'),indent=1,default=float)
