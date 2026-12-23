"""Phase 2 runner (PLAN Section 6 coarse grid at the benchmark; Section 10 order; amendments A1-A9).

    python3 pipeline/phase2/run_phase2.py [--workers 2] [--rows R24,R25]

One JSON per row in results/phase2/<row>.json, written as soon as the row (coarse grid plus the one ratio refinement)
is finished. Resumable: finished rows are skipped, and finished ratio columns are cached in results/phase2/cache/<row>/ (and /tmp/phase2/cache/ is read too).
No bisection (phase 3), no systematics, no fit-region points.
"""
import argparse
import json
import os
import signal
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
REPO = os.path.dirname(PIPE)
ULS = ['/root/claude-science-work/claude-042486f3/.cache/src/ulysses-3.0.2-unpacked/ulysses-3.0.2',
       '/root/claude-science-work/claude-042486f3/.cache/src/progressbar-2.5-unpacked/progressbar-2.5']
for p in ULS + [PIPE, HERE]:
    if p not in sys.path:
        sys.path.insert(0, p)

import numpy as np  # noqa: E402
import warnings  # noqa: E402
warnings.filterwarnings('ignore')

OUT = os.path.join(REPO, 'results', 'phase2')
CACHE = os.path.join(REPO, 'results', 'phase2', 'cache')   # durable (committed at checkpoints)
OLD_CACHE = '/tmp/phase2/cache'                           # first launch wrote here; still read on resume
POINT_TIMEOUT = 900      # s; a solve that takes longer is recorded as a failed solve (NaN), never silently dropped

_specs = {}


def _spec(rid):
    import spec
    if rid not in _specs:
        _specs[rid] = spec.RowSpec(rid)
    return _specs[rid]


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout()


def solve_point(s, h, M):
    from atlas.run import eta_mssm, eta_sm
    if s.susy:
        return eta_mssm(h, M, init=0, tanb=s.tanb)
    return eta_sm(h, M, '2DME' if s.rhn == 2 else '3DME', 0)


def run_column(rid, lr):
    """All M1 grid points of one ratio point (worker process). Cached."""
    d = os.path.join(CACHE, rid); os.makedirs(d, exist_ok=True)
    path = os.path.join(d, '%+.4f.json' % lr)
    for pth in (path, os.path.join(OLD_CACHE, rid, '%+.4f.json' % lr)):
        if os.path.exists(pth):
            try:
                return json.load(open(pth))
            except ValueError:      # truncated file from an interrupted copy: recompute
                pass
    s = _spec(rid)
    ordering, x, excluded, grid = s.column(lr)
    pts = []
    t0 = time.time()
    signal.signal(signal.SIGALRM, _alarm)
    for lm in grid:
        h, M, names = s.yukawa(lr, lm)
        ok, ymax = s.perturbative(h)
        rec = dict(lM1=lm, M=list(M), names=list(names), ymax=ymax, perturbative=ok, eta=None, sec=0.0)
        if ok:
            t = time.time()
            signal.alarm(POINT_TIMEOUT)
            try:
                e = solve_point(s, h, M)
                rec['eta'] = float(e) if np.isfinite(e) else None
                if not np.isfinite(e):
                    rec['error'] = 'non-finite eta (%r)' % e
            except _Timeout:
                rec['error'] = 'timeout after %d s' % POINT_TIMEOUT
            except Exception as ex:   # recorded as a failed solve
                rec['error'] = repr(ex)[:300]
            finally:
                signal.alarm(0)
            rec['sec'] = time.time() - t
        pts.append(rec)
    col = dict(lr=lr, ratio=x, ordering=ordering, excluded=excluded, points=pts, seconds=time.time() - t0, pid=os.getpid())
    tmp = path + '.tmp'
    json.dump(col, open(tmp, 'w')); os.replace(tmp, path)
    return col


# ----------------------------------------------------------------------------------------------------------- analysis
def column_success(col, target):
    """PLAN Section 6 ratio-point rule. Returns dict(success, bracket=(last failing lM1 or None, first succeeding lM1),
    flags). Bracket used = the lowest fail->success onset whose bracket has no sign change (eta of the last failing
    point >= 0); a lower onset with a sign change is flagged."""
    pts = [p for p in col['points'] if p['perturbative']]
    flags = []
    if any(p.get('error') for p in pts):
        flags.append('failed solve(s) at lM1 = %s' % ', '.join('%g' % p['lM1'] for p in pts if p.get('error')))
    onsets = []
    for i, p in enumerate(pts):
        e = p['eta']
        if e is not None and e >= target:
            prev = pts[i - 1] if i > 0 else None
            if prev is None:
                onsets.append((None, p['lM1'], False))
            else:
                pe = prev['eta']
                if pe is None or pe < target:
                    sc = pe is not None and pe < 0
                    if pe is None:
                        flags.append('onset at lM1 = %g follows a failed solve' % p['lM1'])
                    onsets.append((prev['lM1'], p['lM1'], sc))
    good = [o for o in onsets if not o[2]]
    if onsets and onsets[0][2]:
        flags.append('sign change inside the lowest onset bracket [%g, %g]' % (onsets[0][0], onsets[0][1]))
    if not good:
        return dict(success=False, bracket=None, onsets=[list(o) for o in onsets], flags=flags,
                    top_perturbative_lM1=pts[-1]['lM1'] if pts else None)
    b = good[0]
    if b[0] is None:
        flags.append('success at the lower edge (lM1 = 8): minimum <= 1e8 GeV')
    if pts and b[1] == pts[-1]['lM1']:
        flags.append('first success at the top perturbative grid point (upper edge)')
    return dict(success=True, bracket=[b[0], b[1]], onsets=[list(o) for o in onsets], flags=flags,
                top_perturbative_lM1=pts[-1]['lM1'])


def sign_changes(cols_by_lr, order_lrs):
    """Adjacent ratio points (same ordering) whose eta differs in sign at a common M1 grid value."""
    out = []
    for a, b in zip(order_lrs[:-1], order_lrs[1:]):
        ca, cb = cols_by_lr[a], cols_by_lr[b]
        ea = {p['lM1']: p['eta'] for p in ca['points'] if p['perturbative'] and p['eta'] is not None}
        eb = {p['lM1']: p['eta'] for p in cb['points'] if p['perturbative'] and p['eta'] is not None}
        common = sorted(set(ea) & set(eb))
        lms = [m for m in common if np.sign(ea[m]) != np.sign(eb[m])]
        if lms:
            out.append(dict(between=[a, b], at_lM1=lms))
    return out


def orderings(cols, lrs):
    """Group ratio points by ordering, each group sorted by ratio and split at excluded windows."""
    groups = {}
    for lr in sorted(lrs):
        c = cols[lr]
        if c['excluded']:
            continue
        groups.setdefault(c['ordering'], []).append(lr)
    return groups


def ordering_verdict(cols, group, succ, coarse_step):
    """Two ratio points adjacent in the (merged) grid both succeed. Returns verdict with the coarse min-M1 bracket."""
    pairs = [(a, b) for a, b in zip(group[:-1], group[1:]) if succ[a]['success'] and succ[b]['success']
             and abs(b - a) <= coarse_step + 1e-9]
    pairs_coarse = [(a, b) for (a, b) in pairs if abs(b - a) > coarse_step - 1e-9]
    members = sorted(set([a for p in pairs for a in p]))
    res = dict(success=bool(pairs), succeeding_pairs=[list(p) for p in pairs],
               success_coarse_pairs_only=bool(pairs_coarse) or _coarse_only(group, succ, coarse_step))
    if pairs:
        best = min(members, key=lambda lr: (succ[lr]['bracket'][1], lr))
        bm = succ[best]['bracket']
        res['min_bracket_lM1'] = bm
        res['at_ratio_lr'] = best
        res['ratio_points_at_min'] = [lr for lr in members if succ[lr]['bracket'][1] == bm[1]]
        flags = []
        if bm[0] is None:
            flags.append('lower edge: minimum M1 <= 1e8 GeV')
        if best in (group[0], group[-1]):
            flags.append('minimum at a ratio-grid edge (log ratio %g)' % best)
        for lr in res['ratio_points_at_min']:
            for f in succ[lr]['flags']:
                if 'upper edge' in f:
                    flags.append('first success at the top perturbative point (ratio %g)' % lr)
        res['edge_flags'] = flags
    return res


def _coarse_only(group, succ, coarse_step):
    """The same rule applied to the coarse ratio grid only (refined midpoints removed)."""
    g = [lr for lr in group if abs(round(lr / coarse_step) * coarse_step - lr) < 1e-9]
    return any(succ[a]['success'] and succ[b]['success'] for a, b in zip(g[:-1], g[1:]) if abs(b - a) <= coarse_step + 1e-9)


def analyse(rid, cols):
    import spec
    s = _spec(rid)
    succ = {lr: column_success(c, spec.TARGET) for lr, c in cols.items()}
    groups = orderings(cols, cols.keys())
    verdicts = {o: ordering_verdict(cols, g, succ, spec.STEP) for o, g in groups.items()}
    return succ, groups, verdicts


def row_record(rid, cols, refine_info, wall):
    import spec
    s = _spec(rid)
    succ, groups, verdicts = analyse(rid, cols)
    npts = sum(1 for c in cols.values() for p in c['points'])
    nsolved = sum(1 for c in cols.values() for p in c['points'] if p['perturbative'])
    nfail = sum(1 for c in cols.values() for p in c['points'] if p.get('error'))
    nonpert = npts - nsolved
    cpu = sum(p['sec'] for c in cols.values() for p in c['points'])
    succ_any = any(v['success'] for v in verdicts.values())
    import ulysses, scipy, numba
    return dict(
        row=rid, group=spec.GROUP[rid], members=s.row.members, status=s.status,
        counted='never (convention-ambiguous: run and report)' if s.status == 'Convention-ambiguous' else 'yes',
        susy=s.susy, tanb=s.tanb, solver=s.solver, treatment='2DME-equivalent MSSM density matrix, 2 heavy states, vanishing initial abundance, no regime switching' if s.susy else '2DME',
        susy_source='registry (susy, tanb) checked against the paper text (modular supersymmetric framework)',
        benchmark=s.bench_source, scan_kind=s.kind, ratio_label=s.ratio_label, heavy_names=s.names,
        lean_mode=s.lean, lean_reasons=s.lean_reasons,
        grid=dict(lM1_min=spec.LM1_MIN, step=spec.STEP, M_cap=spec.M_CAP, ratio_points=sorted(cols.keys()),
                  perturbativity='|Y_ij| <= 1 with Y = m_D/v_u (SUSY rows: |h|/sin b)' if s.susy else '|Y_ij| <= 1',
                  target=spec.TARGET),
        refinement=refine_info,
        n_points=npts, n_solved=nsolved, n_nonperturbative=nonpert, n_failed_solves=nfail,
        cpu_seconds=cpu, wall_seconds=wall,
        verdict=dict(success=succ_any, orderings=verdicts),
        ratio_points={('%+.4f' % lr): succ[lr] for lr in sorted(cols)},
        columns=[cols[lr] for lr in sorted(cols)],
        versions=dict(ulysses=getattr(ulysses, '__version__', '3.0.2'), scipy=scipy.__version__, numpy=np.__version__,
                      numba=numba.__version__, python=sys.version.split()[0]),
    )


# ---------------------------------------------------------------------------------------------------------- driver
def main():
    import multiprocessing as mp
    import spec
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=2)
    ap.add_argument('--rows', default='')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    rows = spec.rows_to_run() if not a.rows else a.rows.split(',')
    todo = [r for r in rows if not os.path.exists(os.path.join(OUT, r + '.json'))]
    print('rows to do: %d of %d' % (len(todo), len(rows)), flush=True)
    ctx = mp.get_context('fork')
    pool = ctx.Pool(a.workers, maxtasksperchild=50)
    state = {}
    pending = {}

    queue = []                    # (rid, lr) in PLAN order; refinement columns go to the front

    def submit(rid, lr, front=False):
        if front:
            queue.insert(0, (rid, lr))
        else:
            queue.append((rid, lr))

    for rid in todo:
        s = _spec(rid)
        state[rid] = dict(cols={}, stage='coarse', t0=None, refine=None, expected=set(s.ratios))
        for lr in s.ratios:
            submit(rid, lr)
    t_start = time.time()
    while pending or queue:
        while queue and len(pending) < a.workers + 1:
            rid, lr = queue.pop(0)
            if state[rid]['t0'] is None:
                state[rid]['t0'] = time.time()
            pending[(rid, lr)] = pool.apply_async(run_column, (rid, lr))
        time.sleep(1)
        for key in list(pending):
            ar = pending[key]
            if not ar.ready():
                continue
            rid, lr = key
            del pending[key]
            try:
                col = ar.get()
            except Exception:
                print('COLUMN FAILED %s %g\n%s' % (rid, lr, traceback.format_exc()), flush=True)
                col = dict(lr=lr, ratio=None, ordering='?', excluded=True, points=[], seconds=0, error=traceback.format_exc()[-500:])
            st = state[rid]
            st['cols'][lr] = col
            if set(st['cols']) >= st['expected'] and not any(k[0] == rid for k in pending) \
                    and not any(k[0] == rid for k in queue):
                if st['stage'] == 'coarse':
                    groups = orderings(st['cols'], st['cols'].keys())
                    sc = []
                    for o, g in groups.items():
                        sc += sign_changes(st['cols'], g)
                    mids = sorted(set(round((d['between'][0] + d['between'][1]) / 2, 6) for d in sc))
                    st['refine'] = dict(sign_changes=sc, refined_ratio_points=mids,
                                        rule='ratio grid refined once by 2 between adjacent ratio points (same ordering) '
                                             'whose eta differs in sign at a common M1 grid value')
                    st['stage'] = 'refine'
                    if mids:
                        st['expected'] |= set(mids)
                        for m in reversed(mids):
                            submit(rid, m, front=True)
                        print('%s: %d sign changes, refining at %s' % (rid, len(sc), mids), flush=True)
                        continue
                rec = row_record(rid, st['cols'], st['refine'], time.time() - st['t0'])
                path = os.path.join(OUT, rid + '.json')
                json.dump(rec, open(path + '.tmp', 'w'), default=float); os.replace(path + '.tmp', path)
                v = rec['verdict']
                print('%s done: success=%s cpu=%.0fs wall=%.0fs failed=%d  %s  [elapsed %.0fs]' % (
                    rid, v['success'], rec['cpu_seconds'], rec['wall_seconds'], rec['n_failed_solves'],
                    {o: (x['success'], x.get('min_bracket_lM1')) for o, x in v['orderings'].items()},
                    time.time() - t_start), flush=True)
    pool.close(); pool.join()
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
