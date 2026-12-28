"""Write results/phase4/SUMMARY.md from results/phase4/R*.json (PLAN Section 7 labels)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_phase4 as P  # noqa: E402
import core4  # noqa: E402

OUT = core4.OUT
LABELS = ['fit-dependent', 'treatment-dependent', 'tan-beta-dependent', 'decoherence-dependent', 'washout-dependent']
SHORT = {'fit-dependent': 'fit', 'treatment-dependent': 'treatment', 'tan-beta-dependent': 'tan b',
         'decoherence-dependent': 'decoherence', 'washout-dependent': 'washout'}
TAGNAME = {'thermal': 'thermal start', 'boltzmann': 'Boltzmann 2BE', 'tb2': 'tan b = 2', 'tb30': 'tan b = 30',
           'deco03': 'decoherence x0.3', 'deco3': 'decoherence x3', 'wash43': 'washout 4/3', 'wash4': 'washout 4'}


def f(x, n=2):
    return '-' if x is None else ('%+.*f' % (n, x))


def m1cell(e):
    m = e['min_M1']
    if m['no_success']:
        s = 'no success'
    else:
        s = f(m['shift'])
        if m['lower_edge']:
            s += ' (<=1e8)'
    if m['sign_flip']:
        s += ' SIGN'
    if m['changes']:
        s = '**' + s + '**'
    return s


def tcell(e):
    t = e.get('T_RH')
    if t is None:
        return ''
    s = 'none' if t['T_RH'] is None else '%s (%.2g%s)' % (f(t['shift']), t['T_RH'], '' if t['pass_c32'] else ', >1.37e10')
    return '**' + s + '**' if t['changes'] else s


def main():
    rows = [r for r in P.rows() if os.path.exists(os.path.join(OUT, r + '.json'))]
    D = {r: json.load(open(os.path.join(OUT, r + '.json'))) for r in rows}
    missing = [r for r in P.rows() if r not in D]
    L = []
    A = L.append
    A('# Phase 4 summary: labels (PLAN Section 7)\n')
    A('Runner `pipeline/phase4/run_phase4.py`; per-row results `results/phase4/<row>.json`; method, A5 reproduction and '
      'projection `results/phase4/PLAN_RUN.md`. For each label setting the minimum M1 is re-bisected to 0.05 in log10 at '
      'the benchmark ordering and ratio (every tied point; minimum over them), starting from the phase-3 bracket; for '
      'the 21 mini-split survivors T_RH,min is re-searched at the phase-3 T_RH (ordering, ratio) to 0.05 in log10 M1 '
      '(shift relative to the same search with primary settings). **A label changes the verdict** if, under any of its '
      'settings, the sign flips (eta_B < 0 at the primary minimum point), there is no success up to the cap, or the '
      'minimum M1 (T_RH,min for the mini-split verdict) moves by more than 0.3 in log10. Labels do not change survivor '
      'status (Section 7).\n')
    A('*Results seen when written:* all phase-2, phase-3 and phase-4 results.\n')
    if missing:
        A('**Incomplete: rows not finished: %s**\n' % ', '.join(missing))
    counted = [r for r in rows if D[r]['counted'] == 'yes']
    mini = [r for r in counted if D[r]['mini_split_survivor']]
    rs = [r for r in counted if D[r]['robust_split']]
    rm = [r for r in mini if D[r]['robust_mini_split']]
    A('## Robust survivors per category (no label changes the verdict)\n')
    A('| Category | Survivors (phase 3) | Robust | Robust rows | Label-dependent rows (labels) |')
    A('|---|---|---|---|---|')

    def deps(r, key):
        return ', '.join(SHORT[n] for n in LABELS if D[r]['labels'][n]['done'] and D[r]['labels'][n].get(key))

    nonrob = [r for r in counted if r not in rs]
    A('| Split | %d | **%d** | %s | %s |' % (len(counted), len(rs), ', '.join(rs) or '-',
                                            '; '.join('%s (%s)' % (r, deps(r, 'changes_split')) for r in nonrob) or '-'))
    nonm = [r for r in mini if r not in rm]

    def depm(r):
        a = [SHORT[n] for n in LABELS if D[r]['labels'][n]['done'] and
             (D[r]['labels'][n].get('changes_split') or D[r]['labels'][n].get('changes_mini'))]
        return ', '.join(a)
    A('| Mini-split (c = 3.2) | %d | **%d** | %s | %s |' % (len(mini), len(rm), ', '.join(rm) or '-',
                                                          '; '.join('%s (%s)' % (r, depm(r)) for r in nonm) or '-'))
    A('')
    # per group
    groups = {}
    for r in counted:
        groups.setdefault(D[r]['group'], []).append(r)
    A('Per group (counted rows): ' + '; '.join('%s split %d/%d robust, mini-split %d/%d robust' % (
        g, sum(D[r]['robust_split'] for r in v), len(v),
        sum(bool(D[r]['robust_mini_split']) for r in v), sum(D[r]['mini_split_survivor'] for r in v))
        for g, v in groups.items()) + '.\n')
    # label counts
    A('**How often each label changes the verdict** (counted rows):\n')
    A('| Label | split verdict changed (of %d) | mini-split verdict changed (of %d) |' % (len(counted), len(mini)))
    A('|---|---|---|')
    for n in LABELS:
        a = [r for r in counted if D[r]['labels'][n]['done'] and D[r]['labels'][n]['changes_split']]
        b = [r for r in mini if D[r]['labels'][n]['done'] and
             (D[r]['labels'][n]['changes_split'] or D[r]['labels'][n].get('changes_mini'))]
        A('| %s | %d: %s | %d: %s |' % (n, len(a), ', '.join(a) or '-', len(b), ', '.join(b) or '-'))
    A('')
    still = [r for r in mini if all(D[r]['labels'][n].get('mini_pass_c32_all', True) for n in LABELS
                                    if D[r]['labels'][n]['done'])]
    bl = []
    for r in rows:
        for t, e in D[r]['systematics'].items():
            for q, v in (('min M1', e['min_M1']), ('T_RH,min', e.get('T_RH'))):
                if v and v.get('shift') is not None and abs(abs(v['shift']) - P.SHIFT) <= 0.03125 + 1e-9:
                    bl.append('%s %s %s %+.3f' % (r, t, q, v['shift']))
    A('Within one bisection step (0.031 dex) of the 0.3 rule (the verdict is as computed; listed for the write-up): '
      '%s.\n' % ('; '.join(bl) or 'none'))
    A('Information (not the rule): mini-split survivors whose T_RH,min stays <= 1.37e10 GeV under every label setting: '
      '%d: %s.\n' % (len(still), ', '.join(still) or '-'))
    A('Not available for every row: Delta L = 1 scatterings (ULYSSES 3DMEsct is SM only; PLAN Section 7). Fit label '
      'not done for R04 (paper-fit). Boltzmann cross-check: A5 patched 2BE2F/2BE3F, `/home/claude/a5new/susy/susy_uls.py`.\n')
    # per-row table
    A('## Per survivor: every label with its shift\n')
    A('Minimum-M1 shift in log10 (dex) relative to the phase-3 minimum; **bold** = changes the verdict; SIGN = eta_B < 0 '
      'at the primary minimum point. Fit: range of shifts over the 20 fit-region points, and the number of points that '
      'change the verdict. T_RH rows (mini-split survivors): shift of T_RH,min in dex relative to the baseline, and its '
      'value in GeV.\n')
    tags = ['thermal', 'boltzmann', 'tb2', 'tb30', 'deco03', 'deco3', 'wash43', 'wash4']
    A('| Row | Group | Bench min M1 (log10) at (ordering, log ratio) | Quantity | Fit (20 pts) | ' +
      ' | '.join(TAGNAME[t] for t in tags) + ' | Robust |')
    A('|---|---|---|---|---|' + '---|' * len(tags) + '---|')
    for r in rows:
        d = D[r]
        b = d['benchmark']
        pts = b['points']
        where = '; '.join(sorted(set('%s %g' % (p['ordering'], p['lr']) for p in pts)))
        if len(pts) > 2:
            where = '%s, %d tied ratios %g ... %g' % (pts[0]['ordering'], len(pts), min(p['lr'] for p in pts),
                                                     max(p['lr'] for p in pts)) if len(set(p['ordering'] for p in pts)) == 1 else where
        S = d['systematics']
        fl = d['labels']['fit-dependent']
        if fl['done']:
            ft = ['fit:' + n for n in core4.FIT_POINTS]
            nch = sum(S[t]['min_M1']['changes'] for t in ft)
            fs = '%s ... %s (%d change)' % (f(fl['M1_shift_range'][0]), f(fl['M1_shift_range'][1]), nch) \
                if fl['M1_shift_range'] else 'no success'
            if nch:
                fs = '**' + fs + '**'
        else:
            fs = 'n/a (paper-fit)'
        name = r + ('' if d['counted'] == 'yes' else ' (not counted)')
        A('| %s | %s | %.2f at %s | min M1 | %s | %s | %s |' % (
            name, d['group'], b['min_lM1'], where, fs, ' | '.join(m1cell(S[t]) for t in tags),
            'yes' if d['robust_split'] else 'no'))
        if d['mini_split_survivor']:
            tp = b['T_RH_point']
            if fl['done']:
                nch = sum(S[t]['T_RH']['changes'] for t in ft)
                rg = fl['T_RH_shift_range']
                ts = ('%s ... %s (%d change)' % (f(rg[0]), f(rg[1]), nch)) if rg else 'none'
                if nch:
                    ts = '**' + ts + '**'
            else:
                ts = 'n/a (paper-fit)'
            A('|  |  | T_RH,min %.3g GeV (baseline %.3g) at %s %g | T_RH,min | %s | %s | %s |' % (
                b['T_RH_phase3'], b['T_RH_baseline'] or float('nan'), tp['ordering'], tp['lr'], ts,
                ' | '.join(tcell(S[t]) for t in tags), 'yes' if d['robust_mini_split'] else 'no'))
    A('')
    A('Reasons, per row and label setting, are in each row JSON (`systematics.<tag>.min_M1.reasons`, '
      '`systematics.<tag>.T_RH.reasons`); every solve is in `results/phase4/cache/`.\n')
    # flags / problems
    A('## Compute and problems\n')
    ns = sum(D[r]['n_solves'] for r in rows); cpu = sum(D[r]['cpu_seconds'] for r in rows)
    A('Solves: %d; solver CPU %.0f s (%.2f core-hours), excluding the pre-run check and primary values read from '
      'phases 2-3.\n' % (ns, cpu, cpu / 3600))
    probs = []
    for r in rows:
        for t, e in D[r]['systematics'].items():
            for p in e['min_M1']['per_point']:
                for fl_ in p['flags']:
                    probs.append('%s %s log ratio %g: %s' % (r, t, p['lr'], fl_))
            if 'T_RH' in e:
                for fl_ in e['T_RH']['flags']:
                    probs.append('%s %s T_RH: %s' % (r, t, fl_))
        bd = D[r]['benchmark'].get('T_RH_baseline_dlog10_vs_phase3')
        if bd is not None and abs(bd) > 0.005:
            probs.append('%s: T_RH baseline differs from phase 3 by %+.3f dex (finer M1 search at the same ratio)' % (r, bd))
    A('Flags: ' + ('none' if not probs else '%d' % len(probs)) + '\n')
    for p in probs:
        A('- ' + p)
    open(os.path.join(OUT, 'SUMMARY.md'), 'w').write('\n'.join(L) + '\n')
    print('wrote SUMMARY.md: %d rows (%d missing); robust split %d/%d, mini %d/%d' % (
        len(rows), len(missing), len(rs), len(counted), len(rm), len(mini)))


if __name__ == '__main__':
    main()
