"""Third-agent driver for gate-4 case 50 (2607.07865 I12, row R61), ordering M_atm < M_sol.
Own grid, own sign-change rule, own bisection; physics from pipeline/atlas/solvers/mssm_dme.py (tan b = 10).
Y_hat (sqrt(meV), columns N_atm, N_sol) from two sources:
  'atlas_bench'  : models/fit.json R61 benchmark (re-fitted, our minimum)
  'paper_atlas'  : models/fit.json R61 paper_point
  'paper_blindA' : gate4/blind_A I12 Y at (1e10, 1e11) converted back to Y_hat (independent encoder)
Usage: python3 case50_driver.py <source> <lr1,lr2,...>   -> gate4/third/case50_<source>.json (merged in)"""
import sys, os, json, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
sys.path.insert(0, os.path.join(ROOT, 'pipeline/atlas/solvers'))
import mssm_dme
TANB = 10.0; SB = np.sin(np.arctan(TANB)); V = 174.0; TARGET = 6.1e-10; CAP = 2e16

def yhat(src):
    if src.startswith('atlas') or src == 'paper_atlas':
        f = json.load(open(os.path.join(ROOT, 'models/fit.json')))['rows']['R61']
        b = f['benchmark'] if src == 'atlas_bench' else f['paper_point']
        re, im = (np.array(x) for x in b['yhat_sqrt_meV'])
        return re + 1j * im
    d = json.load(open(os.path.join(ROOT, 'gate4/blind_A/results/2607.07865_I12.json')))
    Y = np.array([[complex(c) for c in row] for row in d['Y_at_Matm1e10_Msol1e11']])
    return Y * V / np.sqrt(np.array([1e10, 1e11])) * 1e6     # sqrt(GeV) -> sqrt(meV)

def point(Yh, lr, lM1):
    Ma = 10 ** lM1; Ms = Ma * 10 ** lr                       # lr > 0: M_atm < M_sol, M1 = M_atm
    if max(Ma, Ms) > CAP: return None
    Y = Yh * 1e-6 * np.sqrt(np.array([Ma, Ms])) / V            # SM normalisation m_D/174
    ymax = np.abs(Y).max() / SB
    if ymax > 1: return dict(lM1=lM1, pert=False, ymax=ymax)
    h, M = (Y, (Ma, Ms)) if Ma <= Ms else (Y[:, ::-1], (Ms, Ma))
    return dict(lM1=lM1, pert=True, ymax=ymax, eta=float(mssm_dme.solve(h, M, susy=True, tanb=TANB)))

def column(Yh, lr):
    pts = []; l = 8.0
    while True:
        p = point(Yh, lr, l)
        if p is None or not p['pert']: break
        pts.append(p); l = round(l + 0.25, 4)
    return pts

def verdict(pts):
    """Strict reading (Section 6 + phase2_check ruling (a)): lowest onset only; fail if eta one step below < 0."""
    for k, p in enumerate(pts):
        if p['eta'] >= TARGET:
            if k == 0: return dict(success=True, bracket=None, first=p['lM1'], note='first success at 10^8 (<= 10^8)')
            lo = pts[k - 1]
            clean = lo['eta'] > 0
            return dict(success=clean, bracket=[lo['lM1'], p['lM1']], first=p['lM1'],
                        eta_lo=lo['eta'], eta_hi=p['eta'], note='' if clean else 'sign change inside lowest onset bracket')
    return dict(success=False, bracket=None, first=None, note='no grid value reaches 6.1e-10')

def bisect(Yh, lr, lo, hi, tol=1/32):
    while hi - lo > tol + 1e-12:
        mid = 0.5 * (lo + hi); p = point(Yh, lr, mid)
        if p['eta'] >= TARGET: hi = mid
        else: lo = mid
    return lo, hi

if __name__ == '__main__':
    src = sys.argv[1]; lrs = [float(x) for x in sys.argv[2].split(',')]
    out_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'case50_{src}.json')
    out = json.load(open(out_f)) if os.path.exists(out_f) else dict(source=src, columns={})
    Yh = yhat(src); out['yhat_sqrt_meV'] = [Yh.real.tolist(), Yh.imag.tolist()]
    for lr in lrs:
        pts = column(Yh, lr); v = verdict(pts)
        if v['success'] and v['bracket']: v['bisect'] = bisect(Yh, lr, *v['bracket'])
        out['columns']['%.4f' % lr] = dict(lr=lr, points=pts, verdict=v)
        json.dump(out, open(out_f, 'w'), indent=1)
        print(src, lr, v, flush=True)
