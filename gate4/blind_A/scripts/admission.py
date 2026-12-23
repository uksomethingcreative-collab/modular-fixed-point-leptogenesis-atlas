import numpy as np, itertools, json
from admit import *
ANG=['s13','s12','s23']; PH=['d','b']; MS=['mA','mB','mee']
CHECK=ANG+['d']+MS          # PLAN Section 2 list; beta reported but not gated
def halfunit(sv):
    if '.' in sv: return 0.5*10**(-len(sv.split('.')[1]))
    return 0.5
def deg_of(k,x): return np.degrees(np.arcsin(np.sqrt(x)))
def diffs(o,ref):
    """o: model obs dict, ref: values; returns dict of differences in comparison units (deg or relative)"""
    D={}
    for k in ANG: D[k]=abs(deg_of(k,o[k])-deg_of(k,ref[k]))
    for k in PH: D[k]=abs(((o[k]-ref[k]+1)%2)-1)*180
    for k in MS: D[k]=abs(o[k]/ref[k]-1)
    return D
def _mee(n,s12,s13,d,b,mA,mB):
    c12,c13=1-s12,1-s13; d,b=d*np.pi,b*np.pi
    if n.startswith('N'): return abs(s12*c13*mA*np.exp(1j*b)+s13*mB*np.exp(-2j*d))
    return abs(c12*c13*mA+s12*c13*mB*np.exp(1j*b))
def paper_inconsistency(n):
    """A7: m_bb from the paper's own angles, phases and masses; returns central value and its spread (a) when
    those printed numbers vary within half a unit of their last digit."""
    t=T7[n]; raw=dict(zip(['eta','ma','r','s13','s12','s23','d','b','mA','mB','mee'],t['raw']))
    ks=['s12','s13','d','b','mA','mB']; c0=_mee(n,*[t[k] for k in ks]); spread=0
    for sg in itertools.product((-1,1),repeat=6):
        v=[t[k]+sg[i]*halfunit(raw[k]) for i,k in enumerate(ks)]
        spread=max(spread,abs(_mee(n,*v)-c0))
    return c0,spread
def admission(n):
    t=T7[n]; raw=dict(zip(['eta','ma','r','s13','s12','s23','d','b','mA','mB','mee'],t['raw']))
    ref={k:t[k] for k in ANG+PH}; ref.update(mA=t['mA']*1e-3,mB=t['mB']*1e-3,mee=t['mee']*1e-3)
    he,hm,hr=halfunit(raw['eta']),halfunit(raw['ma']),halfunit(raw['r'])
    # (c) output rounding, in comparison units
    c={}
    for k in ANG:
        x=t[k]; h=halfunit(raw[k]); c[k]=abs(deg_of(k,x+h)-deg_of(k,x-h))/2
    for k in PH: c[k]=halfunit(raw[k])*180
    for k in MS: c[k]=halfunit(raw[k])/t[k]
    # A7
    mee_rel,spr=paper_inconsistency(n)
    dropped=[]
    if abs(mee_rel/t['mee']-1)>max(spr/t['mee']+c['mee'],0.01): dropped.append('mee')
    res=[]; seen=[]
    for P,uc,cj,B in elements(n):
        m0=apply(B,cj,paper_mnu(n,t['eta'],t['ma']*1e-3,t['r'])[0])
        o0=obs(m0)
        # (a): input box +-half unit, 27 points
        a={k:0.0 for k in CHECK+['b']}
        for de,dm,dr in itertools.product((-1,0,1),repeat=3):
            o=obs(apply(B,cj,paper_mnu(n,t['eta']+de*he,(t['ma']+dm*hm)*1e-3,t['r']+dr*hr)[0]))
            D=diffs(o,o0)
            for k in a: a[k]=max(a[k],D[k])
        D=diffs(o0,ref)
        tol={k:max(a[k]+c[k],0.5 if k in ANG+PH else 0.01) for k in a}
        ok={k:bool(D[k]<=tol[k]) for k in a}
        gated=[k for k in CHECK if k not in dropped]
        cpconj=abs(((o0['d']-t['d']+1)%2)-1) > abs(((o0['d']-(2-t['d'])+1)%2)-1)   # closer to the CP conjugate
        passed=all(ok[k] for k in gated) and o0['order']==('NO' if n[0]=='N' else 'IO') and not cpconj
        dup=any(np.allclose(m0,s_) for s_ in seen); seen.append(m0)
        res.append(dict(cp_conjugate_delta=bool(cpconj),P=P,Ul_conj=uc,conj=cj,passed=passed,duplicate_of_earlier=dup,obs={k:(float(v) if not isinstance(v,str) else v) for k,v in o0.items()},
                        diff=D,tol=tol,ok=ok))
    return res,dropped,mee_rel
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        res,dropped,mr=admission(n)
        P=[r for r in res if r['passed']]
        print(n,'dropped',dropped,'(mee from paper own numbers %.2f vs %.2f)'%(mr,T7[n]['mee']))
        for r in P: print('   PASS',r['P'],r['Ul_conj'],r['conj'],'dup' if r['duplicate_of_earlier'] else '', {k:round(r['obs'][k],4) for k in ['s13','s12','s23','d','b']}, {k:(round(r['diff'][k],3),round(r['tol'][k],3)) for k in ['s12','d','b','mB']})
        if not P:
            best=sorted(res,key=lambda r:-sum(r['ok'].values()))[:2]
            for r in best: print('   best-fail',r['P'],r['Ul_conj'],r['conj'],{k:(round(r['diff'][k],3),round(r['tol'][k],3)) for k in r['ok'] if not r['ok'][k]})
