"""Write results/phase2/SUMMARY.md from the per-row JSON files."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_phase2  # noqa: F401
import spec

OUT = run_phase2.OUT


def fmt_b(b):
    if b is None:
        return '-'
    lo, hi = b
    return '<= 1e8 (first success 10^%.2f)' % hi if lo is None else '[10^%.2f, 10^%.2f]' % (lo, hi)


def main():
    rows = spec.rows_to_run()
    lines, tot_cpu, tot_wall = [], 0.0, 0.0
    groups = {}
    problems = []
    missing = []
    for rid in rows:
        p = os.path.join(OUT, rid + '.json')
        if not os.path.exists(p):
            missing.append(rid); continue
        r = json.load(open(p))
        tot_cpu += r['cpu_seconds']; tot_wall += r['wall_seconds']
        ords = r['verdict']['orderings']
        o_txt, s_txt, b_txt, f_txt = [], [], [], []
        for o, v in sorted(ords.items()):
            o_txt.append(o)
            s_txt.append(('yes' if v['success'] else 'no') + ('' if v['success'] == v['success_coarse_pairs_only'] else ' (coarse-only: %s)' % ('yes' if v['success_coarse_pairs_only'] else 'no')))
            if v['success']:
                b_txt.append('%s at log ratio %+.3g' % (fmt_b(v['min_bracket_lM1']), v['at_ratio_lr']))
                f_txt += ['%s: %s' % (o, f) for f in v.get('edge_flags', [])]
            else:
                b_txt.append('-')
        nflag = [k for k, x in r['ratio_points'].items() if any('sign change' in f for f in x['flags'])]
        if nflag:
            f_txt.append('sign change in lowest bracket at ratio %s' % ', '.join(nflag))
        if r['n_failed_solves']:
            problems.append('%s: %d failed solves' % (rid, r['n_failed_solves']))
        g = r['group']
        cnt = groups.setdefault(g, dict(rows=0, succ=0, amb=0, amb_succ=0))
        if r['status'] == 'Convention-ambiguous':
            cnt['amb'] += 1; cnt['amb_succ'] += int(r['verdict']['success'])
        else:
            cnt['rows'] += 1; cnt['succ'] += int(r['verdict']['success'])
        solver = 'MSSM DME tb=%g' % r['tanb'] if r['susy'] else 'SM 2DME'
        lean = 'lean (%s)' % '; '.join(r['lean_reasons']) if r['lean_mode'] else ''
        ref = len(r['refinement']['refined_ratio_points']) if r['refinement'] else 0
        lines.append('| %s%s | %s | %s | %s | %s | %s | %s | %s | %d / %d | %d | %.0f |' % (
            rid, ' (conv.-ambiguous, not counted)' if r['status'] == 'Convention-ambiguous' else '', g, solver,
            '<br>'.join(o_txt), '<br>'.join(s_txt), '<br>'.join(b_txt), '<br>'.join(f_txt) or '', lean,
            r['n_solved'], r['n_points'], ref, r['cpu_seconds']))
    with open(os.path.join(OUT, 'SUMMARY.md'), 'w') as f:
        f.write('# Phase 2 summary: coarse grid at the benchmark (PLAN Section 6)\n\n')
        f.write('Runner `pipeline/phase2/run_phase2.py`; per-row results `results/phase2/<row>.json`; plan and projection '
                '`results/phase2/PLAN_RUN.md`. Success: eta_B >= 6.1e-10 (sign as admitted). Ordering success: two adjacent ratio '
                'points both succeed (PLAN Section 6). Bracket: (last failing, first succeeding) M1 in GeV, coarse 0.25 grid; '
                'phase 3 bisects inside it. No bisection, systematics or fit-region points in this phase.\n\n')
        f.write('*Results seen when written:* the phase-2 results themselves.\n\n')
        f.write('## Counts by group (rows succeeding in at least one ordering, coarse level)\n\n| Group | Rows run | Succeeding | Convention-ambiguous run (succeeding) |\n|---|---|---|---|\n')
        for g in ('G7', 'G1', 'G3', 'G5', 'G9', 'G8'):
            if g in groups:
                c = groups[g]
                f.write('| %s | %d | %d | %s |\n' % (g, c['rows'], c['succ'], '%d (%d)' % (c['amb'], c['amb_succ']) if c['amb'] else '-'))
        f.write('\nTotal compute: %.0f core-seconds (%.2f core-hours) of solver time; sum of row wall times %.0f s.\n\n' % (tot_cpu, tot_cpu / 3600, tot_wall))
        if missing:
            f.write('Rows not finished: %s\n\n' % ', '.join(missing))
        f.write('Problems: %s\n\n' % ('; '.join(problems) if problems else 'no failed solves, no NaN'))
        f.write('## Rows\n\nSolved / grid points: perturbative points solved / all grid points. Refined: ratio midpoints added. '
                'Seconds: solver CPU seconds for the row.\n\n')
        f.write('| Row | Group | Solver | Ordering(s) | Success? | Coarse min-M1 bracket (GeV) | Edge flags | Lean flag | Solved / grid | Refined | Seconds |\n|---|---|---|---|---|---|---|---|---|---|---|\n')
        f.write('\n'.join(lines) + '\n')
    print('written; missing:', missing)


if __name__ == '__main__':
    main()
