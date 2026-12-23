"""Phase 2 pre-run checks: (1) a handful of A5 points (G7 I-IX, gate-1 conventions) through the phase-2 code path
(registry Yhat -> spec.yukawa -> solver), compared with A5's stored values and gate 1's recomputation; (2) timing of
a few points per solver, to project the total. Output: /tmp/phase2/precheck.json (summarised in PLAN_RUN.md)."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_phase2  # noqa: F401  (sets sys.path for ULYSSES and the pipeline)
import numpy as np
import spec
from atlas.run import eta_mssm, eta_sm

REPO = spec.REPO
G1 = os.path.join(REPO, 'gate1')
A5ROW = {'I': 'R15', 'II': 'R16', 'III': 'R17', 'IV': 'R18', 'V': 'R19', 'VI': 'R20', 'VII': 'R21', 'VIII': 'R22', 'IX': 'R23'}


def a5_checks():
    out = []
    picks = [('mssm_I_I_3_10.json', [0, 2]), ('mssm_I_IX_0.3_5.json', [0, 1]), ('mssm_V_VIII_0.3_30.json', [0, 1]),
             ('mssm_V_II_3_10.json', [0])]
    for f, idx in picks:
        d = json.load(open(os.path.join(G1, f)))
        for i in idx:
            p = d['points'][i]
            if p['init'] != 0:
                continue
            s = spec.RowSpec(A5ROW[p['K']])
            h, M, n = s.yukawa(np.log10(p['x']), np.log10(p['M']))
            t = time.time(); e = eta_mssm(h, M, init=0, tanb=p['tanb']); dt = time.time() - t
            out.append(dict(kind='mssm', file=f, K=p['K'], x=p['x'], tanb=p['tanb'], M1=p['M'], a5=p['ref'], gate1=p['new'],
                            phase2=e, dlog_a5=float(np.log10(abs(e) / abs(p['ref']))), same_sign=bool(np.sign(e) == np.sign(p['ref'])), sec=dt))
    for f, idx in (('sm_main_II.json', [100, 200]), ('sm_main_VIII.json', [150, 250]), ('sm_extra_I.json', [120])):
        d = json.load(open(os.path.join(G1, f)))
        for i in idx:
            p = d['points'][i]
            s = spec.RowSpec(A5ROW[p['K']])
            Ma = 10 ** p['lM']; x = p['x']; Ml = min(Ma, x * Ma)
            h, M, n = s.yukawa(np.log10(x), np.log10(Ml))
            t = time.time(); e = eta_sm(h, M, '2DME', None if 'main' in f else 0); dt = time.time() - t
            out.append(dict(kind='sm', file=f, K=p['K'], x=x, lM_atm=p['lM'], a5=p['ref'], gate1=p['new'], phase2=e,
                            dlog_a5=float(np.log10(abs(e) / abs(p['ref']))), same_sign=bool(np.sign(e) == np.sign(p['ref'])), sec=dt))
    return out


def timing():
    out = []
    for rid in ('R24', 'R11', 'R64', 'R40'):
        s = spec.RowSpec(rid)
        lrs = [s.ratios[0], s.ratios[len(s.ratios) // 2], s.ratios[-1]]
        for lr in lrs:
            o, x, ex, grid = s.column(lr)
            for lm in (grid[0], grid[len(grid) // 2], grid[-1]):
                h, M, n = s.yukawa(lr, lm)
                ok, y = s.perturbative(h)
                if not ok:
                    continue
                t = time.time(); e = run_phase2.solve_point(s, h, M); dt = time.time() - t
                out.append(dict(row=rid, lr=lr, lM1=lm, eta=e, sec=dt))
    return out


if __name__ == '__main__':
    a = a5_checks()
    for r in a:
        print('%-4s %-24s K=%-4s phase2=%+.4e a5=%+.4e gate1=%+.4e dlog=%.4f' % (r['kind'], r['file'], r['K'], r['phase2'], r['a5'], r['gate1'], r['dlog_a5']), flush=True)
    t = timing()
    for r in t:
        print('%s lr=%+.2f lM1=%.2f eta=%+.3e %.2fs' % (r['row'], r['lr'], r['lM1'], r['eta'], r['sec']), flush=True)
    json.dump(dict(a5=a, timing=t), open('/tmp/phase2/precheck.json', 'w'), indent=1, default=float)
