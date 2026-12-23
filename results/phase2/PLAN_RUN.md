# Phase 2 run plan and projection (written before the big run, 23 December 2026)

Runner: `pipeline/phase2/run_phase2.py` (row specs `pipeline/phase2/spec.py`; pre-checks `pipeline/phase2/precheck.py`,
output `results/phase2/precheck.json`). Software: ULYSSES 3.0.2 (with the A5 2BE2F fix on import), Python 3.13.18,
numpy 2.5.3, scipy 1.18.1, numba 0.68.1 (the gate-1 versions). Machine: the project's cloud container, 2 vCPUs
(Intel Xeon 2.8 GHz), two worker processes.

*Results seen when written:* the pre-check points below only (A5 I/II/VIII/IX regression points and 24 timing points of
R24, R11, R64, R40). No phase-2 verdict of any row.

## Rows

60 rows: the registry's 58 rows to run (Admitted, not zero at tree level) plus R59a and R59b (convention-ambiguous I10,
run and reported, never counted). Every one of them is a two-heavy-neutrino row of a supersymmetric (modular,
N = 1 SUSY) paper, so every one is run with the MSSM density-matrix solver (`pipeline/atlas/solvers/mssm_dme.py`,
ATLAS changes 1-5: smooth Bessel functions, exact Jacobian, sin^2(beta) in m*), at the registry's tan beta: 10 for all
rows except R64 (1812.05620, tan beta = 5, as the paper states). The paper text was checked for each paper
(2103.16311 and 2312.09010 state tan beta = 10; 1812.05620 states 5; the others state none, so 10). No row is
3RHN, so no row is an SM proxy and ULYSSES 3DME is not used in phase 2.

**Count discrepancy, for the coordinator.** The brief says "58 + ambiguous" and also "G7 I-IX are not rows here".
The registry's 58 include R15-R23 (A5 I-IX); without them there are 49. The runner follows the registry (58 + 2):
PLAN Section 10's order is kept for every group it names (G7 X-XIV, G1, G2-G6, G9-G11, G8) and R15-R23 are run last,
after G8. They can be dropped from the counts if the coordinator rules that I-IX are covered elsewhere.

Order: R24-R28 (G7 X-XIV); R01-R07 (G1); R11 (G3), R14 (G5); R64 (G9); R29-R63 with R59a, R59b (G8); R15-R23 (G7 I-IX).

## Benchmark and Yukawa per point

- Benchmark Yhat: `models/fit.json` `benchmark` (paper point, or our minimum for re-fitted rows R02, R03, R05, R06,
  R11, R31, R43, R51, R52, R54-R58, R59a, R59b, R60, R61). Paper-fit rows R04, R07: the registry Yhat (paper point).
  Checked: for paper-point rows the phase-2 builder reproduces `registry.ROWS[r].yukawa` exactly.
- Free ratios: Y = Yhat diag(M)^(1/2) / v (v = 174 GeV, SM normalisation as in run.py; the MSSM solver divides by
  sin beta itself). h = iY is passed to the solver, as in gate 1.
- R07 (2103.16311): natural-range M_sol/M_atm in [1e-3, 1e-1] (registry), Yhat independent of it: 9 ratio points,
  ordering M_sol < M_atm only.
- R11 (1906.02208): natural-range g = g_A/g_B in [0.1, 10] (R10), 9 points in log10 g. At each g, Yhat and the heavy-mass
  ratio are rebuilt with registry.py's `_g3_yhat` from the re-fitted benchmark parameters (a1, a2, th, mu1, mu2);
  at g = 1 this reproduces fit.json's benchmark Yhat (distance 8e-14). The ordering is named by which paper state
  (N_A or N_B, the larger |W|^2 component) is lighter: g < 1 gives M_A < M_B, g >= 1 gives M_B < M_A. The mass ratio
  ranges from 1.74 to 26.6, so no g point falls in the |x - 1| < 0.1 window.

## Grid (PLAN Section 6)

- log10 M1 = 8, 8.25, ... while every M_i <= 2e16 GeV. No paper states a numerical cut-off below this
  (1812.05620 takes its cut-off to be the GUT scale; 2103.16311's Lambda is symbolic).
- x = M_(second named state)/M_(first named state) (x = M_sol/M_atm; R64: M_s/M_a), log10 x = -3 ... 3 in 0.25
  steps, excluding x = 1 (|x - 1| < 0.1): 24 ratio points. x < 1 and x > 1 are the two orderings.
- Perturbativity: every |Y_ij| <= 1 with Y the model's own Yukawa m_D/v_u (PLAN Section 4 uses v = v_u for supersymmetric
  models), i.e. |h_ij| / sin(beta) <= 1. Excluded points are not solved (recorded with their |Y|max).
- Refinement: between adjacent ratio points of one ordering whose eta_B differs in sign at a common M1 grid value,
  one midpoint (0.125 in log10) is added, once.

## Rules as implemented (runner's readings, for the coordinator)

1. Ratio-point success: some perturbative M1 grid value has eta_B >= 6.1e-10. The bracket is the lowest
   fail->success onset (last failing, first succeeding M1) whose last failing value is not negative ("no sign change
   inside"); if a lower onset has a sign change it is flagged and the next clean onset is used. Success at
   M1 = 1e8 is reported as "<= 1e8 GeV" (lower edge).
2. Ordering success: two ratio points adjacent in the ratio grid of that ordering (coarse grid merged with any refined
   midpoints, neighbours at most one coarse step apart) both succeed. The verdict on the coarse grid alone is also
   recorded (`success_coarse_pairs_only`).
3. Coarse minimum-M1 bracket per ordering: the lowest first-succeeding M1 among ratio points that belong to a
   succeeding adjacent pair, with the ratio(s) where it occurs; edge flags for M1 = 1e8, a ratio-grid edge, and a
   first success at the top perturbative point.
4. A failed solve (exception, non-finite eta, or more than 900 s) is recorded as such at that point and counts as a
   failure there; it is listed in the row JSON and in the summary.

## Pre-run checks

**A5 points through the phase-2 code path** (registry Yhat of R15-R23 -> phase-2 Yukawa builder -> solver), against
A5's stored values and gate 1's recomputation (`precheck.json`):

| Solver | Points | Sign agrees | max abs(dlog10 eta) vs A5 |
|---|---|---|---|
| SM ULYSSES 2DME (II, VIII, I) | 5 | 5/5 | < 1e-5 |
| MSSM DME (I tb 10, IX tb 5, VIII tb 30, II tb 10) | 7 | 7/7 | 0.017 |

The SM points agree with A5 to < 1e-5. The MSSM points sit below A5 by 0.0003 (tan beta 30), 0.0014-0.0058 (10) and
0.014-0.017 (5) in log10: this is ATLAS change 5 (the sin^2(beta) in m*, which makes washout stronger by 1/sin^2(beta)
- 1 = 0.1%, 1%, 4%), added after gate 1. Gate 1's stored "new" values equal A5's, i.e. they predate change 5. All
are inside the gate-1 tolerance of 0.1.

**Timing** (24 MSSM points, single process): 2.2-3.5 s per point, mean 2.98 s (slower than A1's 1.15 s, which was
measured on bisection points; the exact-Jacobian Radau solve calls the 20-equation right-hand side about 25,000 times
per point here). ULYSSES 2DME: 0.2-0.3 s per point (not used in phase 2).

## Projection

| | Count |
|---|---|
| Grid points (60 rows) | 38,763 |
| Perturbative points (solved) | 31,507 |
| Refinement columns (estimate: ~2 per row, ~25 points each) | ~3,000 |
| Solves in total | ~34,500 |
| CPU at 2.98 s per point | ~103,000 s = ~29 core-hours |
| Wall time with 2 workers | ~14 h |

Per row: ~530 solves, ~26 core-minutes (~13 min wall). No budget cap applies (A2); this is practical on the
available machine, so no G8 fallback is triggered. Core-seconds are recorded per row (`cpu_seconds`).
