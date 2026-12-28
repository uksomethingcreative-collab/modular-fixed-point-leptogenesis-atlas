"""Apply PLAN S6 + phase2_check rulings (a),(b) to the third agent's case-50 columns (ordering M_atm < M_sol, lr > 0).
Refined midpoints count only where their coarse neighbours show a sign change of eta at a common M1 grid value."""
import json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def run(src):
    d = json.load(open(os.path.join(D, f'case50_{src}.json'))); cols = d['columns']
    eta = {float(k): {p['lM1']: p['eta'] for p in c['points']} for k, c in cols.items()}
    coarse = sorted(x for x in eta if abs(x*4 - round(x*4)) < 1e-9)
    refined = []
    for a, b in zip(coarse, coarse[1:]):
        if round(b - a, 6) != 0.25: continue
        common = set(eta[a]) & set(eta[b])
        sc = sorted(l for l in common if eta[a][l]*eta[b][l] < 0)
        if sc and (a+b)/2 in eta: refined.append(((a+b)/2, sc))
    grid = sorted(coarse + [r for r, _ in refined])
    ok = {x: cols['%.4f' % x]['verdict']['success'] for x in grid}
    pairs = [(a, b) for a, b in zip(grid, grid[1:]) if ok[a] and ok[b]]
    mins = {x: cols['%.4f' % x]['verdict'].get('bisect') for x in {y for p in pairs for y in p}}
    coarse_pairs = [(a, b) for a, b in zip(coarse, coarse[1:]) if ok[a] and ok[b]]
    res = dict(source=src, coarse_points=coarse, refined_points=refined, merged_grid_successes=[x for x in grid if ok[x]],
               succeeding_pairs=pairs, coarse_only_pairs=coarse_pairs, success=bool(pairs),
               bisected_minima=mins, min_lM1=min((v[1] for v in mins.values()), default=None))
    print(json.dumps(res)); return res
if __name__ == '__main__':
    out = {s: run(s) for s in sys.argv[1:]}
    json.dump(out, open(os.path.join(D, 'case50_verdicts.json'), 'w'), indent=1)
