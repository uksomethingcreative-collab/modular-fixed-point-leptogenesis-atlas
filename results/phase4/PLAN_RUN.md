# Phase 4 run plan: labels (PLAN Section 7, "How systematics are run"; Section 10)

*Results seen when written:* all phase-2 and phase-3 results (`results/phase2|3/SUMMARY.md`, `R*.json`), the
phase-2 referee check (`referee/phase2_check.md`), gate 4 (`gate4/COMPARISON.md`, `THIRD_AGENT.md`: atlas confirmed),
the pre-run check below (`precheck.json`), and seven test units run with the final code and kept by the run
(R22: primary, wash4, boltzmann, thermal, fit:s12_min; R50: tb2, fit:d_max). No other phase-4 result had been
computed. The code was not changed after these units, except to remove an unused helper.

## Scope

- **54 rows:** the 52 counted survivors (split category; all supersymmetric two-heavy-neutrino rows, MSSM solver
  `pipeline/atlas/solvers/mssm_dme.py`, row tan beta 10, R64 5) plus R59a and R59b (run and reported, never counted).
- **T_RH,min** is re-computed under every label for the **21 mini-split survivors** (R02-R05, R19-R22, R25, R29, R31,
  R33, R34, R36, R37, R39, R40, R43, R45, R46, R49).
- **Units:** per row 8 systematics + 20 fit-region points (+ 1 T_RH baseline for mini-split rows). R04 is "paper-fit":
  no fit label (Section 7). 54 x 8 + 53 x 20 + 21 = 1513 units.

## Benchmark point (PLAN Section 2)

"The benchmark's ordering and ratio" = the ordering and ratio at which the benchmark's minimum M1 is reached
(phase-3 merged minimum over orderings). Where several (ordering, ratio) points tie at that minimum (e.g. R02-R05 at
log ratio -1.25 ... -0.5, R40, R50, R55, R60; R56 ties across both orderings), **every tied point is run and the
systematic minimum is the minimum over them** (Section 6: the minimum is minimised over ratio and ordering). Each
point starts from its own phase-3 bisection bracket [last failing, first succeeding] (width 0.03125).

For T_RH,min the point is the (ordering, ratio) where the row's phase-3 T_RH,min is reached.

## Labels and how they are run

| Label | Settings | Mechanism |
|---|---|---|
| fit-dependent | 20 fit-region points of `models/fit.json`: s12_min, s12_max, d_min, d_max, 16 LHS | Yhat rebuilt from each point's parameters (`pipeline/fit/rowmodels.RowModel.build`; checked equal to the stored Yhat, else the unit stops) |
| treatment-dependent | thermal initial abundance | `mssm_dme` init=1 (N and N~ start at equilibrium; at z_RH for T_RH) |
| | Boltzmann cross-check | A5's patched ULYSSES 2BE2F/2BE3F for the MSSM, **`/home/claude/a5new/susy/susy_uls.py`** (it is in `susy/`, not `check/` or `susy_dme/`), with A5's 2BE2F eps_ee fix (`a5new/code/uls_fix.py`); 2BE2F above (1+tan^2 b) 1e9 GeV, 2BE3F below, as `susy_uls.run`. `core4.run_be` is `susy_uls.run` with ULYSSES's own `zmin` passed through (needed for T_RH); identical at zmin = 1e-3 (checked). Two heavy states only; valid below (1+tan^2 b) 1e12 GeV, which covers every point. |
| | Delta L = 1 scatterings | **not available** for MSSM rows (ULYSSES 3DMEsct is SM only; PLAN Section 7) |
| tan-beta-dependent | tan b = 2, 30 | solver tanb; perturbativity |Y|/sin b <= 1 at that tan b (ruling (e)) |
| decoherence-dependent | tau and mu decoherence rates x 0.3, x 3 | `mssm_dme` gfac = 8e-3 x 0.3, x 3 (A5's mechanism: `check/dme_check` scales gfac_tau and gfac_mu; the MSSM solver has one gfac for both) |
| washout-dependent | sneutrino washout factor 4/3, 4 (instead of 2) | `mssm_dme` wfac = 2/3, 2 (A5's `susy_dme/wfac_check.py`) |

Everything else is the phase-3 setting: target eta_B = 6.1e-10, z from 1e-3, the M1 grid and cap of `spec.py`.

## Method

**Minimum M1** (every row, every label, every benchmark point):
1. eta_B at the primary first success hi; if it succeeds, at the primary last failure lo. If lo fails, the bracket
   stands. If lo also succeeds, walk down the phase-2 M1 grid (0.25) until a failure (none down to 1e8: "<= 1e8").
2. If hi fails, walk up the phase-2 grid until a success, or until a point is non-perturbative or above the cap
   (M2 <= 2e16): "no success up to the cap".
3. Bisect to <= 0.05 in log10 M1 (phase-3 rules: success = eta_B >= 6.1e-10 and perturbative; a failed solve fails).
4. **Changes the verdict** (Section 7, systematics rule): the sign flips (eta_B < 0 at the primary minimum point, at
   every tied point), no success up to the cap (at every tied point), or the minimum (over tied points) moves by more
   than 0.3 in log10. A label changes the split verdict if any of its settings (any of the 20 fit points) does.

**T_RH,min** (mini-split rows): phase-3 method per setting (`core.Row.trh`: instant reheating, zero abundances and
asymmetry at z_RH except for the thermal label, A5 ladder z = 0.1 ... 64, brentq in ln z, xtol 0.03), at the T_RH
(ordering, ratio). M1: start at the phase-3 best M1, step 0.25 downhill until T_RH rises or there is no success (if the
start point fails, walk up until a success, then downhill); refine on the 0.05 grid (best coarse point +- 0.10, then
+- 0.05 around the better), i.e. resolved to 0.05 in log10 M1, like phase 3 (phase 3 refined with offsets +-0.05 ... 0.20;
this search uses that T_RH(M1) has a single minimum along M1 at fixed ratio). The same search with primary settings
is the baseline (it reads the phase-3 cache, so it reproduces phase 3's value at that point or finds a lower one).
Shift = log10(T_RH,sys / T_RH,baseline). **Changes the mini-split verdict:** no T_RH (no success) or |shift| > 0.3.
Also reported: whether T_RH,min under the setting still passes 1.37e10 GeV (information, not the rule).

**Robust survivors** per category: split = no label changes the minimum-M1 verdict; mini-split = additionally no
label changes the T_RH,min verdict.

## Pre-run check (`precheck.json`, `pipeline/phase4/precheck.py`)

A5's washout systematic (`a5new/susy_dme/wfac_output.txt`, eta(wfac)/eta(std), tan b = 10) reproduced through the
phase-4 path (registry Yhat R15-R22 -> spec Yukawa -> `core4.Row4.eta`, tags wash43 / wash4) at A5's own points:

| A5 case | x | M1 (GeV) | 4/3: here (A5) | 4: here (A5) |
|---|---|---|---|---|
| V | 0.1 | 3.63e10 | 1.749 (1.75) | 0.411 (0.41) |
| VII | 0.1 | 1.08e10 | 1.298 (1.29) | 0.506 (0.51) |
| II | 0.2 | 3.13e10 | 1.210 (1.21) | 0.563 (0.57) |
| III | 10 | 3.09e11 | 1.689 (1.68) | 0.371 (0.37) |
| VI | 0.1 | 1.23e10 | 1.144 (1.14) | 0.760 (0.76) |
| **VIII** | 0.1 | 7.67e9 | **1.170 (1.17)** | **0.720 (0.72)** |
| I | 10 | 2.51e11 | 1.568 (1.56) | 0.387 (0.39) |
| IV | 10 | 3.33e11 | 1.318 (1.31) | 0.545 (0.55) |

All 16 agree to A5's printed two digits (largest |dlog10| 0.005, II at 4; A5's run predates the sin^2 b erratum in
m*, a 1% change in K). Far inside the 0.05-dex resolution. The full VIII (R22) wash4 unit gives a minimum-M1 shift of
+0.156 dex, as expected from eta x 0.72 with eta roughly proportional to M1. `run_be` equals `susy_uls.run` exactly at
five points (2BE2F and 2BE3F, tan b 2, 10, 30). Pass.

## Timing and projection

- 0.8 s per MSSM density-matrix solve (all MSSM settings), 0.04 s per Boltzmann solve.
- Test units: R22 (mini-split) 40-57 solves, 40-50 s per unit; R50 (non-mini, 9 tied points) 18-53 solves, 23-70 s.
- Projection: 21 mini rows x 29 units x ~45 s = ~27,000 s; 33 other rows x 28 units x ~15 s = ~14,000 s; total
  ~41,000 core-seconds (~11.5 core-hours), ~6 h wall with 2 workers. No budget cap (A2).

## Resumability

One JSON per finished row (`results/phase4/<row>.json`), one per finished (row, label setting) unit
(`results/phase4/units/`), every solve in `results/phase4/cache/<row>/solves_<pid>.jsonl`. See `RESUME.md`.
