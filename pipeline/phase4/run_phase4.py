"""Phase 4 runner (PLAN Section 7: labels and how systematics are run; Section 10 order).

    python3 pipeline/phase4/run_phase4.py [--workers 2] [--rows R25,R26]

Rows: the 52 counted phase-3 survivors (split category) plus R59a and R59b (run and reported, never counted).
Work unit: one (row, tag), tag = a systematic (core4.SYST) or a fit-region point (fit:<name>), plus 'primary' (the
T_RH baseline at the benchmark T_RH point) for the 21 mini-split rows. Units go to results/phase4/units/; the row JSON
results/phase4/<row>.json is written as soon as all its units are done. Every solve is cached (core4.py).

Minimum M1 (all rows): at the benchmark's ordering and ratio (PLAN Section 2: where the benchmark minimum M1 is
reached; every tied (ordering, ratio) point is run and the minimum over them is taken), starting from the primary
bracket [last failing, first succeeding] of phase 3:
  * eta at the primary first success hi; if it succeeds, eta at the primary last failure lo; if that also succeeds,
    walk down the phase-2 M1 grid (0.25) until a failure (or 1e8 GeV: "<= 1e8");
  * if hi fails, walk up the phase-2 grid until a success, or until the point is non-perturbative / above the cap
    ("no success up to the cap");
  * bisect the bracket to <= 0.05 in log10 M1 (phase-3 rules: success = eta_B >= 6.1e-10, perturbative).
  "Changes the verdict" (Section 7, systematics rule): the sign flips (eta_B < 0 at the primary minimum point), no
  success up to the cap, or the minimum moves by more than 0.3 in log10.

T_RH,min (the 21 mini-split survivors): at the ordering and ratio where the row's phase-3 T_RH,min is reached, A5
Section 5.2 method as phase 3 (core4.Row4.trh = phase-3 core.Row.trh per tag). M1 search: start at the phase-3 best M1,
step 0.25 in the downhill direction until T_RH rises (or there is no success), then refine on the 0.05 grid (b +- 0.10,
then +- 0.05 around the better point), so T_RH,min is resolved to 0.05 in log10 M1. The same search with primary
settings is the baseline; shifts are log10(T_RH,sys / T_RH,baseline). Changes the verdict: no T_RH found (no success)
or a move of more than 0.3 in log10.
"""
import argparse
import json
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core4  # noqa: E402
from core4 import spec, np, RES, TARGET, k6, SYST, SYST_LABEL, FIT_POINTS  # noqa: E402

UNITS = os.path.join(core4.OUT, 'units')
SHIFT = 0.3
LM1_MIN = spec.LM1_MIN
MINI = 1.37e10
STEP = spec.STEP


def rows():
    out = []
    for rid in spec.ORDER:
        p = os.path.join(core4.P3OUT, rid + '.json')
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        if d['split']['pass_']:
            out.append(rid)
    return out


def bench_points(p3):
    """Benchmark (ordering, ratio) points: every tied point at the row minimum M1 over orderings (merged grid)."""
    best = min(v['min_M1']['min_lM1'] for v in p3['orderings'].values() if v['min_M1'])
    pts = []
    for u in p3['units']:
        m = u['min_M1']
        if m and m['min_lM1'] == best:
            for lr in m['at_ratio_lr']:
                b = u['bisection']['%+.4f' % lr]
                pts.append(dict(ordering=u['ordering'], lr=lr, lo=b['bracket'][0], hi=b['bracket'][1]))
    return best, pts


def is_mini(p3):
    return bool(p3['mini_split']['pass_c32'])


def trh_point(p3):
    o = p3['T_RH_min']['ordering']
    b = p3['orderings'][o]['T_RH_min']
    return dict(ordering=o, lr=b['lr'], lM1=b['lM1'], T_RH=b['T_RH'], z_RH=b['z_RH'])


def has_fit(rid):
    f = core4.FIT[rid]
    return f.get('kind') != 'paper-fit' and bool(f.get('extreme_points'))


def unit_path(rid, tag):
    return os.path.join(UNITS, '%s__%s.json' % (rid, tag.replace(':', '_')))


# ------------------------------------------------------------------------------------------------- minimum M1
def succ(e, ok):
    return ok and e is not None and e >= TARGET


def rebisect(R, tag, lr, lo, hi):
    _, _, _, grid = R.s.column(lr)
    steps = []
    flags = []

    def ev(lm):
        e, ok, y, src = R.eta(tag, lr, lm)
        steps.append(dict(lM1=round(lm, 6), eta=e, perturbative=ok, ymax=y))
        return e, ok

    e_hi, ok_hi = ev(hi)
    e_lo = None
    sign_flip = bool(ok_hi and e_hi is not None and e_hi < 0)
    br = None
    no_success = False
    lower_edge = False
    if succ(e_hi, ok_hi):
        e_lo, ok_lo = ev(lo)
        if not succ(e_lo, ok_lo):
            br = [lo, hi]
        else:
            last = lo
            for p in sorted([g for g in grid if g < lo - 1e-9], reverse=True):
                e, ok = ev(p)
                if succ(e, ok):
                    last = p
                else:
                    br = [p, last]; break
            if br is None:
                lower_edge = True
                br = [None, last]
    else:
        last = hi
        for p in sorted([g for g in grid if g > hi + 1e-9]):
            e, ok = ev(p)
            if not ok:
                flags.append('non-perturbative at lM1 = %g: walk stopped' % p)
                break
            if succ(e, ok):
                br = [last, p]; break
            last = p
        if br is None:
            no_success = True
    if br is not None and br[0] is not None:
        a, b = br
        while b - a > RES + 1e-9:
            mid = round((a + b) / 2, 6)
            e, ok = ev(mid)
            if not ok:
                flags.append('non-perturbative point inside the bracket at lM1 = %g' % mid)
                b = mid; continue
            if e is None:
                flags.append('failed solve at lM1 = %g (counted as failure)' % mid)
            if succ(e, ok):
                b = mid
            else:
                a = mid
        br = [a, b]
    if any(s['eta'] is None and s['perturbative'] for s in steps):
        flags.append('failed solve(s)')
    new = None if no_success else br[1]
    return dict(lr=lr, primary_bracket=[lo, hi], eta_at_primary_min=e_hi, eta_at_primary_lo=e_lo,
                sign_flip=sign_flip, no_success=no_success, lower_edge=lower_edge, bracket=br, min_lM1=new,
                shift=None if new is None else round(new - hi, 6), steps=steps, flags=flags)


# ------------------------------------------------------------------------------------------------- T_RH,min
def trh_walk(R, tag, lr, lm0):
    pts = {}
    cap = np.log10(spec.M_CAP) - abs(lr)

    def T(lm):
        lm = round(lm, 6)
        if lm < LM1_MIN - 1e-9 or lm > cap + 1e-9:
            return None
        if lm not in pts:
            pts[lm] = R.trh(tag, lr, lm)
        return pts[lm]['T_RH']

    def val(lm):
        t = T(lm)
        return np.inf if t is None else t

    flags = []
    b = None
    if T(lm0) is not None:
        b = lm0
        for d in (-STEP, STEP):
            if val(lm0 + d) < val(b):
                lm = lm0 + d
                b = lm
                while val(lm + d) < val(lm):
                    lm = round(lm + d, 6); b = lm
                break
    else:
        note = pts[round(lm0, 6)]['note']
        if 'up to z_RH' in note:
            flags.append('eta >= target up to z_RH = 64 at the start point')
        lm = lm0
        while True:
            lm = round(lm + STEP, 6)
            if lm > cap + 1e-9:
                break
            t = T(lm)
            if pts[lm]['note'] == 'non-perturbative':
                break
            if t is not None:
                b = lm
                while val(lm + STEP) < val(lm):
                    lm = round(lm + STEP, 6); b = lm
                break
    if b is not None:
        c = b
        for o in (-0.10, 0.10):
            if val(b + o) < val(c):
                c = round(b + o, 6)
        for o in (-0.05, 0.05):
            val(c + o)
    good = [p for p in pts.values() if p['T_RH']]
    best = min(good, key=lambda p: p['T_RH']) if good else None
    if any('up to z_RH' in p['note'] for p in pts.values()):
        flags.append('eta >= target up to z_RH = 64 at some point (T_RH < M1/64 there; not used)')
    zmax = max([p['z_RH'] for p in good] or [0])
    return dict(lr=lr, start_lM1=lm0, best=best, points=sorted(pts.values(), key=lambda p: p['lM1']),
                n_points=len(pts), z_RH_max=zmax, flags=flags)


# ------------------------------------------------------------------------------------------------- unit
def run_unit(rid, tag):
    path = unit_path(rid, tag)
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time()
    R = core4.Row4(rid)
    p3 = R.p3
    rec = dict(row=rid, tag=tag, tanb=R.tb_of(tag))
    if tag != 'primary':
        best, bpts = bench_points(p3)
        res = []
        for bp in bpts:
            r = rebisect(R, tag, bp['lr'], bp['lo'], bp['hi'])
            r['ordering'] = bp['ordering']
            res.append(r)
        rec['min_M1'] = res
    if is_mini(p3):
        tp = trh_point(p3)
        rec['trh'] = trh_walk(R, tag, tp['lr'], tp['lM1'])
        rec['trh']['ordering'] = tp['ordering']
    rec.update(n_solves=R.nsolve, cpu_seconds=R.cpu, wall_seconds=time.time() - t0, pid=os.getpid())
    os.makedirs(UNITS, exist_ok=True)
    json.dump(rec, open(path + '.tmp', 'w'), default=float); os.replace(path + '.tmp', path)
    return rec


# ------------------------------------------------------------------------------------------------- row
def m1_verdict(prim_min, res):
    """Combine the tied benchmark points: minimum over them; changes = all sign-flipped, or no success anywhere,
    or |shift| > 0.3."""
    mins = [r['min_lM1'] for r in res if r['min_lM1'] is not None]
    new = min(mins) if mins else None
    lower = any(r['lower_edge'] and r['min_lM1'] == new for r in res) if new is not None else False
    sign = all(r['sign_flip'] for r in res)
    nos = new is None
    shift = None if new is None else round(new - prim_min, 6)
    reasons = []
    if sign:
        reasons.append('sign flips (eta_B < 0 at the primary minimum point)')
    if nos:
        reasons.append('no success up to the cap')
    if shift is not None and abs(shift) > SHIFT + 1e-9:
        reasons.append('minimum M1 moves by %+.3f dex' % shift)
    return dict(min_lM1=new, shift=shift, lower_edge=lower, sign_flip=sign, no_success=nos,
                changes=bool(reasons), reasons=reasons,
                per_point=[dict(ordering=r['ordering'], lr=r['lr'], min_lM1=r['min_lM1'], shift=r['shift'],
                                sign_flip=r['sign_flip'], no_success=r['no_success'],
                                eta_at_primary_min=r['eta_at_primary_min'], flags=r['flags']) for r in res])


def trh_verdict(base, tr):
    b = tr['best']
    if b is None:
        return dict(T_RH=None, shift=None, changes=True, reasons=['no T_RH (no success at the T_RH ratio)'],
                    pass_c32=False, flags=tr['flags'])
    sh = float(np.log10(b['T_RH'] / base))
    reasons = ['T_RH,min moves by %+.3f dex' % sh] if abs(sh) > SHIFT + 1e-9 else []
    return dict(T_RH=b['T_RH'], lM1=b['lM1'], z_RH=b['z_RH'], shift=sh, changes=bool(reasons), reasons=reasons,
                pass_c32=bool(b['T_RH'] <= MINI), flags=tr['flags'])


def row_record(rid, units):
    p3 = json.load(open(os.path.join(core4.P3OUT, rid + '.json')))
    U = {u['tag']: u for u in units}
    prim_min, bpts = bench_points(p3)
    mini = is_mini(p3)
    tp = trh_point(p3) if mini else None
    base = None
    if mini:
        bb = U['primary']['trh']['best']
        base = bb['T_RH'] if bb else None
    per = {}
    for tag, u in U.items():
        if tag == 'primary':
            continue
        e = dict(min_M1=m1_verdict(prim_min, u['min_M1']))
        if mini:
            e['T_RH'] = trh_verdict(base, u['trh'])
        per[tag] = e
    labels = {}

    def lab(name, tags, extra=None):
        tags = [t for t in tags if t in per]
        if not tags:
            labels[name] = dict(done=False, note=extra or 'not run')
            return
        ch = [t for t in tags if per[t]['min_M1']['changes']]
        cht = [t for t in tags if mini and per[t]['T_RH']['changes']]
        ms = [per[t]['min_M1']['shift'] for t in tags if per[t]['min_M1']['shift'] is not None]
        ts = [per[t]['T_RH']['shift'] for t in tags if mini and per[t]['T_RH']['shift'] is not None]
        labels[name] = dict(done=True, tags=tags, changes_split=bool(ch), changed_by_split=ch,
                            changes_mini=bool(cht) if mini else None, changed_by_mini=cht if mini else None,
                            max_abs_M1_shift=max(map(abs, ms)) if ms else None,
                            M1_shift_range=[min(ms), max(ms)] if ms else None,
                            T_RH_shift_range=[min(ts), max(ts)] if ts else None,
                            mini_pass_c32_all=all(per[t]['T_RH']['pass_c32'] for t in tags) if mini else None,
                            note=extra)
    fit_tags = ['fit:' + n for n in FIT_POINTS]
    lab('fit-dependent', fit_tags, None if has_fit(rid) else 'not done: paper-fit row (PLAN Section 7)')
    lab('treatment-dependent', ['thermal', 'boltzmann'],
        'Boltzmann: A5 patched 2BE2F/2BE3F (%s); Delta L = 1 scatterings: not available for MSSM rows '
        '(ULYSSES 3DMEsct is SM only; PLAN Section 7)' % core4.BE_FILE)
    lab('tan-beta-dependent', ['tb2', 'tb30'])
    lab('decoherence-dependent', ['deco03', 'deco3'])
    lab('washout-dependent', ['wash43', 'wash4'])
    robust_split = not any(v.get('changes_split') for v in labels.values() if v['done'])
    robust_mini = (robust_split and not any(v.get('changes_mini') for v in labels.values() if v['done'])) if mini else None
    return dict(row=rid, group=p3['group'], counted=p3['counted'], tanb=p3['tanb'],
                benchmark=dict(min_lM1=prim_min, points=bpts, T_RH_point=tp, T_RH_phase3=tp['T_RH'] if tp else None,
                               T_RH_baseline=base,
                               T_RH_baseline_dlog10_vs_phase3=float(np.log10(base / tp['T_RH'])) if (tp and base) else None),
                mini_split_survivor=mini, labels=labels, robust_split=robust_split, robust_mini_split=robust_mini,
                systematics=per,
                n_solves=sum(u['n_solves'] for u in units), cpu_seconds=sum(u['cpu_seconds'] for u in units),
                units=units)


def main():
    import multiprocessing as mp
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=2)
    ap.add_argument('--rows', default='')
    a = ap.parse_args()
    rr = rows()
    if a.rows:
        rr = a.rows.split(',')
    todo = [r for r in rr if not os.path.exists(os.path.join(core4.OUT, r + '.json'))]
    print('rows to do: %d of %d' % (len(todo), len(rr)), flush=True)
    need = {}
    units = []
    for r in todo:
        p3 = json.load(open(os.path.join(core4.P3OUT, r + '.json')))
        t = [k for k in SYST if k != 'primary']
        if has_fit(r):
            t += ['fit:' + n for n in FIT_POINTS]
        if is_mini(p3):
            t = ['primary'] + t
        need[r] = set(t)
        units += [(r, k) for k in t]
    done = {r: [] for r in todo}
    ctx = mp.get_context('fork')
    pool = ctx.Pool(a.workers, maxtasksperchild=10)
    pending = {}
    t_start = time.time()
    queue = list(units)
    while pending or queue:
        while queue and len(pending) < a.workers + 1:
            k = queue.pop(0)
            pending[k] = pool.apply_async(run_unit, k)
        time.sleep(1)
        for k in list(pending):
            if not pending[k].ready():
                continue
            rid, tag = k
            ar = pending.pop(k)
            try:
                u = ar.get()
            except Exception:
                print('UNIT FAILED %s %s\n%s' % (rid, tag, traceback.format_exc()), flush=True)
                continue
            done[rid].append(u)
            if set(x['tag'] for x in done[rid]) >= need[rid]:
                rec = row_record(rid, done[rid])
                p = os.path.join(core4.OUT, rid + '.json')
                json.dump(rec, open(p + '.tmp', 'w'), default=float); os.replace(p + '.tmp', p)
                L = rec['labels']
                print('%s done: robust split %s, mini %s; changed: %s  [%d solves, %.0f s cpu; elapsed %.0fs]' % (
                    rid, rec['robust_split'], rec['robust_mini_split'],
                    ', '.join('%s(%s)' % (n, ','.join(v['changed_by_split'] + (v['changed_by_mini'] or [])))
                              for n, v in L.items() if v['done'] and (v['changes_split'] or v.get('changes_mini'))) or '-',
                    rec['n_solves'], rec['cpu_seconds'], time.time() - t_start), flush=True)
    pool.close(); pool.join()
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
