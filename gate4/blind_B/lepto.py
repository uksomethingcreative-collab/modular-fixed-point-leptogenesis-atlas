"""Shard B: admission + tree-level CP + PLAN Sec. 6 primary scan (MSSM 2-state DME, tan b = 10) per case.
Usage: python3 lepto.py [keys...]; writes results/<key>.json as each case finishes (skips existing files)."""
import numpy as np, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "pipeline", "atlas", "solvers"))
import mssm_dme
from models import CASES, P132
from admit import admit, perm

V = 174.0; TANB = 10.0; SB = np.sin(np.arctan(TANB)); ETA_OBS = 6.1e-10; MCAP = 2e16
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)

def yukawa(key, conv, Matm, Msol):
    """Mass-basis Yukawa (rows e,mu,tau; columns [atm, sol]), m_D = v Y, under the admitted convention."""
    cs = CASES[key]; ma, r, e = cs["fit"]; ma *= 1e-12; ms = r*ma        # meV -> GeV
    A, S = cs["A"].astype(complex), cs["S"].astype(complex)
    if cs["cg"]: A, S = P132@A, P132@S
    Y = np.column_stack([np.sqrt(ma*Matm)/V*A, np.sqrt(ms*Msol)/V*np.exp(0.5j*np.pi*e)*S])
    Ul = cs["Ul"].conj() if conv["Ul_conj"] else cs["Ul"]
    Y = perm(conv["P"]) @ Ul.conj().T @ Y
    return Y.conj() if conv["conj"] else Y

def check_mnu(key, conv):
    """m_nu rebuilt from (Y_mass, diag M) vs transformed paper m_nu (Takagi-style check)."""
    from admit import mnu_paper, transform
    cs = CASES[key]; Y = yukawa(key, conv, 1e11, 3e12)
    m = V**2*Y@np.diag([1/1e11, 1/3e12])@Y.T*1e12
    mp,_ = transform(cs, mnu_paper(cs,*cs["fit"]), conv["P"], conv["Ul_conj"], conv["conj"])
    return float(np.abs(m-mp).max()/np.abs(mp).max())

def tree_cp(key, conv):
    Y = yukawa(key, conv, 1e10, 1e11); h = Y/SB; M = [1e10, 1e11]
    hh = h.conj().T@h
    unfl = abs(np.imag(hh[0,1]**2))
    fl = max(abs(np.imag(np.conj(h[a,0])*h[a,1]*hh[0,1])) for a in range(3))
    eps = [mssm_dme.eps_matrix(h, M, i, True) for i in range(2)]
    emax = max(np.abs(E).max() for E in eps)
    m3 = 0.0503e-9
    eDI = 3*M[0]*m3/(16*np.pi*(V*SB)**2)
    rel = emax/eDI
    status = "zero at tree level" if rel < 1e-12 else ("flavoured only" if unfl/np.abs(hh).max()**2 < 1e-12 else "normal")
    return dict(status=status, Im_YdY12_sq=float(unfl), max_flav_inv=float(fl), max_eps_over_DI=float(rel))

CDIR = os.path.join(HERE, "cache"); os.makedirs(CDIR, exist_ok=True)
_PC = {}
def eta_at(key, conv, lgM1, lgx):
    """Persistent (on-disk, append-only) cache around _eta_at so an interrupted case resumes."""
    if key not in _PC:
        _PC[key] = {}
        fn = os.path.join(CDIR, key+".jsonl")
        if os.path.exists(fn):
            for ln in open(fn):
                try: r = json.loads(ln); _PC[key][(r[0], r[1])] = (r[2], r[3])
                except Exception: pass
    k = (round(lgM1, 6), round(lgx, 6))
    if k not in _PC[key]:
        _PC[key][k] = _eta_at(key, conv, lgM1, lgx)
        with open(os.path.join(CDIR, key+".jsonl"), "a") as f: f.write(json.dumps([k[0], k[1], *_PC[key][k]])+"\n")
    return _PC[key][k]

def _eta_at(key, conv, lgM1, lgx):
    """lgx = log10(M_sol/M_atm). Returns (eta, maxY/sinb) or (None, maxY) if outside cap/perturbativity."""
    M1 = 10**lgM1
    if lgx > 0: Matm, Msol = M1, M1*10**lgx
    else: Msol, Matm = M1, M1*10**(-lgx)
    if max(Matm, Msol) > MCAP: return None, None
    Y = yukawa(key, conv, Matm, Msol)
    ymax = float(np.abs(Y/SB).max())
    if ymax > 1: return None, ymax
    order = [0,1] if Matm < Msol else [1,0]
    h = 1j*Y[:, order]; M = sorted([Matm, Msol])
    return float(mssm_dme.solve(h, M, init=0, susy=True, tanb=TANB)), ymax

def scan_ratio(key, conv, lgx, cache):
    """Scan M1 upward from 1e8; stop at first success with no sign change in the bracket, or at the cap."""
    rec = []; prev = None; j = 0; first_sc = None
    while True:
        lg = 8 + 0.25*j
        k = (round(lg,4), round(lgx,4))
        if k not in cache: cache[k] = eta_at(key, conv, lg, lgx)
        eta, ym = cache[k]
        if eta is None: return dict(lgx=lgx, success=False, coarse=None, scan=rec, cap=lg, last_sign=(np.sign(rec[-1][1]) if rec else 0),
                                    signchange_first_success=first_sc, lenient_coarse=None)
        rec.append((lg, eta))
        if eta >= ETA_OBS:
            if prev is None or prev[1] >= 0:
                if first_sc is None: return dict(lgx=lgx, success=True, coarse=lg, scan=rec, last_sign=1.0)
                return dict(lgx=lgx, success=False, coarse=None, scan=rec, last_sign=1.0,
                            signchange_first_success=first_sc, lenient_coarse=lg)
            if first_sc is None: first_sc = lg   # strict rule: first success's bracket has a sign change -> point fails
        prev = (lg, eta); j += 1

def bisect(key, conv, lgx, coarse, cache):
    if coarse <= 8 + 1e-9: return 8.0, True   # at the scan edge
    lo, hi = coarse-0.25, coarse
    while hi-lo > 0.05+1e-9:
        mid = 0.5*(lo+hi); eta,_ = eta_at(key, conv, mid, lgx)
        if eta is not None and eta >= ETA_OBS: hi = mid
        else: lo = mid
    return hi, False

def ordering(key, conv, sign, cache):
    lgxs = [sign*0.25*k for k in range(1, 13)]     # |log x| from 0.25 to 3; x=1 (|x-1|<0.1) excluded
    pts = {lgx: scan_ratio(key, conv, lgx, cache) for lgx in lgxs}
    # refine once near a sign change between adjacent ratio points
    refined = []
    for a, b in zip(lgxs[:-1], lgxs[1:]):
        sa = np.sign(pts[a]["scan"][-1][1]) if pts[a]["scan"] else 0
        sb = np.sign(pts[b]["scan"][-1][1]) if pts[b]["scan"] else 0
        if sa*sb < 0:
            mid = 0.5*(a+b); pts[mid] = scan_ratio(key, conv, mid, cache); refined.append(mid)
    keys = sorted(pts, key=abs)
    # adjacency: on the original grid (step 0.25), or on the refined grid (step 0.125) where refined
    def adj_pairs():
        pr = []
        for a, b in zip(keys[:-1], keys[1:]): pr.append((a, b))
        return pr
    good = set()
    for a, b in adj_pairs():
        if pts[a]["success"] and pts[b]["success"]: good |= {a, b}
    res = dict(points=[dict(lgx=p["lgx"], success=p["success"], coarse_lgM1=p["coarse"],
                            signchange_first_success=p.get("signchange_first_success"), lenient_coarse=p.get("lenient_coarse"),
                            eta_scan=p["scan"]) for p in (pts[k] for k in keys)], refined=refined)
    if not good:
        res.update(success=False, min_lgM1=None); return res
    cmin = min(pts[k]["coarse"] for k in good)
    best = None
    for k in sorted(good):
        if pts[k]["coarse"] == cmin:
            v, edge = bisect(key, conv, k, cmin, cache)
            if best is None or v < best[0]: best = (v, k, edge)
    res.update(success=True, min_lgM1=best[0], at_lgx=best[1], at_edge=best[2], coarse_min=cmin)
    return res

def run(key):
    fn = os.path.join(OUT, key+".json")
    if os.path.exists(fn): print("skip", key); return
    t0 = time.time()
    rows, passing = admit(key)
    out = dict(key=key, paper="2601.09598", case=key.split("_",1)[1],
               paper_fit=dict(zip(["ma_meV","ms_over_ma","eta_over_pi"], CASES[key]["fit"])),
               paper_Pl=CASES[key]["Pl"],
               admission=dict(n_conventions=len(rows), passing=[{k: x[k] for k in ("P","Ul_conj","conj","worst","obs","dev","tol")} for x in passing],
                              outcome=("Admitted" if len(passing)==1 else ("Not reproducible" if not passing else "multiple-pass"))))
    if len(passing) != 1:
        json.dump(out, open(fn,"w"), indent=1); return
    conv = passing[0]
    out["takagi_check_rel"] = check_mnu(key, conv)
    out["tree_cp"] = tree_cp(key, conv)
    if out["tree_cp"]["status"] != "zero at tree level":
        cache = {}
        out["lepto"] = dict(model="SUSY (MSSM 2-state DME, mssm_dme.py)", tanb=TANB, eta_target=ETA_OBS,
                            init="vanishing", sign_note="admitted convention, no extra conjugation",
                            orderings={"M_atm < M_sol": ordering(key, conv, +1, cache),
                                       "M_sol < M_atm": ordering(key, conv, -1, cache)})
        out["n_solves_coarse"] = len(cache)
    out["cpu_s"] = time.time()-t0
    json.dump(out, open(fn,"w"), indent=1, default=float)
    o = out.get("lepto",{}).get("orderings",{})
    print(key, out["admission"]["outcome"], out["tree_cp"]["status"],
          {k:(v["success"], v["min_lgM1"]) for k,v in o.items()}, f"{out['cpu_s']:.0f}s", flush=True)

if __name__ == "__main__":
    for key in (sys.argv[1:] or list(CASES)): run(key)
