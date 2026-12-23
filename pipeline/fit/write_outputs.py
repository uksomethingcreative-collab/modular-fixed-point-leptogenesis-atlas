"""Merge /tmp/fitter/rows/*.json into models/fit.json and write models/FIT.md (PLAN Section 3 with A8)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rowmodels import REG, REPO  # noqa: E402
from nufit import NuFIT, JUNO_PRIMARY, JUNO_SECONDARY, KEYS  # noqa: E402

NF = NuFIT()
ROWS = '/tmp/fitter/rows'
rows = {}
for rid in REG['rows']:
    p = os.path.join(ROWS, rid + '.json')
    if not os.path.exists(p):
        raise SystemExit('missing ' + rid)
    rows[rid] = json.load(open(p))

LABEL = dict(T13='sin2t13', T23='sin2t23', DCP='delta', DMS='Dm21', DMA='Dm3l', T12='sin2t12')
meta = dict(nufit='NuFIT 7.0 (arXiv:2612.27390), papers/nufit/v70/v70.release-TByes-{NO,IO}.txt.xz, 1D projections',
            offset_IO_minus_NO=NF.offset, ranges_3sigma=NF.ranges, juno_primary=JUNO_PRIMARY,
            juno_secondary=JUNO_SECONDARY, seed_base=20261223,
            scripts='pipeline/fit/{nufit,rowmodels,fit,run_rows,write_outputs}.py')
json.dump(dict(meta=meta, rows=rows), open(os.path.join(REPO, 'models', 'fit.json'), 'w'), indent=1)


def f3(x):
    return '%.4f' % x


L = []
A = L.append
A('# Fit stage: goodness of fit, fit regions and JUNO cuts (PLAN Section 3, amendments A8 and A9)\n')
A('Written by the fitter, 22 December 2026, with `pipeline/fit/` (`nufit.py`, `rowmodels.py`, `fit.py`, `run_rows.py`, '
  '`write_outputs.py`). Machine-readable copy, with every row\'s benchmark parameters and Yhat, its four extreme points '
  'and its 16 Latin-hypercube points: `models/fit.json`. No leptogenesis was run and no gate leptogenesis number was '
  'read.\n')
A('*Results seen when written:* the registry (admission, pre-screen), the rulings, PLAN amendments A1-A9, and the provisional NuFIT 7.0 fit stage that A9 replaces; no '
  'leptogenesis result of any atlas model.\n')
A('## Data\n')
A('- **NuFIT 7.0** (arXiv:2612.27390, A8), tables `papers/nufit/v70/v70.release-TByes-{NO,IO}.txt.xz` (with tabulated '
  'SK atmospheric data, the default). The 1D projections T13, T23, DCP, DMS (log10 Δm²₂₁/eV²) and DMA (Δm²₃₁ for NO, '
  'Δm²₃₂ for IO, 10⁻³ eV²) are used, interpolated with monotone cubics. Hashes in `papers/MANIFEST.md` (checked).')
A('- **JUNO in NuFIT 7.0:** the JUNO 207.2-day spectrum (156 data points) is in the global fit (paper Sec. 1, Sec. 3, '
  'App. A), both in the "12" sector and, through RMBL+J, in Δm²₃ℓ and the mass-ordering preference. So the Δm²₂₁ and '
  'Δm²₃ℓ profiles and the NO-IO offset used here contain JUNO data. The 7.0 θ₁₂ profile (which also contains it) is not '
  'used.')
A('- **NuFIT 6.0 sin²θ₁₂ profile (A9):** `papers/nufit/v60/v60.release-TByes-{NO,IO}.txt.xz`, section "T12 projection" '
  '(solar plus KamLAND, before JUNO), for the point\'s ordering, minus that profile\'s own minimum (the 6.0 IO profile '
  'carries the 6.0 IO−NO offset, %.3f). Hashes re-checked against `papers/MANIFEST.md`.' % NF.t12_60_min['IO'])
A('- **NO-IO offset:** Δχ²(IO−NO) = %.3f, the common minimum of all IO 1D profiles in the TByes-IO table; the paper '
  'quotes 14.2 (abstract; Table 2, "with ATM-tables"). For IO points the offset is removed from each of the five '
  'NuFIT 7.0 profiles and added once; the 6.0 θ₁₂ term carries no offset.' % NF.offset)
A('- **χ²** = sum of six 1D profiles: NuFIT 7.0 sin²θ₁₃, sin²θ₂₃, δ, Δm²₂₁, Δm²₃ℓ, and NuFIT 6.0 sin²θ₁₂ (A9). An '
  'approximation to the full fit, PLAN Section 3.\n')
A('3σ ranges (Δχ² ≤ 9 from each ordering\'s own minimum), from the profiles. The five 7.0 ranges agree with the 7.0 '
  'paper\'s Table 2 ("with ATM-tables") to its printed digits; the 6.0 sin²θ₁₂ range agrees with NuFIT 6.0 '
  '(0.275 → 0.345). The NuFIT 7.0 sin²θ₁₂ range (with JUNO) is shown for information only:\n')
A('| Ordering | sin²θ₁₃ | sin²θ₂₃ | δ (°) | Δm²₂₁ (10⁻⁵ eV²) | Δm²₃ℓ (10⁻³ eV²) | sin²θ₁₂ (NuFIT 6.0, in χ² and cut) | sin²θ₁₂ (NuFIT 7.0, not used) |')
A('|---|---|---|---|---|---|---|---|')
for o in ('NO', 'IO'):
    r = NF.ranges[o]
    dp = r['DCP']['pieces']
    dtxt = ' ∪ '.join('[%.1f, %.1f]' % (a % 360 if a < 0 else a, b % 360 if b < 0 else b) for a, b in
                      sorted(dp, key=lambda t: t[0] % 360)) if o == 'IO' else '[%.1f, 360) ∪ [0, %.1f]' % (dp[1][0], dp[0][1])
    A('| %s | %.5f → %.5f | %.4f → %.4f | %s | %.3f → %.3f | %.4f → %.4f | %.4f → %.4f | %.4f → %.4f |' % (
        o, r['T13']['lo'], r['T13']['hi'], r['T23']['lo'], r['T23']['hi'], dtxt, 10 ** r['DMS']['lo'] * 1e5,
        10 ** r['DMS']['hi'] * 1e5, r['DMA']['lo'], r['DMA']['hi'], r['T12']['lo'], r['T12']['hi'],
        NF.ranges70_t12[o]['lo'], NF.ranges70_t12[o]['hi']))
A('')
A('## Method (PLAN Section 3)\n')
A('- **Re-minimisation** over each row\'s own light-neutrino fit parameters (its lead case\'s printed inputs; free '
  'heavy ratios do not enter), under the row\'s admitted convention element, from the admitted benchmark (Nelder-Mead, '
  'Powell, Nelder-Mead, then 8 seeded perturbed restarts; a local minimisation from the paper\'s point, as the plan '
  'says). Benchmark = paper point if χ²(paper) − χ²_min ≤ 9, else our minimum ("re-fitted").')
A('- **Absolute fit cut** at our best fit: each of the six observables (the five 7.0 ones and, A9, sin²θ₁₂ from 6.0) '
  'inside its 3σ range above.')
A('- **Fit region** Δχ² ≤ 9 from the row\'s own minimum. The extremes of sin²θ₁₂ and δ, and of each parameter (the '
  'bounding box), by constrained optimisation (SLSQP with 9 − Δχ² ≥ 0 from several starts, then a penalised '
  'Nelder-Mead polish; best feasible point kept). δ is unwrapped around its value at the minimum; its range is printed '
  'as [from, to] going upward through the region. Periodic parameters (eta, period 2; the angles θ, α₁, α₂, period 360°) '
  'are treated as periodic: the χ² wraps them, and the region is searched within one period centred on the minimum; a '
  'region that fills the whole period is reported as "full period". Other bounds: positive scales ×/÷ 1000, couplings '
  '± max(20|y|, 10). A box edge on a non-periodic bound is flagged.')
A('- **16 Latin-hypercube points** per row: `scipy.stats.qmc.LatinHypercube(d, seed=numpy.random.default_rng(20261223 + '
  'i))`, batches of 64 over the bounding box scanned in order, the first 16 with Δχ² ≤ 9 kept. The sin²θ₁₂ and δ '
  'extremes were then re-optimised from the kept points as extra starts.')
A('- **JUNO primary:** pass if [min, max] sin²θ₁₂ over the region overlaps 0.3092 ± 3 × 0.0087 = [0.2831, 0.3353]. '
  '**Secondary:** 0.3036 ± 3 × 0.0064 = [0.2844, 0.3228]. Pulls: at the benchmark, and of the region interval (0 if it '
  'contains the central value). "Differs" marks rows whose pass status differs between the two.')
A('- **Lean mode** (PLAN Section 10): fails the fit cut, fails the JUNO primary cut, or low predictivity.')
A('- **Paper-fit rows** (R04, R07, R08): the paper\'s quoted low-scale predictions, one point (no re-fit, region or '
  'LHS points).\n')
A('### Readings made by the fitter (for the coordinator)\n')
A('1. **Census index for the seed.** `CENSUS.md` lists papers, not cases. Index i = 0-based position of the row\'s lead '
  'case among all 93 registry cases, ordered by the paper order of `CENSUS.md` Section 1 (arXiv-id order), then '
  'registry order within a paper. R59a and R59b share one case and so one seed.')
A('2. **1812.05620 (R64):** the admission builder normalises m_ν to the paper\'s Δm²₃₁, so the overall size of '
  '(y, y₁, y₂, y₃) is an exact flat direction of the χ² (checked: unchanged under y_i → λ y_i). y is held at the paper\'s '
  '−1.28 and the overall scale is a fit parameter (`scale`, 1 at the paper\'s point): four free parameters (y₁, y₂, y₃, '
  'scale), matching the registry\'s count. The registry\'s low-predictivity flag is kept as it is.')
A('3. **R59b** (I10, P132 conj U_l*): `registry.json` stores only the first class\'s R5 benchmark; the second class\'s was '
  'recomputed with the registrar\'s own `_r5_benchmark` and reproduces the stored R59b Yhat exactly.')
A('4. **G2 region rows (R09, R10):** the TM1 parametrisation of `atlas.g2_g3` (θ_R, α₁, α₂, Δm²₂₁, Δm²₃₁), normal '
  'ordering only (the sum-rule solver is written for NO), from the registry\'s representative point. Both rows are zero '
  'at tree level.')
A('5. **R08 (2103.02633, paper-fit):** the paper quotes no low-scale splittings; its printed fit inputs Δm²₂₁ = 7.073, '
  'Δm²₃₁ = 2.506 (Eqs. 40-41) are used. R07: Δm² from the quoted m₂, m₃ with m₁ = 0.')
A('6. **R09, R10 have no paper best fit** (region-validated papers): their "paper point" is the registry\'s '
  'representative point (a reproducer choice), and the re-fit rule is applied to it in the same way.')
A('7. **Region extremes, robustness steps.** A first pass with local optimisers only showed that, for the 4- and '
  '5-parameter rows, region points existed outside the optimised box (for 2107.04042 IO, a separate branch reaching '
  'sin²θ₁₂ = 0.66). The final run therefore adds, for every target (each parameter\'s min and max, and the sin²θ₁₂ and '
  'δ extremes): a seeded differential-evolution search over the optimiser bounds with the constraint Δχ² ≤ 9, polished '
  'by the local constrained optimiser; cross-starts (every target re-optimised from every extreme point found); and '
  'seeded probe points used as extra starts until none lies beyond the extremes. These steps are optimisation, as the '
  'plan requires; they only supply better starting points. A disconnected region can still in principle hide a branch.')
A('8. Every start point was checked to reproduce the registry Yhat (m_ν agrees to machine precision for all 65 rows).\n')

# ----------------------------------------------------------------------------------------------- table
A('## Results\n')
A('χ²(paper) is at the admitted benchmark; Δ = χ²(paper) − χ²_min. Fit cut: failing observables listed. Pull P / S = '
  'against the primary (0.3092 ± 0.0087) / secondary (0.3036 ± 0.0064) value, at the benchmark; "reg" = of the region '
  'interval. Run: whether the row goes to leptogenesis at all (registry; zero-at-tree-level rows do not).\n')
A('| Row | Lead case | χ²_min | χ²(paper) (Δ) | Re-fitted | Fit cut | sin²θ₁₂ bench | sin²θ₁₂ range | δ range (°) | JUNO prim. | JUNO sec. | Pull P bench / reg | Pull S bench / reg | Differs | LP | Lean mode | LHS kept / drawn | Run |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
n = dict(cut=0, prim=0, sec=0, both=0, refit=[], lean=[], differs=[], edge=[])
for rid, r in rows.items():
    reg = REG['rows'][rid]
    if r['kind'] == 'paper-fit':
        cp = '— (paper-fit)'
        rng = '%s (point)' % f3(r['s12_range'][0])
        dr = '%.1f (point)' % r['delta_range'][0]
        lhs = '—'
    else:
        cp = '%.2f (%.2f)' % (r['chi2_paper'], r['dchi2_paper'])
        rng = '[%s, %s]' % (f3(r['s12_range'][0]), f3(r['s12_range'][1]))
        dr = 'full circle' if r['delta_full_circle'] else '[%.1f, %.1f]' % tuple(r['delta_range'])
        lhs = '%d / %d' % (len(r['lhs']), r['lhs_drawn'])
        if any(r['bbox_at_bound']):
            n['edge'].append(rid)
    fails = [LABEL[k] for k, v in r['fit_cut_detail'].items() if not v]
    cut = 'pass' if r['fit_cut'] else 'FAIL (%s)' % ', '.join(fails)
    j = r['juno']
    run = 'yes' if reg['run'] else ('if ambiguous' if reg.get('run_if_ambiguous') else 'no (%s)' % reg['prescreen'])
    sb = r['best']['s12'] if r['kind'] == 'paper-fit' else r['benchmark']['s12']
    A('| %s | %s | %.2f | %s | %s | %s | %s | %s | %s | %s | %s | %+.2f / %+.2f | %+.2f / %+.2f | %s | %s | %s | %s | %s |' % (
        rid, r['lead'], r['chi2_min'], cp, 'yes' if r['refitted'] else 'no', cut, f3(sb), rng, dr,
        'pass' if j['primary']['pass_'] else 'FAIL', 'pass' if j['secondary']['pass_'] else 'FAIL',
        j['primary']['pull_bench'], j['primary']['pull_region'], j['secondary']['pull_bench'],
        j['secondary']['pull_region'], 'yes' if j['status_differs'] else '', 'yes' if r['low_predictivity'] else 'no',
        ('yes (%s)' % ', '.join(r['lean_reasons'])) if r['lean_mode'] else 'no', lhs, run))
    n['cut'] += r['fit_cut']; n['prim'] += j['primary']['pass_']; n['sec'] += j['secondary']['pass_']
    n['both'] += r['fit_cut'] and j['primary']['pass_']
    if r['refitted']:
        n['refit'].append(rid)
    if r['lean_mode']:
        n['lean'].append(rid)
    if j['status_differs']:
        n['differs'].append(rid)
A('')
N = len(rows)
torun = [k for k in rows if REG['rows'][k]['run']]
A('## Counts\n')
A('Of %d rows (63 admitted + 2 convention-ambiguous): fit cut passed %d; JUNO primary passed %d; JUNO secondary passed '
  '%d; both fit cut and JUNO primary %d.' % (N, n['cut'], n['prim'], n['sec'], n['both']))
A('Of the %d rows to run (admitted, not zero at tree level): fit cut %d, JUNO primary %d, both %d; not in lean mode %d.' % (
    len(torun), sum(rows[k]['fit_cut'] for k in torun), sum(rows[k]['juno']['primary']['pass_'] for k in torun),
    sum(rows[k]['fit_cut'] and rows[k]['juno']['primary']['pass_'] for k in torun),
    sum(not rows[k]['lean_mode'] for k in torun)))
A('')
A('- Re-fitted (paper point more than Δχ² = 9 from our minimum): %s.' % (', '.join(n['refit']) or 'none'))
A('- Lean mode: %s.' % (', '.join('%s (%s)' % (k, ', '.join(rows[k]['lean_reasons'])) for k in n['lean']) or 'none'))
A('- JUNO status differs between primary and secondary: %s.' % (', '.join(n['differs']) or 'none'))
A('- Bounding-box edge on a non-periodic optimiser bound: %s.' % (', '.join(n['edge']) or 'none'))
fp = ['%s (%s)' % (k, ', '.join(nm for nm, f in zip(r['param_names'], r['full_period']) if f)) for k, r in rows.items()
      if r['kind'] == 'fitted' and any(r.get('full_period', []))]
A('- Fit region filling the full period of a periodic parameter: %s.' % (', '.join(fp) or 'none'))
mixed = []
for k, r in rows.items():
    if r['kind'] != 'fitted':
        continue
    pts = list(r['extreme_points'].values()) + r['lhs']
    other = sum(p['order'] != r['benchmark']['order'] for p in pts)
    if other:
        mixed.append('%s (%d of %d extreme/LHS points)' % (k, other, len(pts)))
A('- Fit region reaching the other mass ordering (χ² evaluated with that ordering\'s profiles and offset): %s.' % (', '.join(mixed) or 'none'))
unres = [k for k, r in rows.items() if r.get('refine_log') and r['refine_log'][-1][2] > 0]
A('- Refinement ended with probe points still beyond the optimised extremes (extremes may be underestimated): %s.' % (', '.join(unres) or 'none'))
short = [k for k, r in rows.items() if r['lhs'] is not None and len(r['lhs']) < 16]
A('- Region too thin for the plan\'s Latin-hypercube rejection draw (fewer than 16 points in 75 minutes of drawing; '
  'kept / drawn): %s.' % (', '.join('%s (%d / %d)' % (k, len(rows[k]['lhs']), rows[k]['lhs_drawn']) for k in short) or 'none'))
A('')
A('## θ₁₂ after A9\n')
T12 = {o: (NF.ranges[o]['T12']['lo'], NF.ranges[o]['T12']['hi']) for o in ('NO', 'IO')}
bad_min, wide = [], []
for k, r in rows.items():
    o = r['best']['order'] if r['kind'] == 'paper-fit' else r['our_min']['order']
    s0 = r['best']['s12'] if r['kind'] == 'paper-fit' else r['our_min']['s12']
    if not T12[o][0] <= s0 <= T12[o][1]:
        bad_min.append('%s (%.3f)' % (k, s0))
    if r['s12_range'][1] - r['s12_range'][0] > 0.05:
        wide.append('%s [%.3f, %.3f]' % (k, r['s12_range'][0], r['s12_range'][1]))
A('- Best fit outside the NuFIT 6.0 sin²θ₁₂ 3σ range (these fail the fit cut on sin2t12): %s.' % (', '.join(bad_min) or 'none'))
A('- Fit-region sin²θ₁₂ interval wider than 0.05: %s.' % (', '.join(wide) or 'none'))
A('')

# ------------------------------------------------------------------------------------------ changes after the referee
A9R = '/tmp/fitter/fit_a9.json'
DC = [json.load(open(p)) for p in ('/tmp/fitter/delta_check.json', '/tmp/fitter/dc_a.json', '/tmp/fitter/dc_b.json')
      if os.path.exists(p)]
dcall = {}
for d in DC:
    dcall.update(d)
if os.path.exists(A9R):
    Q = json.load(open(A9R))['rows']
    A('## Changes after the fit-stage referee (`referee/fit_stage_check.md` and the coordinator\'s ruling)\n')
    A('1. **Ordering restriction** (ruling on R13): every row is minimised, and its region taken, over points of its own '
      'mass ordering only (the ordering of its admitted benchmark). Only R13 had points of the other ordering; R13 was '
      're-run in full.')
    A('2. **Branch-aware δ search:** δ is treated as periodic. For every target on a 5° grid round the circle, χ² + '
      '100 (δ − t)² is minimised from the nearest known region point and from the previous target\'s solution. The '
      'covering arc of all region points found sets the δ reference, and the δ extremes are then re-optimised from the '
      'points near both ends. This is now part of `fit.py`. It was run as a check on every fitted row, started from its '
      'stored region points (`delta_check.py`). Rows whose arc reached more than 0.5° beyond the stored range were re-run '
      'in full with the same seeds.\n')
    wid = sorted(k for k, v in dcall.items() if v['widened'])
    A('δ check: %d rows scanned; widened: %s.\n' % (len(dcall), ', '.join(wid) or 'none'))
    A('| Row | δ range before | δ range now | χ²_min before → now | re-fitted before → now | LHS points redrawn |')
    A('|---|---|---|---|---|---|')
    for k, r in rows.items():
        q = Q[k]
        if r['kind'] != 'fitted':
            continue
        if abs(q['chi2_min'] - r['chi2_min']) > 1e-9 or q['delta_range'] != r['delta_range'] or q['lhs'] != r['lhs']:
            A('| %s | [%.1f, %.1f] | [%.1f, %.1f] | %.2f → %.2f | %s → %s | %s |' % (
                k, q['delta_range'][0], q['delta_range'][1], r['delta_range'][0], r['delta_range'][1], q['chi2_min'],
                r['chi2_min'], 'yes' if q['refitted'] else 'no', 'yes' if r['refitted'] else 'no',
                'yes' if q['lhs'] != r['lhs'] else 'no'))
    A('')

# ------------------------------------------------------------------------------------------ changes from provisional
PROV = '/tmp/fitter/fit_provisional.json'
if os.path.exists(PROV):
    P = json.load(open(PROV))['rows']
    A('## Changes from the provisional NuFIT 7.0 run (before A9)\n')
    A('The provisional run (`models/FIT.md` in the commit before A9) used the five NuFIT 7.0 profiles only. Besides adding '
      'the NuFIT 6.0 θ₁₂ term and the sixth fit-cut observable, this run changed the technical handling: periodic '
      'parameters wrap (one period about the minimum), wider non-periodic bounds, R64\'s flat coupling direction removed, '
      'and an LHS cap of 75 minutes per row instead of 9.6 million draws.\n')
    def st(r):
        return dict(cut=r['fit_cut'], prim=r['juno']['primary']['pass_'], sec=r['juno']['secondary']['pass_'],
                    refit=r['refitted'], lean=r['lean_mode'])
    ch = []
    for k, r in rows.items():
        a_, b_ = st(P[k]), st(r)
        d = ['%s %s→%s' % (f, 'yes' if a_[f] else 'no', 'yes' if b_[f] else 'no') for f in a_ if a_[f] != b_[f]]
        if d:
            ch.append('%s: %s' % (k, '; '.join(d)))
    A('Rows whose fit cut, JUNO primary/secondary, re-fitted flag or lean mode changed (cut, prim, sec, refit, lean):\n')
    for c in ch:
        A('- ' + c)
    if not ch:
        A('- none')
    def cnt(R):
        return (sum(x['fit_cut'] for x in R.values()), sum(x['juno']['primary']['pass_'] for x in R.values()),
                sum(x['juno']['secondary']['pass_'] for x in R.values()), sum(x['refitted'] for x in R.values()),
                sum(x['lean_mode'] for x in R.values()))
    A('')
    A('Totals over 65 rows (fit cut, JUNO primary, JUNO secondary, re-fitted, lean mode): provisional %s; now %s.\n' % (
        cnt(P), cnt(rows)))
open(os.path.join(REPO, 'models', 'FIT.md'), 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[-8:]))
