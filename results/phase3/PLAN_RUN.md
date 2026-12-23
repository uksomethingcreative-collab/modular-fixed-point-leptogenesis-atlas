# Phase 3 run plan: bisection for the minimum M1 and T_RH,min (PLAN Sections 6, 7, 10)

*Results seen when written:* all phase-2 results (`results/phase2/SUMMARY.md`, `R*.json`), the phase-2 referee check
(`referee/phase2_check.md`), the A5 reproduction below (`precheck_0.json`, `precheck_1.json`), and two timing units
run with the final code: R22 (A5 VIII) ordering M_sol < M_atm and R41 ordering M_atm < M_sol (their unit files are
kept and reused by the run; the code was not changed after them). No other phase-3 result had been computed.

## Scope

- Rows: every phase-2 row that succeeded in at least one ordering and is not in lean mode: **54 rows** (52 counted plus
  R59a and R59b, which are run and reported but never counted; R59a duplicates R58 after its re-fit). 71 (row, ordering)
  units.
- Lean rows stop after phase 2 (Section 10) and are listed as such: R24, R27 (fit cut, JUNO primary), R14, R62 (fit cut),
  R07, R11 (low predictivity). R07 also failed phase 2 (sign).
- All 54 rows are supersymmetric two-heavy-neutrino rows: solver `pipeline/atlas/solvers/mssm_dme.py` (ATLAS changes
  1-5) through `atlas.run.eta_mssm`, at the row's tan beta (10; R64 5). No SM-proxy or three-heavy-neutrino rows.
- Only orderings that succeeded on the merged grid are run (referee ruling (b)). R46's M_sol < M_atm (coarse-only
  success) is a label only.

## Method

Machinery reused from phase 2 without change: `spec.RowSpec` (benchmark Yhat, Yukawa builder, ratio grid), the
perturbativity test on |Y|/sin beta <= 1 (ruling (e)), the success target 6.1e-10, and the phase-2 ratio-point records
(brackets, flags, top perturbative M1). eta at z = 1e-3 (the solver default, = phase 2) is taken from phase 2 wherever
the point is on the phase-2 grid.

1. **Bisection.** At every successful ratio point of a successful ordering, bisect eta_B = 6.1e-10 in log10 M1 inside the
   phase-2 bracket (last failing, first succeeding) until the bracket is <= 0.05 wide (3 solves: 0.25 -> 0.03125). A
   point with eta_B >= 6.1e-10 succeeds; anything else (including eta_B < 0, flagged, or a failed solve) fails. Minimum
   M1 for the ordering = lowest bisected first-success over the ratio points that belong to a succeeding adjacent pair on
   the merged grid (ruling (b)); the same over coarse-grid pairs is reported as the coarse-only label. Brackets with no
   failing point (first success at 1e8) are reported as "<= 1e8 GeV". Minima at ratio-grid edges or next to the
   excluded window are values with a flag (rulings (c), (d)).
2. **T_RH,min** (A5 note Section 5.2; `a5new/susy_dme/trh.py`): for (ratio, M1), instant reheating at z_RH = M1/T_RH with
   zero heavy-(s)neutrino abundance and zero asymmetry; z_RH with eta_B(z_RH) = 6.1e-10 from A5's ladder
   (z = 0.1, 0.3, 1, 2, 4, 8, 16, extended to 32 and 64) and brentq in ln z (xtol 0.03); T_RH = M1/z_RH. Minimised over
   M1, ratio and ordering:
   - ratio points: all members of succeeding pairs (merged grid, and coarse-only for the label), in order of their
     bisected minimum M1;
   - M1: the phase-2 grid (0.25) from each ratio point's first success over a 1.0-dex window, extended by 0.25 while
     that ratio point's own minimum is at the top of the window; a point is skipped (and the ratio point ended) once
     M1/10 exceeds the best T_RH so far, since it could only compete with z_RH > 10 (the largest z_RH seen is recorded
     and flagged if above 10);
   - refinement: M1 offsets +-0.05, 0.10, 0.15, 0.20 at the best coarse point of every ratio point whose coarse minimum
     is within a factor 1.25 of the best (up to 3), so T_RH,min is resolved to 0.05 in log10 M1.
   - tan beta = 2 label: same search at the best 2 ratio points of the row's own search, M1 from 0.5 below the row's
     first success over a 1.5-dex window (with the tan beta = 2 perturbativity test).
3. **Gravitino categories** (Section 6): mini-split passes if T_RH,min <= 1.37e10 GeV (c = 3.2); labels against 1.9e10
   (c = 2.3) and 1.0e10 (c = 4.5), at tan beta = 2, and "within 0.05 dex of a threshold". Instant reheating makes
   T_RH,min an upper estimate. Split = the leptogenesis verdict. Survivors per category per Section 7 (before phase-4
   labels).

## Pre-run check: A5 v1.9.1 T_RH,min reproduced

At A5's own points (x and M1 of `trh.py` and `trh_refine.py`, target 6.12e-10, tan beta = 10), through the phase-3 code
path (registry Yhat of R16-R22 -> `spec.yukawa` -> atlas MSSM solver -> `core.Row.trh`):

| A5 case | Row | x | T_RH,min here (GeV) | at M1 (GeV) | A5 (GeV) | dlog10 |
|---|---|---|---|---|---|---|
| VIII | R22 | 0.1 | 1.098e10 | 5.0e10 | 1.10e10 | -0.0006 |
| V | R19 | 0.1 | 1.163e10 | 4.0e10 | 1.16e10 | +0.0012 |
| VII | R21 | 0.1 | 1.478e10 | 3.0e10 | 1.48e10 | -0.0007 |
| VI | R20 | 0.1 | 1.968e10 | 6.0e10 | 1.96e10 | +0.0018 |
| II | R16 | 0.2 | 4.390e10 | 4.0e10 | 4.39e10 | +0.0000 |

All 29 individual (case, M1) points agree with A5's `trh_output.txt`/`trh_refine.txt` to |dlog10 T_RH| <= 0.0014,
far inside the 0.05 bisection resolution (the residual is ATLAS change 5, sin^2 beta in m*). Pass.

## Timing and projection

- 0.71 s per MSSM solve (A5 check: 271 solves, 204 s), about 7 s per T_RH point (8-12 solves).
- Timing units: R22 M_sol < M_atm 682 solves, 484 s (12 ratio points, 74 T_RH points + 28 at tan beta = 2);
  R41 M_atm < M_sol 452 solves, 328 s.
- Projection: 71 units x ~400 s = ~28,000 core-seconds (~8 core-hours), ~4 h wall with 2 workers. No budget cap
  (A2); practical on this machine.

## Resumability

One JSON per finished row (`results/phase3/<row>.json`); one per finished (row, ordering) unit
(`results/phase3/units/`); every solve appended to `results/phase3/cache/<row>/solves_<pid>.jsonl`. A restart redoes
nothing that finished; at most the solves in flight are lost. See `RESUME.md`.
