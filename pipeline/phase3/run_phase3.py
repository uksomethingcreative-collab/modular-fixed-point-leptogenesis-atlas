"""Phase 3 runner (PLAN Section 6: bisection for the minimum M1; T_RH,min for the supersymmetric two-heavy-neutrino
rows; Section 10 order; referee/phase2_check.md rulings (a)-(e)).

    python3 pipeline/phase3/run_phase3.py [--workers 2] [--rows R24,R25]

Rows: every phase-2 row that succeeded in at least one ordering and is not in lean mode (lean rows stop after phase 2,
PLAN Section 10). Work unit: one (row, successful ordering). Unit results go to results/phase3/units/, and the row
JSON results/phase3/<row>.json is written as soon as all its units are done. Every solve is cached (core.py), so a
restart recomputes nothing that finished. Method: see results/phase3/PLAN_RUN.md.
"""
import argparse
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core  # noqa: E402
from core import P2R, spec, np, RES, TARGET, k6  # noqa: E402

UNITS = os.path.join(core.OUT, 'units')
TB2 = 2.0
WINDOW = 1.0          # T_RH coarse window above a ratio point's first success (log10 M1), extended while the min is at its top
ZCUT = 10.0           # skip an M1 point if M1 / ZCUT exceeds the best T_RH so far (it would need z_RH > 10 to compete)
REFINE_FACTOR = 1.25  # refine in M1 at every ratio point whose coarse T_RH min is within this factor of the best (max 3)
REFINE_MAX = 3
REFINE_OFFSETS = [-0.20, -0.15, -0.10, -0.05, 0.05, 0.10, 0.15, 0.20]
TB2_RATIOS = 2        # tan b = 2 label: at the best (up to) 2 ratio points of the row's own T_RH search


def phase3_rows():
    out, lean, failed = [], [], []
    for rid in spec.ORDER:
        d = json.load(open(os.path.join(core.P2OUT, rid + '.json')))
        if d['lean_mode']:
            lean.append(rid)
        elif not d['verdict']['success']:
            failed.append(rid)
        else:
            out.append(rid)
    return out, lean, failed


def ordering_units(rid):
    d = json.load(open(os.path.join(core.P2OUT, rid + '.json')))
    return [o for o, v in d['verdict']['orderings'].items() if v['success']]


def unit_path(rid, o):
    return os.path.join(UNITS, '%s__%s.json' % (rid, o.replace(' ', '').replace('<', 'lt')))


def coarse_pairs(group, succ):
    g = [lr for lr in group if abs(round(lr / spec.STEP) * spec.STEP - lr) < 1e-9]
    return [(a, b) for a, b in zip(g[:-1], g[1:]) if succ[a]['success'] and succ[b]['success'] and abs(b - a) <= spec.STEP + 1e-9]


# ------------------------------------------------------------------------------------------------------ bisection
def bisect(R, lr, br):
    """Bisect eta_B = target in log10 M1 inside the phase-2 bracket (last failing, first succeeding) to RES."""
    if br[0] is None:
        return dict(lr=lr, bracket_p2=br, min_lM1=br[1], bracket=br, steps=[], flags=['lower edge: minimum M1 <= 1e8 GeV'])
    lo, hi = br
    steps, flags = [], []
    while hi - lo > RES + 1e-9:
        mid = round((lo + hi) / 2, 6)
        e, ok, y, src = R.eta(lr, mid)
        steps.append(dict(lM1=mid, eta=e, perturbative=ok, ymax=y))
        if not ok:
            flags.append('non-perturbative point inside the bracket at lM1 = %g' % mid)
            hi = mid   # cannot happen for |Y| growing with M1; recorded if it does
            continue
        if e is None:
            flags.append('failed solve at lM1 = %g (counted as failure)' % mid)
        if e is not None and e >= TARGET:
            hi = mid
        else:
            if e is not None and e < 0:
                flags.append('eta_B < 0 at bisection point lM1 = %g' % mid)
            lo = mid
    return dict(lr=lr, bracket_p2=br, min_lM1=hi, bracket=[lo, hi], steps=steps, flags=flags)


# ------------------------------------------------------------------------------------------------------ T_RH
def trh_search(R, ratios, tb, fs, top, classes, window=WINDOW):
    """Coarse T_RH over the phase-2 M1 grid at each ratio point, then M1 refinement to 0.05.

    ratios: ratio points in processing order; fs[lr]: first log10 M1 to try; top[lr]: top perturbative grid M1 (row tan b;
    for tan b = 2 the solver's own perturbativity check excludes points); classes[lr]: set of labels the ratio belongs
    to ('merged', 'coarse'); pruning uses the largest current best among the ratio's classes."""
    pts = []
    best = {}

    def cur_best(lr):
        v = [best[c] for c in classes[lr] if c in best]
        return max(v) if len(v) == len(classes[lr]) else np.inf

    def record(r, lr):
        pts.append(r)
        if r['T_RH']:
            for c in classes[lr]:
                best[c] = min(best.get(c, np.inf), r['T_RH'])

    per_ratio = {}
    for lr in ratios:
        lm = fs[lr]
        hi = round(fs[lr] + window, 6)
        mine = []
        while lm <= top[lr] + 1e-9:
            if 10 ** lm / ZCUT > cur_best(lr):
                pts.append(dict(lr=lr, lM1=lm, tb=tb, z_RH=None, T_RH=None, note='skipped: M1/%g above best T_RH' % ZCUT))
                break
            r = R.trh(lr, lm, tb)
            r['stage'] = 'coarse'
            record(r, lr)
            if r['T_RH']:
                mine.append(r)
            if lm >= hi - 1e-9:
                if mine and mine[-1]['lM1'] == lm and min(mine, key=lambda q: q['T_RH']) is mine[-1]:
                    hi = round(hi + spec.STEP, 6)        # own minimum at the top of the window: extend
                else:
                    break
            lm = round(lm + spec.STEP, 6)
        per_ratio[lr] = min(mine, key=lambda q: q['T_RH']) if mine else None
    # refinement in M1 around the best coarse points
    cands = sorted([v for v in per_ratio.values() if v], key=lambda q: q['T_RH'])
    refined = []
    if cands:
        b0 = cands[0]['T_RH']
        sel = [c for c in cands if c['T_RH'] <= REFINE_FACTOR * b0][:REFINE_MAX]
        for c in sel:
            refined.append(c['lr'])
            for off in REFINE_OFFSETS:
                lm = round(c['lM1'] + off, 6)
                r = R.trh(c['lr'], lm, tb)
                r['stage'] = 'refine'
                record(r, c['lr'])
    return pts, refined


def best_of(pts, allowed):
    good = [p for p in pts if p.get('T_RH') and p['lr'] in allowed]
    return min(good, key=lambda p: p['T_RH']) if good else None


def run_unit(rid, o):
    path = unit_path(rid, o)
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time()
    R = core.Row(rid)
    d = R.p2
    v = d['verdict']['orderings'][o]
    succ = {float(k): x for k, x in d['ratio_points'].items()}
    cols = {c['lr']: c for c in d['columns']}
    group = [lr for lr in sorted(cols) if not cols[lr]['excluded'] and cols[lr]['ordering'] == o]
    merged_members = sorted(set(a for p in v['succeeding_pairs'] for a in p))
    cpairs = coarse_pairs(group, succ)
    coarse_members = sorted(set(a for p in cpairs for a in p))
    successful = [lr for lr in group if succ[lr]['success']]
    # 1. bisection at every successful ratio point
    bis = {lr: bisect(R, lr, succ[lr]['bracket']) for lr in successful}

    def min_over(members):
        if not members:
            return None
        m = min(bis[lr]['min_lM1'] for lr in members)
        at = [lr for lr in members if bis[lr]['min_lM1'] == m]
        b = bis[at[0]]
        flags = []
        if b['bracket_p2'][0] is None:
            flags.append('lower edge: minimum M1 <= 1e8 GeV')
        for lr in at:
            if lr in (group[0], group[-1]):
                flags.append('reached at a ratio-grid edge (log ratio %g)' % lr)
            if abs(lr) <= 0.375 + 1e-9:
                flags.append('reached next to the excluded window (log ratio %g)' % lr)
            for f in succ[lr]['flags']:
                if 'upper edge' in f:
                    flags.append('first success at the top perturbative point at log ratio %g (ratio-point flag; referee ruling (c))' % lr)
            flags += ['log ratio %g: %s' % (lr, f) for f in bis[lr]['flags']]
        only_edge = all(lr in (group[0], group[-1]) or abs(lr) <= 0.375 + 1e-9 for lr in at)
        return dict(min_lM1=m, min_M1_GeV=10 ** m, bracket_lM1=b['bracket'], at_ratio_lr=at, flags=flags,
                    only_at_edge_ratios=only_edge,
                    report='<= 1e8 GeV' if b['bracket_p2'][0] is None else '10^%.2f GeV' % m)

    minm = min_over(merged_members)
    minc = min_over(coarse_members)
    # 2. T_RH at the row's tan b over merged and coarse-only members, ratio points in order of their minimum M1
    allm = sorted(set(merged_members) | set(coarse_members), key=lambda lr: (bis[lr]['min_lM1'], lr))
    classes = {lr: ([c for c, mem in (('merged', merged_members), ('coarse', coarse_members)) if lr in mem]) for lr in allm}
    fs = {lr: succ[lr]['bracket'][1] for lr in allm}
    top = {lr: succ[lr]['top_perturbative_lM1'] for lr in allm}
    pts, refined = trh_search(R, allm, R.s.tanb, fs, top, classes)
    bm = best_of(pts, merged_members)
    bc = best_of(pts, coarse_members)
    zmax = max([p['z_RH'] for p in pts if p.get('z_RH')] or [0])
    tflags = []
    if bm and bm['stage'] == 'coarse' and bm['lr'] not in refined:
        tflags.append('best point not refined')
    if bm and abs(bm['lr']) <= 0.375 + 1e-9:
        tflags.append('T_RH,min next to the excluded window (log ratio %g)' % bm['lr'])
    if bm and bm['lr'] in (group[0], group[-1]):
        tflags.append('T_RH,min at a ratio-grid edge (log ratio %g)' % bm['lr'])
    if zmax > ZCUT:
        tflags.append('z_RH up to %.1f seen (above the pruning cut %g): pruning may matter' % (zmax, ZCUT))
    if any('up to z_RH' in (p.get('note') or '') for p in pts):
        tflags.append('eta >= target up to z_RH = 64 at some point (T_RH < M1/64 there; not used)')
    # 3. tan b = 2 label at the best (up to) 2 ratio points of the row-tan b search
    order = []
    for p in sorted([p for p in pts if p.get('T_RH') and p['lr'] in merged_members], key=lambda p: p['T_RH']):
        if p['lr'] not in order:
            order.append(p['lr'])
    r2 = order[:TB2_RATIOS]
    fs2 = {lr: round(max(spec.LM1_MIN, fs[lr] - 0.5), 6) for lr in r2}
    top2 = {lr: top[lr] for lr in r2}
    pts2, ref2 = trh_search(R, r2, TB2, fs2, top2, {lr: ['merged'] for lr in r2}, window=WINDOW + 0.5) if r2 else ([], [])
    b2 = best_of(pts2, r2)
    rec = dict(row=rid, ordering=o, group_ratio_points=group, merged_members=merged_members,
               coarse_members=coarse_members, bisection={('%+.4f' % k): x for k, x in bis.items()},
               min_M1=minm, min_M1_coarse_only=minc,
               min_M1_depends_on_refinement=bool((minc is None) != (minm is None) or (minm and minc and minm['min_lM1'] != minc['min_lM1'])),
               trh=dict(tanb=R.s.tanb, target=TARGET, best=bm, best_coarse_only=bc, refined_ratios=refined, flags=tflags,
                        n_points=len(pts), points=pts,
                        rule='coarse: phase-2 M1 grid from each ratio point first success, window %g dex extended while '
                             'the ratio minimum is at its top, skip once M1/%g > best; refine +-0.05..0.20 at the best '
                             'ratio points within x%g of the best (max %d)' % (WINDOW, ZCUT, REFINE_FACTOR, REFINE_MAX)),
               trh_tanb2=dict(tanb=TB2, ratios=r2, best=b2, refined_ratios=ref2, n_points=len(pts2), points=pts2,
                              rule='label: at the best %d ratio points of the row-tan b search, M1 from 0.5 below the row-tan b '
                                   'first success, window %g dex, same extension/refinement' % (TB2_RATIOS, WINDOW + 0.5)),
               n_solves=R.nsolve, cpu_seconds=R.cpu, wall_seconds=time.time() - t0, pid=os.getpid())
    os.makedirs(UNITS, exist_ok=True)
    json.dump(rec, open(path + '.tmp', 'w'), default=float); os.replace(path + '.tmp', path)
    return rec


# ------------------------------------------------------------------------------------------------------ row
MINI = 1.37e10
MINI_C23 = 1.9e10
MINI_C45 = 1.0e10


def row_record(rid, units):
    d = json.load(open(os.path.join(core.P2OUT, rid + '.json')))
    orders = {}
    for u in units:
        orders[u['ordering']] = u
    bests = [(u['trh']['best']['T_RH'], o) for o, u in orders.items() if u['trh']['best']]
    b2 = [(u['trh_tanb2']['best']['T_RH'], o) for o, u in orders.items() if u['trh_tanb2']['best']]
    T = min(bests) if bests else None
    T2 = min(b2) if b2 else None
    near = None
    if T:
        lt = np.log10(T[0])
        near = [thr for thr in (MINI, MINI_C23, MINI_C45) if abs(lt - np.log10(thr)) <= RES]
    import scipy, numba, ulysses
    return dict(
        row=rid, group=spec.GROUP[rid], status=d['status'], counted=d['counted'], susy=True, tanb=d['tanb'],
        solver=d['solver'], lean_mode=d['lean_mode'],
        phase2_verdict={o: dict(success=v['success'], coarse_only=v['success_coarse_pairs_only'],
                                bracket=v.get('min_bracket_lM1')) for o, v in d['verdict']['orderings'].items()},
        orderings={o: dict(min_M1=u['min_M1'], min_M1_coarse_only=u['min_M1_coarse_only'],
                           min_M1_depends_on_refinement=u['min_M1_depends_on_refinement'],
                           T_RH_min=u['trh']['best'], T_RH_min_coarse_only=u['trh']['best_coarse_only'],
                           T_RH_flags=u['trh']['flags'], T_RH_min_tanb2=u['trh_tanb2']['best'])
                   for o, u in orders.items()},
        T_RH_min=dict(GeV=T[0], ordering=T[1]) if T else None,
        T_RH_min_tanb2=dict(GeV=T2[0], ordering=T2[1]) if T2 else None,
        mini_split=dict(pass_c32=bool(T and T[0] <= MINI), pass_c23=bool(T and T[0] <= MINI_C23),
                        pass_c45=bool(T and T[0] <= MINI_C45), thresholds_GeV=dict(c23=MINI_C23, c32=MINI, c45=MINI_C45),
                        within_resolution_of=near,
                        pass_c32_at_tanb2=bool(T2 and T2[0] <= MINI),
                        note='instant reheating: T_RH,min is an upper estimate'),
        split=dict(pass_=bool(d['verdict']['success']), note='no reheating bound; equals the leptogenesis verdict'),
        n_solves=sum(u['n_solves'] for u in units), cpu_seconds=sum(u['cpu_seconds'] for u in units),
        units=units,
        versions=dict(scipy=scipy.__version__, numpy=np.__version__, numba=numba.__version__,
                      ulysses=getattr(ulysses, '__version__', '3.0.2'), python=sys.version.split()[0]),
    )


def main():
    import multiprocessing as mp
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=2)
    ap.add_argument('--rows', default='')
    a = ap.parse_args()
    rows, lean, failed = phase3_rows()
    if a.rows:
        rows = a.rows.split(',')
    todo = [r for r in rows if not os.path.exists(os.path.join(core.OUT, r + '.json'))]
    print('rows to do: %d of %d (lean, stop after phase 2: %s; failed phase 2: %s)' % (len(todo), len(rows), lean, failed), flush=True)
    units = [(r, o) for r in todo for o in ordering_units(r)]
    need = {r: set(ordering_units(r)) for r in todo}
    done = {r: [] for r in todo}
    ctx = mp.get_context('fork')
    pool = ctx.Pool(a.workers, maxtasksperchild=4)
    pending = {}
    t_start = time.time()
    queue = list(units)
    while pending or queue:
        while queue and len(pending) < a.workers + 1:
            k = queue.pop(0)
            pending[k] = pool.apply_async(run_unit, k)
        time.sleep(2)
        for k in list(pending):
            if not pending[k].ready():
                continue
            rid, o = k
            ar = pending.pop(k)
            try:
                u = ar.get()
            except Exception:
                print('UNIT FAILED %s %s\n%s' % (rid, o, traceback.format_exc()), flush=True)
                continue
            done[rid].append(u)
            print('  %s [%s]: min M1 %s, T_RH,min %s (tb2 %s), %d solves %.0f s' % (
                rid, o, u['min_M1']['report'] if u['min_M1'] else '-',
                '%.3e' % u['trh']['best']['T_RH'] if u['trh']['best'] else '-',
                '%.3e' % u['trh_tanb2']['best']['T_RH'] if u['trh_tanb2']['best'] else '-',
                u['n_solves'], u['cpu_seconds']), flush=True)
            if set(x['ordering'] for x in done[rid]) >= need[rid]:
                rec = row_record(rid, done[rid])
                p = os.path.join(core.OUT, rid + '.json')
                json.dump(rec, open(p + '.tmp', 'w'), default=float); os.replace(p + '.tmp', p)
                print('%s done: T_RH,min %s mini-split(c=3.2) %s  [elapsed %.0fs]' % (
                    rid, '%.3e' % rec['T_RH_min']['GeV'] if rec['T_RH_min'] else '-', rec['mini_split']['pass_c32'],
                    time.time() - t_start), flush=True)
    pool.close(); pool.join()
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
