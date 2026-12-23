"""Write results/phase3/SUMMARY.md from results/phase3/R*.json (and the phase-2 records for lean rows)."""
import json
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core
from core import spec, np
import run_phase3 as P3

OUT = core.OUT
GORDER = ['G7', 'G1', 'G3', 'G5', 'G9', 'G8']


def e(x):
    return '%.2e' % x


def lg(x):
    return '10^%.2f' % np.log10(x)


def main():
    rows, lean, failed = P3.phase3_rows()
    recs = {r: json.load(open(os.path.join(OUT, r + '.json'))) for r in rows if os.path.exists(os.path.join(OUT, r + '.json'))}
    missing = [r for r in rows if r not in recs]
    p2 = {r: json.load(open(os.path.join(core.P2OUT, r + '.json'))) for r in spec.ORDER}
    L = []
    w = L.append
    w('# Phase 3 summary: minimum M1 (bisection) and T_RH,min (PLAN Sections 6, 7)\n')
    w('Runner `pipeline/phase3/run_phase3.py`; per-row results `results/phase3/<row>.json`; method, A5 reproduction and '
      'projection `results/phase3/PLAN_RUN.md`. Rulings (a)-(e) of `referee/phase2_check.md` applied: the merged grid '
      'decides and the coarse-only verdict is a label; minima at ratio-grid edges are values with a flag; perturbativity '
      'on |Y|/sin beta. Success: eta_B >= 6.1e-10. Minimum M1 is the first succeeding M1 after bisection to <= 0.05 in '
      'log10 (bracket = last failing, first succeeding). T_RH,min: A5 note Section 5.2 method (instant reheating, '
      'zero initial abundances at z_RH = M1/T_RH), minimised over M1, ratio and ordering. **Instant reheating makes '
      'T_RH,min an upper estimate.** Mini-split passes if T_RH,min <= 1.37e10 GeV (c = 3.2); c = 2.3 (1.9e10) and c = 4.5 '
      '(1.0e10) are labels. Split = the leptogenesis verdict. The 1-2 PeV gravitino range between the categories is '
      'ambiguous (A5 edges) and is not a category.\n')
    w('*Results seen when written:* all phase-2 and phase-3 results.\n')
    if missing:
        w('**Rows not finished when written:** %s\n' % ', '.join(missing))
    # ------------------------------------------------------------ survivors
    w('## Provisional survivors (Section 7; before phase-4 labels)\n')
    w('A survivor is admitted, passes the absolute fit cut and the JUNO primary cut (i.e. not in lean mode for those '
      'reasons), is not zero at tree level, succeeds at its benchmark, and (supersymmetric) passes the category. '
      'Low-predictivity rows stop after phase 2 and are not counted; convention-ambiguous rows (R59a, R59b) are never '
      'counted. All rows here are supersymmetric two-heavy-neutrino rows.\n')
    surv = {}
    for r, d in recs.items():
        if d['status'] == 'Convention-ambiguous':
            continue
        g = d['group']
        s = surv.setdefault(g, dict(split=[], mini=[], c23=[], c45=[], tb2=[]))
        if d['split']['pass_']:
            s['split'].append(r)
        if d['mini_split']['pass_c32']:
            s['mini'].append(r)
        if d['mini_split']['pass_c23']:
            s['c23'].append(r)
        if d['mini_split']['pass_c45']:
            s['c45'].append(r)
        if d['mini_split']['pass_c32_at_tanb2']:
            s['tb2'].append(r)
    w('| Group | Split survivors | Mini-split survivors (c = 3.2, <= 1.37e10) | label: c = 2.3 (<= 1.9e10) | label: c = 4.5 (<= 1.0e10) | label: c = 3.2 at tan b = 2 |')
    w('|---|---|---|---|---|---|')
    tot = dict(split=0, mini=0, c23=0, c45=0, tb2=0)
    for g in GORDER:
        s = surv.get(g, dict(split=[], mini=[], c23=[], c45=[], tb2=[]))
        for k in tot:
            tot[k] += len(s[k])
        w('| %s | %d: %s | %d: %s | %d: %s | %d: %s | %d: %s |' % (g, *[x for k in ('split', 'mini', 'c23', 'c45', 'tb2')
                                                               for x in (len(s[k]), ', '.join(s[k]) or '-')]))
    w('| **Total** | **%d** | **%d** | %d | %d | %d |\n' % (tot['split'], tot['mini'], tot['c23'], tot['c45'], tot['tb2']))
    near = [(r, d['T_RH_min']['GeV']) for r, d in recs.items() if d['mini_split']['within_resolution_of']]
    if near:
        w('Within 0.05 dex (the resolution) of a threshold: %s.\n' % ', '.join('%s (%s GeV; threshold %s)' % (
            r, e(t), ', '.join(e(x) for x in recs[r]['mini_split']['within_resolution_of'])) for r, t in near))
    # robustness note (referee ruling (d) style): T_RH,min without ratio points next to the excluded window
    rob = []
    for r in [r for r in spec.ORDER if r in recs]:
        d = recs[r]
        if d['status'] == 'Convention-ambiguous' or not d['mini_split']['pass_c32']:
            continue
        best = min([p['T_RH'] for u in d['units'] for p in u['trh']['points']
                    if p.get('T_RH') and p['lr'] in u['merged_members'] and abs(p['lr']) > 0.375 + 1e-9] or [np.inf])
        o = d['T_RH_min']['ordering']
        lr = d['orderings'][o]['T_RH_min']['lr']
        rob.append((r, d['T_RH_min']['GeV'], lr, best))
    nw = [x for x in rob if abs(x[2]) <= 0.375 + 1e-9]
    lost = [x for x in rob if x[3] > P3.MINI]
    w('**Next to the excluded window (label, as referee ruling (d)).** %d of the %d counted mini-split passes reach '
      'T_RH,min at |log ratio| <= 0.375 (x = 1.78-2.4 or its inverse, not resonant): %s. Using only ratio points with '
      '|log ratio| > 0.375, %d of %d still pass; %s would fail (%s). This is a label, not a rule; the pre-registered '
      'scan includes these ratio points. (Values without those points come from the same T_RH search, whose pruning was '
      'set by the overall best, so they are upper estimates.)\n' % (
          len(nw), len(rob), ', '.join('%s (%g)' % (x[0], x[2]) for x in nw), len(rob) - len(lost), len(rob),
          ', '.join(x[0] for x in lost) or 'none', ', '.join('%s %s' % (x[0], e(x[3])) for x in lost)))
    w('Not survivors in any category:\n')
    for r in lean:
        reasons = p2[r]['lean_reasons']
        w('- %s (%s): lean mode (%s), stops after phase 2; phase-2 verdict %s.%s' % (
            r, spec.GROUP[r], ', '.join(reasons), 'success' if p2[r]['verdict']['success'] else 'fail',
            ' Low predictivity: reported, not counted as a test of the framework.' if 'low predictivity' in reasons else ''))
    for r in failed:
        w('- %s: failed phase 2.' % r)
    w('- R59a, R59b: convention-ambiguous, run and reported, never counted (R59a duplicates R58 after its re-fit).\n')
    # ------------------------------------------------------------ table
    w('## Rows\n')
    w('Per ordering. Min M1: first success after bisection, bracket [last failing, first succeeding] in log10 GeV, the '
      'log ratio(s) where it is reached. T_RH,min: at the row tan beta (in GeV; at M1, log ratio, z_RH), then at tan beta = 2 '
      '(label). Row verdicts use the minimum over orderings.\n')
    w('| Row | Group | tan b | Ordering | Min M1 (GeV) [bracket] at log ratio | Flags / labels | T_RH,min (tan b row) at M1, ratio, z_RH | T_RH,min tan b = 2 | Mini-split c=3.2 (c=2.3 / c=4.5) | Split |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    order = [r for r in spec.ORDER if r in recs]
    for r in order:
        d = recs[r]
        name = r + (' (conv.-ambiguous, not counted)' if d['status'] == 'Convention-ambiguous' else '')
        first = True
        for o, od in sorted(d['orderings'].items()):
            m = od['min_M1']
            def keep(f):   # a ratio-grid edge at |log ratio| <= 0.375 is the excluded-window neighbour, flagged separately
                import re
                mm = re.search(r'ratio-grid edge \(log ratio ([-+0-9.e]+)\)', f)
                return not (mm and abs(float(mm.group(1))) <= 0.375)
            fl = [f for f in dict.fromkeys(m['flags']) if keep(f)]
            if od['min_M1_depends_on_refinement']:
                mc = od['min_M1_coarse_only']
                fl.append('coarse-only grid: %s' % (mc['report'] if mc else 'no success'))
            fl += [f for f in od['T_RH_flags'] if keep(f)]
            t = od['T_RH_min']; t2 = od['T_RH_min_tanb2']
            tc = od.get('T_RH_min_coarse_only')
            if t and tc and abs(tc['T_RH'] - t['T_RH']) > 1e-6 * t['T_RH']:
                fl.append('T_RH,min on coarse-only pairs %s' % e(tc['T_RH']))
            ms = d['mini_split']
            verdict = '' if not first else '%s (%s / %s)' % ('**pass**' if ms['pass_c32'] else 'fail',
                                                              'pass' if ms['pass_c23'] else 'fail', 'pass' if ms['pass_c45'] else 'fail')
            w('| %s | %s | %g | %s | %s [%.3f, %.3f] at %s | %s | %s | %s | %s | %s |' % (
                name if first else '', d['group'] if first else '', d['tanb'], o, m['report'],
                m['bracket_lM1'][0] if m['bracket_lM1'][0] is not None else float('nan'), m['bracket_lM1'][1],
                ', '.join('%g' % x for x in m['at_ratio_lr']), '; '.join(fl) or '',
                '%s at %s, %+g, %.2f' % (e(t['T_RH']), lg(10 ** t['lM1']), t['lr'], t['z_RH']) if t else '-',
                '%s at %s, %+g' % (e(t2['T_RH']), lg(10 ** t2['lM1']), t2['lr']) if t2 else '-',
                verdict, ('pass' if d['split']['pass_'] else 'fail') if first else ''))
            first = False
        # non-run orderings
        for o, v in d['phase2_verdict'].items():
            if not v['success']:
                w('|  |  |  | %s | fails (phase 2)%s |  |  |  |  |  |' % (o, '; coarse-only label: succeeds' if v['coarse_only'] else ''))
    # ------------------------------------------------------------ cost / problems
    cpu = sum(d['cpu_seconds'] for d in recs.values())
    ns = sum(d['n_solves'] for d in recs.values())
    w('\n## Compute and problems\n')
    w('Solves: %d; solver CPU %.0f s (%.2f core-hours), excluding the A5 reproduction.\n' % (ns, cpu, cpu / 3600))
    fails = []
    for r, d in recs.items():
        for u in d['units']:
            for p in u['trh']['points'] + u['trh_tanb2']['points']:
                if p.get('note') and ('failed' in p['note'] or 'up to z_RH' in p['note']):
                    fails.append('%s %s %s' % (r, u['ordering'], p['note']))
            for b in u['bisection'].values():
                for f in b['flags']:
                    if 'failed' in f or 'non-perturbative' in f:
                        fails.append('%s %s %s' % (r, u['ordering'], f))
    w('Problems: %s\n' % ('; '.join(fails) if fails else 'no failed solves, no non-perturbative bisection points'))
    open(os.path.join(OUT, 'SUMMARY.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]))


if __name__ == '__main__':
    main()
