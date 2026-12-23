"""PLAN Section 6 primary scan for shard C admitted cases. One worker process. Cache per case for resumability."""
import numpy as np, json, os, sys, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import save, load, cp_invariants, epsilon_max, davidson_ibarra, observables, PERMS, PERM_NAMES
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
os.makedirs(CACHE, exist_ok=True)
LOG_CAP = np.log10(2e16)
STEP = 0.25

class Cache:
    def __init__(self, key):
        self.fn = os.path.join(CACHE, key.replace('/', '_') + '.json')
        self.d = json.load(open(self.fn)) if os.path.exists(self.fn) else {}
        self.n = 0
    def get(self, k): return self.d.get(k)
    def put(self, k, v):
        self.d[k] = v; self.n += 1
        if self.n % 5 == 0: self.flush()
    def flush(self):
        json.dump(self.d, open(self.fn + '.tmp', 'w')); os.replace(self.fn + '.tmp', self.fn)

def Yphys(Yb, M, v=174.0):
    """Yb: columns sqrt(c_k [meV]) * alignment; M: masses (GeV) per column -> SM-normalised Yukawa m_D / v."""
    return Yb * np.sqrt(1e-12 * np.asarray(M, float)) / v

# ------------------------------------------------------------------ 2RHN MSSM
def eta_2rhn(Yb, M, tanb, cache, key):
    v = cache.get(key)
    if v is not None: return v
    from mssm_dme import solve
    order = np.argsort(M); Ms = np.asarray(M, float)[order]
    Y = Yphys(Yb, M)[:, order]
    sb = np.sin(np.arctan(tanb))
    if np.max(np.abs(Y)) / sb > 1:
        res = None
    else:
        res = float(solve(1j * Y, Ms, susy=True, tanb=tanb))
    cache.put(key, res); return res

def scan_ratio_2rhn(Yb, a, b, logx, tanb, cache):
    """Light state column a, heavy column b, log10(M_b/M_a)=logx. Returns dict with coarse first success.
    Jump start: eta(1e8) evaluated; if positive, jump to the grid point predicted by eta ~ M1, then walk to the
    bracket (failing grid point immediately below the first success). Full upward scan if eta(1e8) <= 0."""
    top = LOG_CAP - logx
    def ev(lm):
        M = [0, 0]; M[a] = 10**lm; M[b] = 10**(lm + logx)
        return eta_2rhn(Yb, M, tanb, cache, f'{a}{b}|{logx:.4f}|{lm:.4f}')
    ok = lambda e: e is not None and e >= lib.ETA_OBS
    grid = [round(8.0 + STEP * i, 4) for i in range(int((top - 8.0) / STEP + 1e-9) + 1)]
    ev_ = {}
    if not grid: return dict(logx=logx, pts=[], first=None, signchange=False, success=False)
    e8 = ev(grid[0]); ev_[grid[0]] = e8
    if ok(e8):
        first = grid[0]
    elif e8 is not None and e8 > 0:
        guess = 8.0 + np.log10(lib.ETA_OBS / e8)
        i = min(max(int(np.floor((guess - 8.0) / STEP)), 1), len(grid) - 1)
        first = None
        while 0 < i < len(grid):
            e = ev(grid[i]); ev_[grid[i]] = e
            if ok(e):
                ep = ev(grid[i - 1]); ev_[grid[i - 1]] = ep
                if ok(ep): i -= 1; continue
                first = grid[i]; break
            else:
                if e is None: break
                i += 1
    else:
        # eta(1e8) <= 0: stride-2 (0.5 in log10 M1) scan; once eta > 0 is seen, fill in the skipped point(s)
        first = None
        for g in grid[2::2] + ([grid[-1]] if (len(grid) - 1) % 2 else []):
            e = ev(g); ev_[g] = e
            if e is None or e > 0:
                gi = grid.index(g)
                for h in grid[max(gi - 1, 1):gi + 1]:
                    if h not in ev_: ev_[h] = ev(h)
                cands = [h for h in grid[1:gi + 1] if ok(ev_.get(h))]
                if cands:
                    first = cands[0]
                    if round(first - STEP, 4) not in ev_: ev_[round(first - STEP, 4)] = ev(round(first - STEP, 4))
                    break
                if e is None: break
    signchange = False
    if first is not None and first > 8.0:
        prev = ev_.get(round(first - STEP, 4))
        if prev is not None and prev < 0: signchange = True
    pts = sorted(ev_.items())
    return dict(logx=logx, pts=pts, first=first, signchange=signchange, success=(first is not None and not signchange))

def bisect_2rhn(Yb, a, b, logx, first, tanb, cache):
    if first <= 8.0 + 1e-9: return first, '<=1e8'
    lo, hi = first - STEP, first
    while hi - lo > 0.05 + 1e-12:
        mid = 0.5 * (lo + hi)
        M = [0, 0]; M[a] = 10**mid; M[b] = 10**(mid + logx)
        e = eta_2rhn(Yb, M, tanb, cache, f'{a}{b}|{logx:.4f}|{mid:.5f}')
        if e is not None and e >= lib.ETA_OBS: hi = mid
        else: lo = mid
    return hi, None

def ordering_verdict(rpts, step):
    """rpts: list of ratio-point dicts sorted by logx (same side of windows). Adjacent = consecutive entries
    whose logx differ by one (possibly refined) step."""
    rpts = sorted(rpts, key=lambda r: r['logx'])
    good = set()
    for r1, r2 in zip(rpts, rpts[1:]):
        if r1['success'] and r2['success'] and abs(r2['logx'] - r1['logx']) <= step + 1e-9:
            good.add(r1['logx']); good.add(r2['logx'])
    return sorted(good)

def run_2rhn(key, Yb, names, tanb, meta):
    cache = Cache(key)
    out = dict(meta); out['orderings'] = {}
    t0 = time.time()
    for a, b in ((0, 1), (1, 0)):
        oname = f'M_{names[a]} < M_{names[b]}'
        rpts = []
        for k in range(1, 13):
            r = scan_ratio_2rhn(Yb, a, b, k * STEP, tanb, cache); rpts.append(r)
        # sign change in ratio: compare sign of eta at the largest common M1 evaluated by neighbours; refine once
        refined = []
        for r1, r2 in zip(rpts, rpts[1:]):
            d1 = {round(lm, 4): e for lm, e in r1['pts'] if e is not None}; d2 = {round(lm, 4): e for lm, e in r2['pts'] if e is not None}
            common = sorted(set(d1) & set(d2))
            if common and np.sign(d1[common[-1]]) != np.sign(d2[common[-1]]):
                refined.append(scan_ratio_2rhn(Yb, a, b, 0.5 * (r1['logx'] + r2['logx']), tanb, cache))
        allr = rpts + refined
        step = STEP / 2 if refined else STEP
        # adjacency: in the refined grid consecutive points are one (refined) step apart only where refined;
        # use consecutive entries of the merged list, with step tolerance STEP (coarse pairs) or STEP/2 (refined)
        good = ordering_verdict(allr, STEP)
        res = dict(ratio_points=[dict(log10_ratio=r['logx'], first_log10M1=r['first'], signchange=r['signchange'], success=r['success'],
                                       eta=[(lm, e) for lm, e in r['pts']]) for r in sorted(allr, key=lambda r: r['logx'])],
                   refined_ratios=[r['logx'] for r in refined])
        if good:
            firsts = {r['logx']: r['first'] for r in allr if r['logx'] in good}
            cmin = min(firsts.values())
            best = None
            for lx, f in firsts.items():
                if f == cmin:
                    lmM, edge = bisect_2rhn(Yb, a, b, lx, f, tanb, cache)
                    if best is None or lmM < best[0]: best = (lmM, lx, edge)
            res.update(success=True, min_log10M1=best[0], at_log10_ratio=best[1], edge=best[2], successful_ratios=good)
        else:
            res.update(success=False, min_log10M1=None)
        out['orderings'][oname] = res
        cache.flush()
        print(key, oname, res['success'], res.get('min_log10M1'), res.get('at_log10_ratio'), f'{time.time() - t0:.0f}s', flush=True)
    out['solver'] = 'pipeline/atlas/solvers/mssm_dme.py (MSSM DME, susy=True, wfac=1, init=0)'
    out['runtime_s'] = time.time() - t0
    return out

# ------------------------------------------------------------------ 3RHN SM proxy (ULYSSES 3DME)
_U = None
def eta_3rhn(Yb, M, cache, key):
    global _U
    v = cache.get(key)
    if v is not None: return v
    order = np.argsort(M); Ms = np.asarray(M, float)[order]
    Y = Yphys(Yb, M)[:, order]
    if np.max(np.abs(Y)) > 1:
        cache.put(key, None); return None
    if _U is None:
        import uls_fix
        from ulysses.etab3DME import EtaB_3DME
        _U = EtaB_3DME(which_param='manual')
    h = 1j * Y
    pd = {'m': -3, 'M1': np.log10(Ms[0]), 'M2': np.log10(Ms[1]), 'M3': np.log10(Ms[2])}
    for i in range(3):
        for j in range(3):
            pd['Y%d%d_mag' % (i + 1, j + 1)] = abs(h[i, j]); pd['Y%d%d_phs' % (i + 1, j + 1)] = float(np.angle(h[i, j]))
    _U.setParams(pd)
    try:
        res = float(np.real(_U.EtaB))
        if not np.isfinite(res): res = 'nan'
    except Exception as ex:
        res = 'err:' + str(ex)[:60]
    cache.put(key, res); return res

def run_3rhn(key, Yb, names, meta, step=0.5):
    cache = Cache(key)
    t0 = time.time()
    grid = np.round(np.arange(-3, 3 + 1e-9, step), 4)
    pts = {}
    for lx, ly in itertools.product(grid, grid):
        if abs(10**lx - 1) < 0.1 or abs(10**ly - 1) < 0.1 or abs(10**(lx - ly) - 1) < 0.1: continue
        logs = np.array([0.0, lx, ly])           # log10 masses relative to M_atm (names order)
        order = tuple(int(i) for i in np.argsort(logs))
        rel = logs - logs.min()                  # relative to lightest
        res_pts = []; lm = 8.0; first = None; sc = False
        while lm + rel.max() <= LOG_CAP + 1e-9:
            M = 10**(lm + rel)
            e = eta_3rhn(Yb, M, cache, f'{lx:.3f}|{ly:.3f}|{lm:.4f}')
            res_pts.append((lm, e))
            if e is None: break
            if isinstance(e, float) and e >= lib.ETA_OBS:
                first = lm
                if len(res_pts) > 1 and isinstance(res_pts[-2][1], float) and res_pts[-2][1] < 0: sc = True
                break
            lm += STEP
        pts[(lx, ly)] = dict(order=order, rel=rel, pts=res_pts, first=first, signchange=sc, success=(first is not None and not sc))
        cache.flush()
    out = dict(meta); out['orderings'] = {}
    for perm in itertools.permutations(range(3)):
        oname = ' < '.join(f'M_{names[i]}' for i in perm)
        mine = {k: v for k, v in pts.items() if v['order'] == perm}
        good = set()
        for (lx, ly), v in mine.items():
            if not v['success']: continue
            for dx, dy in ((step, 0), (0, step)):
                nb = (round(lx + dx, 4), round(ly + dy, 4))
                if nb in mine and mine[nb]['success']: good.add((lx, ly)); good.add(nb)
        res = dict(n_ratio_points=len(mine), n_success_points=sum(v['success'] for v in mine.values()),
                   ratio_points=[dict(log10_x=k[0], log10_y=k[1], first_log10M1=v['first'], success=v['success'], signchange=v['signchange'],
                                      eta=v['pts']) for k, v in sorted(mine.items())])
        if good:
            cmin = min(mine[k]['first'] for k in good)
            best = None
            for k in good:
                if mine[k]['first'] != cmin: continue
                rel = mine[k]['rel']
                if cmin <= 8 + 1e-9: lmM, edge = cmin, '<=1e8'
                else:
                    lo, hi = cmin - STEP, cmin; edge = None
                    while hi - lo > 0.05 + 1e-12:
                        mid = 0.5 * (lo + hi)
                        e = eta_3rhn(Yb, 10**(mid + rel), cache, f'{k[0]:.3f}|{k[1]:.3f}|{mid:.5f}')
                        if isinstance(e, float) and e >= lib.ETA_OBS: hi = mid
                        else: lo = mid
                    lmM = hi
                if best is None or lmM < best[0]: best = (lmM, k, edge)
            res.update(success=True, min_log10M1=best[0], at_log10_ratios=best[1], edge=best[2], n_good=len(good))
        else:
            res.update(success=False, min_log10M1=None)
        out['orderings'][oname] = res
        print(key, oname, res['success'], res.get('min_log10M1'), res.get('at_log10_ratios'), flush=True)
    cache.flush()
    out['solver'] = 'ULYSSES 3.0.2 etab3DME with uls_fix imported; SM proxy (v=174), init abundance 0'
    out['runtime_s'] = time.time() - t0
    return out
