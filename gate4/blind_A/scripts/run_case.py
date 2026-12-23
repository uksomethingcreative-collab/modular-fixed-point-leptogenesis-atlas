import json, os, sys, time, numpy as np
from admission import *
from lepto import *
OUT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../results'))
TARGET=6.1e-10; LOGCAP=np.log10(2e16)
def yuk(n,el,Ma,Ms):
    P,uc,cj,B=el; return apply(B,cj,yukawa_paper(n,Ma,Ms),sym=False)
def equivalent(Y1,Y2):
    return np.allclose(np.abs(Y1),np.abs(Y2),rtol=1e-9,atol=1e-14) and np.allclose(Y1[:,0].conj()*Y1[:,1],Y2[:,0].conj()*Y2[:,1],rtol=1e-9,atol=1e-20)
def cp_screen(n,el):
    Ma,Ms=1e10,1e11; Y=yuk(n,el,Ma,Ms); h=Y/SB
    Ms_=[Ma,Ms]; out={}
    mi=np.sort(np.linalg.svd(V**2*Y@np.diag([1/Ma,1/Ms])@Y.T,compute_uv=False))
    eDI=3*min(Ma,Ms)*(mi[-1]-mi[0])/(16*np.pi*V**2)
    E=[mssm_dme.eps_matrix(h,np.array(Ms_),i,True) for i in range(2)]
    flav=max(np.abs(e).max() for e in E); unfl=max(abs(np.trace(e)) for e in E)
    hh=Y.conj().T@Y
    inv_unfl=float(np.imag(hh[0,1]**2)); inv_fl=[float(np.imag(Y[a,0].conj()*Y[a,1]*hh[0,1])) for a in range(3)]
    thr=1e-12*eDI
    status='zero at tree level' if flav<thr else ('flavoured only' if unfl<thr else 'normal')
    return dict(status=status,eps_DI=eDI,max_abs_eps_flavoured=float(flav),max_abs_eps_unflavoured=float(unfl),
                Im_YdY12_sq=inv_unfl,Im_flavoured_alpha=inv_fl,threshold=thr,at='M_atm=1e10, M_sol=1e11 GeV (susy eps, Y/sin b)')
def point(n,el,lM1,lx,light,cache):
    key=(round(lM1,5),round(lx,5),light)
    if key in cache: return cache[key]
    M1=10**lM1; M2=M1*10**lx
    Ma,Ms=(M1,M2) if light=='atm' else (M2,M1)
    Y=yuk(n,el,Ma,Ms); pert=np.abs(Y).max()/SB
    if pert>1: r=(None,pert)
    else: r=(float(eta_B(Y,Ma,Ms)[0]),pert)
    cache[key]=r; return r
def ratio_point(n,el,lx,light,cache,guess):
    """Coarse first-success search on the 0.25 M1 grid, starting from a guess and walking down/up.
    Assumes eta_B(M1) has no success below a failing grid value (eta_B ~ M1 here); every grid value
    between the bracket and the guess is evaluated."""
    cap=LOGCAP-lx; grid=np.arange(8.0,cap+1e-9,0.25)
    g=min(max(guess,8.0),grid[-1]); k=int(round((g-8)/0.25))
    def ev(k):
        e,p=point(n,el,grid[k],lx,light,cache); return e
    ok=lambda e: e is not None and e>=TARGET
    while k>0 and ev(k) is None: k-=1          # perturbativity failure at the guess: walk down
    def walk(k):
        if ok(ev(k)):
            while k>0 and ok(ev(k-1)): k-=1
            return k
        while True:
            k+=1
            if k>=len(grid): return None
            e=ev(k)
            if e is None: return None
            if ok(e): return k
    kk=walk(k)
    hist=lambda: sorted((float(a),e,float(p)) for (a,b,l),(e,p) in cache.items() if b==round(lx,5) and l==light)
    # guard against non-monotonic eta_B(M1): if any negative eta seen or no success, check every integer log10 M1 below
    if kk is None or any(h[1] is not None and h[1]<0 for h in hist()):
        top=len(grid) if kk is None else kk
        for j in range(0,top,4):
            if ev(j) is None: break
            if ok(ev(j)):
                kk=walk(j); break
    if kk is None:
        return dict(lx=lx,success=False,reason='no success up to cap or perturbativity',hist=hist())
    if kk==0: return dict(lx=lx,success=True,first=8.0,edge=True,hist=hist(),sign_change=False)
    eprev=ev(kk-1)
    if eprev is not None and eprev<0: return dict(lx=lx,success=False,reason='sign change in M1 bracket',first=float(grid[kk]),hist=hist(),sign_change=True)
    return dict(lx=lx,success=True,first=float(grid[kk]),edge=False,hist=hist(),sign_change=False)
def bisect(n,el,lx,light,cache,hi):
    lo=hi-0.25
    while hi-lo>0.05+1e-9:
        mid=0.5*(lo+hi); em,pm=point(n,el,mid,lx,light,cache)
        if em is not None and em>=TARGET: hi=mid
        else: lo=mid
    return float(hi)
def scan_ordering(n,el,light,log):
    cache={}; lxs=[0.25*i for i in range(1,13)]
    pts={}; guess=10.0
    for lx in lxs:
        t0=time.time(); pts[lx]=ratio_point(n,el,lx,light,cache,guess)
        if 'first' in pts[lx]: guess=pts[lx]['first']
        print('  ',n,light,lx,pts[lx]['success'],pts[lx].get('first',pts[lx].get('reason')),len(cache),round(time.time()-t0,1),flush=True)
    def signs(r): return {h[0]:np.sign(h[1]) for h in r['hist'] if h[1] is not None and abs(h[1])>1e-25}
    refined=[]
    for a,b in zip(lxs[:-1],lxs[1:]):
        sa,sb=signs(pts[a]),signs(pts[b]); common=set(sa)&set(sb)
        if any(sa[g]!=sb[g] for g in common) or pts[a]['success']!=pts[b]['success']:
            mid=0.5*(a+b); pts[mid]=ratio_point(n,el,mid,light,cache,pts[a].get('first',guess)); refined.append(mid)
    allx=sorted(pts); good=[]
    for a,b in zip(allx[:-1],allx[1:]):
        if pts[a]['success'] and pts[b]['success']: good+=[a,b]
    good=sorted(set(good))
    res=dict(light=light,success=bool(good),refined_ratios=refined,n_evals=None,points=None)
    if good:
        gmin=min(pts[x]['first'] for x in good)
        cands=[x for x in good if pts[x]['first']==gmin]
        if gmin==8.0: res.update(minlogM1=8.0,edge=True,at_log_ratio=cands[0],note='<= 1e8 GeV (edge)')
        else:
            mins={x:bisect(n,el,x,light,cache,gmin) for x in cands}
            for x in cands: pts[x]['minlogM1']=mins[x]
            best=min(mins,key=mins.get); res.update(minlogM1=mins[best],at_log_ratio=best,edge=False)
    for x in allx: pts[x]['hist']=sorted((float(a),e,float(p)) for (a,b,l),(e,p) in cache.items() if b==round(x,5) and l==light)
    res['points']=[pts[x] for x in allx]; res['n_evals']=len(cache)
    return res
def run(n):
    key='2607.07865_'+n; fn=os.path.join(OUT,key+'.json')
    if os.path.exists(fn): print('skip',n); return
    t0=time.time()
    res,dropped,meec=admission(n); mees=paper_inconsistency(n)[1]
    passing=[r for r in res if r['passed']]
    els={(e[0],e[1],e[2]):e for e in elements(n)}
    distinct=[]
    for r in passing:
        el=els[(r['P'],r['Ul_conj'],r['conj'])]; Y=yuk(n,el,1e10,1e11)
        if not any(equivalent(Y,yuk(n,d,1e10,1e11)) for d in distinct): distinct.append(el)
    out=dict(key=key,paper='2607.07865',case=n,
        model=dict(rho_L=C[n]['L'],G_l=C[n]['G'],P_paper=C[n]['P'],atm=list(map(str,C[n]['atm'])),sol=list(map(str,C[n]['sol'])),best_fit=T7[n]['raw']),
        susy=True,tanb=TANB,solver='pipeline/atlas/solvers/mssm_dme.py (2 heavy states, MSSM DME, tan b=10, zero initial abundance)',
        admission_dropped_A7=dropped,mee_from_paper_own_numbers=[meec,mees],
        convention_set_results=[{k:v for k,v in r.items()} for r in res],
        passing_elements=[(r['P'],r['Ul_conj'],r['conj']) for r in passing],
        n_physically_distinct_passing=len(distinct))
    if not passing:
        out['admission']='Not reproducible'
    else:
        out['admission']='Admitted' if len(distinct)==1 else 'pending: several distinct conventions pass'
        el=distinct[0]
        out['chosen_element']=dict(P=el[0],Ul_conj=el[1],conj=el[2])
        out['cp']=cp_screen(n,el)
        out['Y_at_Matm1e10_Msol1e11']=[[str(c) for c in row] for row in yuk(n,el,1e10,1e11)]
        if out['cp']['status']!='zero at tree level':
            out['orderings']={}
            for light,name in (('atm','M_atm < M_sol'),('sol','M_sol < M_atm')):
                out['orderings'][name]=scan_ordering(n,el,light,None)
                print(n,name,out['orderings'][name]['success'],out['orderings'][name].get('minlogM1'),flush=True)
            if len(distinct)>1:
                out['other_distinct']=[]
                for el2 in distinct[1:]:
                    o2={nm:scan_ordering(n,el2,l,None) for l,nm in (('atm','M_atm < M_sol'),('sol','M_sol < M_atm'))}
                    out['other_distinct'].append(dict(element=el2[:3],orderings={k:dict(success=v['success'],minlogM1=v.get('minlogM1')) for k,v in o2.items()}))
                same=all(all(o['orderings'][k]['success']==out['orderings'][k]['success'] for k in o['orderings']) for o in out['other_distinct'])
                out['admission']='Admitted' if same else 'Convention-ambiguous'
    out['seconds']=time.time()-t0
    json.dump(out,open(fn,'w'),indent=1,default=lambda o: o.item() if hasattr(o,'item') else str(o))
    print('done',n,out['admission'],out.get('cp',{}).get('status'),round(out['seconds']),flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
