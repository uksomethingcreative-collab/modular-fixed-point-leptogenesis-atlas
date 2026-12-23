"""Blind D: PLAN Section 6 primary-treatment scan for two-heavy-state cases (A5 MSSM DME solver; susy=False = SM 2DME)."""
import numpy as np, time, sys, os
from common import ROOT
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'atlas', 'solvers'))
import mssm_dme
V = 174.0
ETA = 6.1e-10
STEP = 0.25
CAP = np.log10(2e16)

def make_Y(Yhat, M):
    """Yhat: 3x2 (GeV^1/2), with m_nu = Yhat Yhat^T in the admitted convention; Y = Yhat diag(M)^1/2 / v."""
    return Yhat * np.sqrt(np.asarray(M))[None, :] / V

class Scanner:
    def __init__(self, Yhat, names, susy, tanb=10.0, log=print):
        self.Yhat = np.asarray(Yhat, complex); self.names = names
        self.susy = susy; self.tanb = tanb; self.log = log
        self.sb = np.sin(np.arctan(tanb)) if susy else 1.0
        self.cache = {}; self.nsolve = 0; self.t = 0.0
    def eta(self, light, lgM1, lgx):
        """light: index (0/1) of the named state that is lighter; lgx = log10(M_heavy/M_light)."""
        key = (light, round(lgM1, 6), round(lgx, 6))
        if key in self.cache: return self.cache[key]
        M1 = 10**lgM1; M2 = 10**(lgM1+lgx)
        cols = [light, 1-light]
        Yh = self.Yhat[:, cols]
        Y = make_Y(Yh, [M1, M2])
        pert = np.max(np.abs(Y))/self.sb
        if pert > 1.0:
            r = (None, pert)
        else:
            t0 = time.time()
            e = mssm_dme.solve(1j*Y, (M1, M2), susy=self.susy, tanb=self.tanb)
            self.t += time.time()-t0; self.nsolve += 1
            r = (float(e), pert)
        self.cache[key] = r
        return r
    def ok(self, r): return r[0] is not None and r[0] >= ETA
    def ratio_point(self, light, lgx):
        top = CAP - lgx
        grid = [8.0 + STEP*k for k in range(int(np.floor((top-8.0)/STEP+1e-9))+1)]
        rows = [(g,)+self.eta(light, g, lgx) for g in grid]
        first = next((i for i, rw in enumerate(rows) if rw[1] is not None and rw[1] >= ETA), None)
        out = dict(lgx=lgx, grid=[[g, e, p] for g, e, p in rows])
        if first is None:
            out.update(success=False); return out
        if first == 0:
            out.update(success=True, edge=True, lgM1min=8.0, signchange=False); return out
        lo, hi = rows[first-1][0], rows[first][0]
        elo = rows[first-1][1]
        sc = (elo is not None and elo < 0)
        # bisection to 0.05 in log10
        while hi - lo > 0.05 + 1e-9:
            mid = 0.5*(lo+hi); r = self.eta(light, mid, lgx)
            if r[0] is not None and r[0] < 0 and (elo is None or elo >= 0): sc = True
            if self.ok(r): hi = mid
            else: lo = mid
        out.update(success=not sc, edge=False, lgM1min=hi, bracket=[rows[first-1][0], rows[first][0]], signchange=sc)
        return out

    def ordering(self, light, fixed_lgx=None, lgx_max=3.0):
        """Scan one ordering (named state `light` lighter). fixed_lgx: fixed ratio (no ratio scan)."""
        if fixed_lgx is not None:
            pt = self.ratio_point(light, fixed_lgx)
            # no free ratio: two consecutive M1 grid values must both succeed
            g = pt['grid']; okk = [e is not None and e >= ETA for _, e, _ in g]
            two = any(okk[i] and okk[i+1] for i in range(len(okk)-1))
            return dict(light=self.names[light], points=[pt], success=bool(two and pt['success']),
                        lgM1min=pt.get('lgM1min') if (two and pt['success']) else None, fixed=True)
        lgxs = [STEP*k for k in range(1, int(round(lgx_max/STEP))+1)]   # x = 10^0.25 ... 10^3 ; |x-1|<0.1 excluded
        pts = {lx: self.ratio_point(light, lx) for lx in lgxs}
        # refine once near sign changes in the ratio direction (same M1 grid value, adjacent ratios)
        added = []
        for a, b in zip(lgxs[:-1], lgxs[1:]):
            ga = {round(r[0], 6): r[1] for r in pts[a]['grid']}; gb = {round(r[0], 6): r[1] for r in pts[b]['grid']}
            flip = any(ga[k] is not None and gb[k] is not None and np.sign(ga[k]) != np.sign(gb[k]) and
                       (ga[k] >= ETA or gb[k] >= ETA) for k in ga if k in gb)
            if flip: added.append(0.5*(a+b))
        for lx in added: pts[lx] = self.ratio_point(light, lx)
        keys = sorted(pts)
        # adjacency: one step apart in the (possibly refined) list
        succ_pairs = [(a, b) for a, b in zip(keys[:-1], keys[1:]) if pts[a]['success'] and pts[b]['success']]
        members = sorted(set([a for a, b in succ_pairs] + [b for a, b in succ_pairs]))
        best = min((pts[k]['lgM1min'] for k in members), default=None)
        bestx = [k for k in members if pts[k]['lgM1min'] == best]
        edge = any(pts[k].get('edge') for k in bestx)
        return dict(light=self.names[light], success=bool(succ_pairs), lgM1min=best, lgx_at_min=bestx,
                    edge=edge, refined=added, pairs=succ_pairs,
                    points=[pts[k] for k in keys], fixed=False)
