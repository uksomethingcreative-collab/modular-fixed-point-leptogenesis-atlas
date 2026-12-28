"""Third agent: can U_l of 2103.16311's local minima be rebuilt from printed numbers? Own transcription of
Table 4 / Eqs. (B.7)-(B.8), Eq. (35)-(36) with phi~ = 0.1 (Sec. 5, stated for the numerical analysis as a whole).
Checks: |U_l| vs Eq. (51) at the global fit; m_e/m_mu, m_mu/m_tau vs Table 5/6 for each point."""
import numpy as np, json
c = lambda m, ph: m*np.exp(1j*np.pi*ph)
P = {
 'global': [c(54.7737,.05954),c(61.1089,1.01548),c(2.2516,.004161),c(2.1808,.9956),c(54.4400,1.05652),c(55.7477,.02208),
            c(2.2924,1.01751),c(2.1003,1.9799),c(.5470,1.05092),c(.1625,1.9962),.3494],
 'localmin1': [c(54.6783,.04920),c(56.3682,1.005474),c(2.3851,.003877),c(1.9880,.9795),c(57.8501,1.02773),c(58.1969,.01443),
            c(2.2578,1.00004372),c(2.0927,1.9788),c(.5067,1.08775),c(.1507,.2359),.3441],
 'localmin2': [c(54.8850,.05932),c(60.1485,1.0321),c(2.1891,.004274),c(2.1371,.9949),c(55.9912,1.03818),c(56.1061,.02192),
            c(2.2935,1.01113),c(2.04182,1.9794),c(.5201,1.01137),c(.1631,.04043),.3510]}
f = 0.1
def Ys(a1,a2,b1,b2,e,g):
    return np.array([[0,(a1+a2)*f**3,0],[(a1-a2)*f**3,(b1+b2)*f,e*f**2],[(b1-b2)*f,0,g]],complex)
quoted = {'global': (None, None), 'localmin1': (4.73926e-3, 5.84221e-2), 'localmin2': (4.73272e-3, 5.87193e-2)}
eq51 = np.abs(np.array([[-0.2763+0.9247j,-0.0750+0.2510j,0.000063-0.00021j],[0.2520-0.0308j,-0.9284+0.1135j,0.2446-0.0299j],[-0.0643,0.2379,0.9692]]))
out = {}
for k,p in P.items():
    Ye = Ys(*p[0:4],p[8],1.0) - 3*Ys(*p[4:8],p[9],p[10])
    for lab, M in (('Ye Ye^dag', Ye@Ye.conj().T), ('Ye^dag Ye', Ye.conj().T@Ye)):
        w,U = np.linalg.eigh(M); m = np.sqrt(w)
        r = dict(me_mmu=m[0]/m[1], mmu_mtau=m[1]/m[2], absU=np.round(np.abs(U),4).tolist())
        if k=='global': r['max_dev_vs_eq51'] = float(np.max(np.abs(np.abs(U)-eq51)))
        out[f'{k} {lab}'] = r
        print(k, lab, '%.5e %.5e'%(r['me_mmu'],r['mmu_mtau']), 'quoted', quoted[k], r.get('max_dev_vs_eq51',''))
json.dump(out, open('check_2103.json','w'), indent=1)

# --- neutrino observables (own extraction): m_nu = m_a v_a v_a^T + m_a r e^{i pi eta} v_s v_s^T (Eq. 41 form) ---
s6 = np.sqrt(6)
nu = {'global': (.1374, 1.3330), 'localmin1': (.1357, 1.3321), 'localmin2': (.1405, 1.3325)}
tab = {'global': (0.30402, 0.02219, 0.57302, 197.013), 'localmin1': (0.30721, 0.02231, 0.58286, 158.22542),
       'localmin2': (0.31340, 0.02242, 0.57132, 154.42225)}
def takagi(m):
    w, V = np.linalg.eigh(m.conj().T @ m); V = V[:, np.argsort(w)]
    d = np.diag(V.T @ m @ V); V = V * np.exp(-0.5j*np.angle(d)); return V, np.abs(np.diag(V.T @ m @ V))
def obs(U):
    s13 = abs(U[0,2])**2; s12 = abs(U[0,1])**2/(1-s13); s23 = abs(U[1,2])**2/(1-s13)
    J = np.imag(U[0,1]*U[1,2]*np.conj(U[0,2])*np.conj(U[1,1]))
    t12, t13, t23 = (np.arcsin(np.sqrt(x)) for x in (s12, s13, s23))
    sd = J/(np.cos(t12)*np.sin(t12)*np.cos(t23)*np.sin(t23)*np.cos(t13)**2*np.sin(t13))
    # cos delta from |U_mu1|
    cd = (abs(U[1,0])**2 - (np.sin(t12)*np.cos(t23))**2 - (np.cos(t12)*np.sin(t23)*np.sin(t13))**2) / (2*np.sin(t12)*np.cos(t23)*np.cos(t12)*np.sin(t23)*np.sin(t13))
    return s12, s13, s23, np.degrees(np.arctan2(sd, cd)) % 360
va = np.array([0,1,-1]); vs = np.array([1,1-s6,1+s6])
res = {}
for k, p in P.items():
    Ye = Ys(*p[0:4],p[8],1.0) - 3*Ys(*p[4:8],p[9],p[10])
    w, Ul = np.linalg.eigh(Ye@Ye.conj().T); Ul = Ul[:, np.argsort(w)]
    r, eta = nu[k]; m = np.outer(va,va) + r*np.exp(1j*np.pi*eta)*np.outer(vs,vs)
    for conj in (False, True):
        for ulc in (False, True):
            U_l = Ul.conj() if ulc else Ul
            Un, mm = takagi(m.conj() if conj else m)
            o = obs(U_l.conj().T @ Un)
            res[f'{k} conj={conj} Ul*={ulc}'] = dict(obs=o, quoted=tab[k], m2_over_m3=mm[1]/mm[2])
            print(k, 'conj', conj, 'Ul*', ulc, np.round(o, 5), 'quoted', tab[k], 'm2/m3 %.5f' % (mm[1]/mm[2]))
json.dump(res, open('check_2103_nu.json','w'), indent=1, default=float)
