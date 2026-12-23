# Phase 3 summary: minimum M1 (bisection) and T_RH,min (PLAN Sections 6, 7)

Runner `pipeline/phase3/run_phase3.py`; per-row results `results/phase3/<row>.json`; method, A5 reproduction and projection `results/phase3/PLAN_RUN.md`. Rulings (a)-(e) of `referee/phase2_check.md` applied: the merged grid decides and the coarse-only verdict is a label; minima at ratio-grid edges are values with a flag; perturbativity on |Y|/sin beta. Success: eta_B >= 6.1e-10. Minimum M1 is the first succeeding M1 after bisection to <= 0.05 in log10 (bracket = last failing, first succeeding). T_RH,min: A5 note Section 5.2 method (instant reheating, zero initial abundances at z_RH = M1/T_RH), minimised over M1, ratio and ordering. **Instant reheating makes T_RH,min an upper estimate.** Mini-split passes if T_RH,min <= 1.37e10 GeV (c = 3.2); c = 2.3 (1.9e10) and c = 4.5 (1.0e10) are labels. Split = the leptogenesis verdict. The 1-2 PeV gravitino range between the categories is ambiguous (A5 edges) and is not a category.

*Results seen when written:* all phase-2 and phase-3 results.

## Provisional survivors (Section 7; before phase-4 labels)

A survivor is admitted, passes the absolute fit cut and the JUNO primary cut (i.e. not in lean mode for those reasons), is not zero at tree level, succeeds at its benchmark, and (supersymmetric) passes the category. Low-predictivity rows stop after phase 2 and are not counted; convention-ambiguous rows (R59a, R59b) are never counted. All rows here are supersymmetric two-heavy-neutrino rows.

| Group | Split survivors | Mini-split survivors (c = 3.2, <= 1.37e10) | label: c = 2.3 (<= 1.9e10) | label: c = 4.5 (<= 1.0e10) | label: c = 3.2 at tan b = 2 |
|---|---|---|---|---|---|
| G7 | 12: R25, R26, R28, R15, R16, R17, R18, R19, R20, R21, R22, R23 | 5: R25, R19, R20, R21, R22 | 5: R25, R19, R20, R21, R22 | 3: R25, R21, R22 | 3: R25, R21, R22 |
| G1 | 6: R01, R02, R03, R04, R05, R06 | 4: R02, R03, R04, R05 | 4: R02, R03, R04, R05 | 4: R02, R03, R04, R05 | 4: R02, R03, R04, R05 |
| G3 | 0: - | 0: - | 0: - | 0: - | 0: - |
| G5 | 0: - | 0: - | 0: - | 0: - | 0: - |
| G9 | 1: R64 | 0: - | 0: - | 0: - | 0: - |
| G8 | 33: R29, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49, R50, R51, R52, R53, R54, R55, R56, R57, R58, R60, R61, R63 | 12: R29, R31, R33, R34, R36, R37, R39, R40, R43, R45, R46, R49 | 13: R29, R31, R33, R34, R36, R37, R39, R40, R43, R45, R46, R48, R49 | 8: R29, R31, R34, R36, R37, R39, R40, R45 | 10: R29, R31, R34, R36, R37, R39, R40, R45, R46, R49 |
| **Total** | **52** | **21** | 22 | 15 | 17 |

Within 0.05 dex (the resolution) of a threshold: R25 (8.99e+09 GeV; threshold 1.00e+10), R29 (9.39e+09 GeV; threshold 1.00e+10), R33 (1.24e+10 GeV; threshold 1.37e+10), R43 (1.11e+10 GeV; threshold 1.00e+10), R48 (1.76e+10 GeV; threshold 1.90e+10), R49 (1.31e+10 GeV; threshold 1.37e+10), R19 (1.05e+10 GeV; threshold 1.00e+10).

**Next to the excluded window (label, as referee ruling (d)).** 16 of the 21 counted mini-split passes reach T_RH,min at |log ratio| <= 0.375 (x = 1.78-2.4 or its inverse, not resonant): R25 (-0.25), R02 (-0.25), R03 (-0.25), R04 (-0.25), R05 (-0.25), R29 (0.25), R31 (-0.25), R33 (0.25), R34 (-0.25), R36 (0.25), R43 (-0.25), R45 (0.25), R46 (0.25), R49 (0.25), R19 (-0.25), R22 (-0.375). Using only ratio points with |log ratio| > 0.375, 18 of 21 still pass; R33, R46, R49 would fail (R33 1.52e+10, R46 1.72e+10, R49 1.52e+10). This is a label, not a rule; the pre-registered scan includes these ratio points. (Values without those points come from the same T_RH search, whose pruning was set by the overall best, so they are upper estimates.)

Not survivors in any category:

- R24 (G7): lean mode (fit cut, JUNO primary), stops after phase 2; phase-2 verdict success.
- R27 (G7): lean mode (fit cut, JUNO primary), stops after phase 2; phase-2 verdict success.
- R07 (G1): lean mode (low predictivity), stops after phase 2; phase-2 verdict fail. Low predictivity: reported, not counted as a test of the framework.
- R11 (G3): lean mode (low predictivity), stops after phase 2; phase-2 verdict success. Low predictivity: reported, not counted as a test of the framework.
- R14 (G5): lean mode (fit cut), stops after phase 2; phase-2 verdict success.
- R62 (G8): lean mode (fit cut), stops after phase 2; phase-2 verdict success.
- R59a, R59b: convention-ambiguous, run and reported, never counted (R59a duplicates R58 after its re-fit).

## Rows

Per ordering. Min M1: first success after bisection, bracket [last failing, first succeeding] in log10 GeV, the log ratio(s) where it is reached. T_RH,min: at the row tan beta (in GeV; at M1, log ratio, z_RH), then at tan beta = 2 (label). Row verdicts use the minimum over orderings.

| Row | Group | tan b | Ordering | Min M1 (GeV) [bracket] at log ratio | Flags / labels | T_RH,min (tan b row) at M1, ratio, z_RH | T_RH,min tan b = 2 | Mini-split c=3.2 (c=2.3 / c=4.5) | Split |
|---|---|---|---|---|---|---|---|---|---|
| R25 | G7 | 10 | M_sol < M_atm | 10^10.06 GeV [10.031, 10.062] at -1 | T_RH,min next to the excluded window (log ratio -0.25) | 8.99e+09 at 10^10.60, -0.25, 4.43 | 8.52e+09 at 10^10.65, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R26 | G7 | 10 | M_atm < M_sol | 10^11.00 GeV [10.969, 11.000] at 1.25 |  | 6.40e+10 at 10^11.60, +0.75, 6.22 | 6.81e+10 at 10^11.65, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R28 | G7 | 10 | M_atm < M_sol | 10^11.22 GeV [11.188, 11.219] at 1.25 |  | 1.72e+11 at 10^12.05, +0.75, 6.54 | 1.89e+11 at 10^12.10, +0.875 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.28 GeV [10.250, 10.281] at -0.875 | coarse-only grid: 10^10.31 GeV | 2.44e+10 at 10^10.40, -0.75, 1.03 | 1.91e+10 at 10^10.25, -0.75 |  |  |
| R01 | G1 | 10 | M_atm < M_sol | 10^10.94 GeV [10.906, 10.938] at 1.25 |  | 2.98e+10 at 10^11.25, +1, 5.97 | 3.05e+10 at 10^11.30, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R02 | G1 | 10 | M_sol < M_atm | 10^10.41 GeV [10.375, 10.406] at -1.25, -1, -0.75, -0.5 | T_RH,min next to the excluded window (log ratio -0.25) | 7.14e+09 at 10^10.50, -0.25, 4.43 | 9.30e+09 at 10^10.75, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R03 | G1 | 10 | M_sol < M_atm | 10^10.41 GeV [10.375, 10.406] at -1.25, -1, -0.75, -0.5 | T_RH,min next to the excluded window (log ratio -0.25) | 7.14e+09 at 10^10.50, -0.25, 4.43 | 9.30e+09 at 10^10.75, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R04 | G1 | 10 | M_sol < M_atm | 10^10.41 GeV [10.375, 10.406] at -1.25, -1, -0.75, -0.5 | T_RH,min next to the excluded window (log ratio -0.25) | 7.15e+09 at 10^10.50, -0.25, 4.42 | 9.30e+09 at 10^10.75, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R05 | G1 | 10 | M_sol < M_atm | 10^10.41 GeV [10.375, 10.406] at -1.25, -1, -0.75, -0.5 | T_RH,min next to the excluded window (log ratio -0.25) | 7.14e+09 at 10^10.50, -0.25, 4.43 | 9.30e+09 at 10^10.75, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R06 | G1 | 10 | M_atm < M_sol | 10^10.94 GeV [10.906, 10.938] at 1.25 |  | 2.90e+10 at 10^11.25, +1, 6.14 | 2.91e+10 at 10^11.25, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R64 | G9 | 5 | M_a < M_s | 10^11.22 GeV [11.188, 11.219] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 1.94e+11 at 10^11.35, +0.25, 1.15 | 2.11e+11 at 10^11.35, +0.25 | fail (fail / fail) | pass |
|  |  | 5 | M_s < M_a | 10^11.19 GeV [11.156, 11.188] at -1 | coarse-only grid: no success | 1.95e+11 at 10^11.20, -1, 0.81 | 1.44e+11 at 10^11.10, -1 |  |  |
| R29 | G8 | 10 | M_atm < M_sol | 10^10.41 GeV [10.375, 10.406] at 1 | T_RH,min next to the excluded window (log ratio 0.25) | 9.39e+09 at 10^10.65, +0.25, 4.76 | 9.28e+09 at 10^10.70, +0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R30 | G8 | 10 | M_sol < M_atm | 10^10.81 GeV [10.781, 10.812] at -1.25 |  | 2.93e+10 at 10^11.20, -1, 5.42 | 2.98e+10 at 10^11.20, -1 | fail (fail / fail) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R31 | G8 | 10 | M_sol < M_atm | 10^10.03 GeV [10.000, 10.031] at -1 | T_RH,min next to the excluded window (log ratio -0.25) | 6.59e+09 at 10^10.40, -0.25, 3.81 | 8.24e+09 at 10^10.65, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R32 | G8 | 10 | M_atm < M_sol | 10^10.81 GeV [10.781, 10.812] at 1.25 |  | 2.68e+10 at 10^11.20, +1, 5.91 | 2.64e+10 at 10^11.20, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R33 | G8 | 10 | M_atm < M_sol | 10^10.75 GeV [10.719, 10.750] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 1.24e+10 at 10^10.85, +0.25, 5.69 | 1.72e+10 at 10^11.10, +0.25 | **pass** (pass / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R34 | G8 | 10 | M_sol < M_atm | 10^10.53 GeV [10.500, 10.531] at -0.25 | reached next to the excluded window (log ratio -0.25); T_RH,min next to the excluded window (log ratio -0.25) | 8.67e+09 at 10^10.60, -0.25, 4.59 | 1.05e+10 at 10^10.80, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R35 | G8 | 10 | M_sol < M_atm | 10^10.94 GeV [10.906, 10.938] at -1.25 |  | 2.91e+10 at 10^11.25, -1, 6.11 | 2.93e+10 at 10^11.25, -1 | fail (fail / fail) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R36 | G8 | 10 | M_atm < M_sol | 10^10.41 GeV [10.375, 10.406] at 0.5, 0.75, 1, 1.25 | T_RH,min next to the excluded window (log ratio 0.25) | 7.14e+09 at 10^10.50, +0.25, 4.43 | 9.29e+09 at 10^10.75, +0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R37 | G8 | 10 | M_sol < M_atm | 10^9.88 GeV [9.844, 9.875] at -1 |  | 5.57e+09 at 10^10.10, -0.5, 2.26 | 7.67e+09 at 10^10.50, -0.375 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R38 | G8 | 10 | M_atm < M_sol | 10^10.88 GeV [10.844, 10.875] at 1 |  | 4.93e+10 at 10^11.40, +0.75, 5.09 | 5.26e+10 at 10^11.45, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R39 | G8 | 10 | M_sol < M_atm | 10^10.06 GeV [10.031, 10.062] at -0.75 |  | 8.52e+09 at 10^10.25, -0.5, 2.09 | 1.27e+10 at 10^10.80, -0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R40 | G8 | 10 | M_atm < M_sol | 10^11.50 GeV [11.469, 11.500] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 4.33e+11 at 10^11.65, +0.25, 1.03 | - | **pass** (pass / pass) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.25 GeV [10.219, 10.250] at -3, -2.75, -2.5, -2.25, -2, -1.25, -1 | reached at a ratio-grid edge (log ratio -3); T_RH,min at a ratio-grid edge (log ratio -3) | 8.61e+09 at 10^10.40, -3, 2.92 | 8.91e+09 at 10^10.45, -3 |  |  |
| R41 | G8 | 10 | M_atm < M_sol | 10^11.72 GeV [11.688, 11.719] at 1.25 |  | 1.41e+11 at 10^11.90, +1.25, 5.65 | 1.58e+11 at 10^11.95, +1.375 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R42 | G8 | 10 | M_atm < M_sol | 10^11.06 GeV [11.031, 11.062] at 1.25 |  | 3.77e+10 at 10^11.40, +0.75, 6.66 | 3.86e+10 at 10^11.40, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R43 | G8 | 10 | M_sol < M_atm | 10^10.59 GeV [10.562, 10.594] at -1 | T_RH,min next to the excluded window (log ratio -0.25) | 1.11e+10 at 10^10.70, -0.25, 4.52 | 1.54e+10 at 10^11.00, -0.25 | **pass** (pass / fail) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R44 | G8 | 10 | M_sol < M_atm | 10^11.06 GeV [11.031, 11.062] at -1.25 |  | 2.45e+10 at 10^11.15, -1, 5.77 | 2.56e+10 at 10^11.20, -1 | fail (fail / fail) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R45 | G8 | 10 | M_atm < M_sol | 10^10.44 GeV [10.406, 10.438] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 6.17e+09 at 10^10.45, +0.25, 4.57 | 7.69e+09 at 10^10.65, +0.25 | **pass** (pass / pass) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R46 | G8 | 10 | M_atm < M_sol | 10^10.66 GeV [10.625, 10.656] at 1, 1.25 | T_RH,min next to the excluded window (log ratio 0.25) | 1.22e+10 at 10^10.80, +0.25, 5.19 | 1.16e+10 at 10^10.80, +0.25 | **pass** (pass / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2); coarse-only label: succeeds |  |  |  |  |  |
| R47 | G8 | 10 | M_atm < M_sol | 10^12.56 GeV [12.531, 12.562] at 0.375 | reached next to the excluded window (log ratio 0.375); coarse-only grid: no success; T_RH,min next to the excluded window (log ratio 0.375) | 5.94e+12 at 10^12.70, +0.375, 0.84 | 5.74e+11 at 10^12.05, +0.375 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.16 GeV [11.125, 11.156] at -1.25 |  | 1.02e+11 at 10^11.80, -0.75, 6.21 | 1.11e+11 at 10^11.85, -1 |  |  |
| R48 | G8 | 10 | M_sol < M_atm | 10^10.69 GeV [10.656, 10.688] at -1.25 | T_RH,min at a ratio-grid edge (log ratio -3) | 1.76e+10 at 10^10.95, -3, 5.07 | 1.77e+10 at 10^11.00, -3 | fail (pass / fail) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R49 | G8 | 10 | M_atm < M_sol | 10^10.81 GeV [10.781, 10.812] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 1.31e+10 at 10^10.85, +0.25, 5.40 | 1.35e+10 at 10^10.90, +0.25 | **pass** (pass / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R50 | G8 | 10 | M_atm < M_sol | 10^11.78 GeV [11.750, 11.781] at 1.25, 1.375 |  | 1.17e+12 at 10^11.80, +1.25, 0.54 | - | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.91 GeV [10.875, 10.906] at -3, -2.75, -2.5, -2.25, -2, -1.75, -1.5, -1.25, -1 | reached at a ratio-grid edge (log ratio -3); T_RH,min at a ratio-grid edge (log ratio -3) | 2.26e+10 at 10^10.95, -3, 3.94 | 2.94e+10 at 10^11.10, -3 |  |  |
| R51 | G8 | 10 | M_atm < M_sol | 10^11.50 GeV [11.469, 11.500] at 0.75 | T_RH,min at a ratio-grid edge (log ratio 3) | 9.89e+10 at 10^11.70, +3, 5.07 | 1.08e+11 at 10^11.75, +3 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.56 GeV [11.531, 11.562] at -1.5, -1.375 | T_RH,min on coarse-only pairs 1.75e+12 | 9.73e+11 at 10^11.60, -1.375, 0.41 | 2.93e+11 at 10^11.05, -1.375 |  |  |
| R52 | G8 | 10 | M_atm < M_sol | 10^10.88 GeV [10.844, 10.875] at 1, 1.125 | T_RH,min on coarse-only pairs 3.40e+10 | 3.34e+10 at 10^11.15, +1.125, 4.23 | 1.54e+11 at 10^12.00, +1 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.62 GeV [11.594, 11.625] at -1.375, -1.25 | coarse-only grid: no success | 8.26e+11 at 10^11.65, -1.25, 0.54 | 2.25e+11 at 10^11.10, -1.25 |  |  |
| R53 | G8 | 10 | M_atm < M_sol | 10^11.84 GeV [11.812, 11.844] at 2.25, 2.5, 2.75, 3 | reached at a ratio-grid edge (log ratio 3); first success at the top perturbative point at log ratio 3 (ratio-point flag; referee ruling (c)); T_RH,min next to the excluded window (log ratio 0.25) | 7.04e+11 at 10^12.35, +0.25, 3.18 | 1.07e+12 at 10^12.45, +0.25 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.62 GeV [11.594, 11.625] at -1.25 | T_RH,min on coarse-only pairs 1.14e+12 | 7.28e+11 at 10^11.70, -1.125, 0.69 | - |  |  |
| R54 | G8 | 10 | M_atm < M_sol | 10^11.47 GeV [11.438, 11.469] at 1.25 | T_RH,min on coarse-only pairs 6.28e+11 | 4.96e+11 at 10^11.55, +1.125, 0.71 | 2.15e+11 at 10^11.05, +1.25 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.56 GeV [11.531, 11.562] at -3, -2.75, -2.5, -2.25 | reached at a ratio-grid edge (log ratio -3) | 2.09e+11 at 10^12.10, -2.75, 6.02 | 1.60e+11 at 10^11.90, -2.75 |  |  |
| R55 | G8 | 10 | M_atm < M_sol | 10^11.38 GeV [11.344, 11.375] at 2, 2.25, 2.5, 2.75, 3 | reached at a ratio-grid edge (log ratio 3); T_RH,min at a ratio-grid edge (log ratio 3) | 7.64e+11 at 10^11.55, +3, 0.46 | - | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.44 GeV [11.406, 11.438] at -1.5 |  | 7.80e+11 at 10^11.65, -1.25, 0.57 | 3.38e+11 at 10^11.25, -1.25 |  |  |
| R56 | G8 | 10 | M_atm < M_sol | 10^10.84 GeV [10.812, 10.844] at 1, 1.125, 1.25 | T_RH,min on coarse-only pairs 5.45e+10 | 4.70e+10 at 10^11.00, +0.625, 2.13 | 3.33e+11 at 10^11.05, +1.375 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.84 GeV [10.812, 10.844] at -1 | T_RH,min on coarse-only pairs 4.82e+10 | 4.58e+10 at 10^11.30, -1.125, 4.36 | 1.35e+11 at 10^11.90, -0.75 |  |  |
| R57 | G8 | 10 | M_atm < M_sol | 10^10.84 GeV [10.812, 10.844] at 1, 1.125, 1.25 | T_RH,min on coarse-only pairs 4.58e+10 | 4.54e+10 at 10^11.00, +0.625, 2.20 | 2.32e+11 at 10^11.10, +1.25 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.91 GeV [10.875, 10.906] at -3, -2.75, -2.5, -2.25, -2, -1.75, -1.5, -1.25, -1 | reached at a ratio-grid edge (log ratio -3); T_RH,min at a ratio-grid edge (log ratio -3) | 2.74e+10 at 10^11.00, -3, 3.65 | 3.49e+10 at 10^11.10, -3 |  |  |
| R58 | G8 | 10 | M_atm < M_sol | 10^11.53 GeV [11.500, 11.531] at 2.25, 2.5, 2.75 | first success at the top perturbative point at log ratio 2.75 (ratio-point flag; referee ruling (c)) | 1.18e+11 at 10^11.80, +2.5, 5.35 | 1.25e+11 at 10^11.80, +2.5 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R59a (conv.-ambiguous, not counted) | G8 | 10 | M_atm < M_sol | 10^11.53 GeV [11.500, 11.531] at 2.25, 2.5, 2.75 | first success at the top perturbative point at log ratio 2.75 (ratio-point flag; referee ruling (c)) | 1.18e+11 at 10^11.80, +2.5, 5.35 | 1.25e+11 at 10^11.80, +2.5 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R59b (conv.-ambiguous, not counted) | G8 | 10 | M_atm < M_sol | 10^11.66 GeV [11.625, 11.656] at 2, 2.25, 2.5, 2.75 | first success at the top perturbative point at log ratio 2.75 (ratio-point flag; referee ruling (c)) | 5.47e+11 at 10^12.50, +2, 5.78 | - | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R60 | G8 | 10 | M_atm < M_sol | 10^11.38 GeV [11.344, 11.375] at 2, 2.25, 2.5, 2.75, 3 | reached at a ratio-grid edge (log ratio 3); T_RH,min at a ratio-grid edge (log ratio 3) | 7.52e+11 at 10^11.55, +3, 0.47 | 2.65e+12 at 10^11.95, +2.75 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R61 | G8 | 10 | M_atm < M_sol | 10^12.00 GeV [11.969, 12.000] at 1.125 | coarse-only grid: no success | 1.76e+12 at 10^12.00, +1.125, 0.57 | - | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^12.44 GeV [12.406, 12.438] at -2, -1.75 | T_RH,min next to the excluded window (log ratio -0.25) | 8.73e+11 at 10^12.65, -0.25, 5.12 | - |  |  |
| R63 | G8 | 10 | M_atm < M_sol | 10^11.59 GeV [11.562, 11.594] at 0.75 | T_RH,min next to the excluded window (log ratio 0.25) | 2.15e+11 at 10^11.85, +0.25, 3.30 | 2.63e+11 at 10^11.90, +0.25 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^11.66 GeV [11.625, 11.656] at -1.25 | T_RH,min on coarse-only pairs 1.07e+12 | 8.87e+11 at 10^11.80, -1.125, 0.71 | 2.93e+11 at 10^11.15, -1.25 |  |  |
| R15 | G7 | 10 | M_atm < M_sol | 10^11.31 GeV [11.281, 11.312] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 1.36e+11 at 10^11.95, +0.25, 6.56 | 1.63e+11 at 10^12.00, +3 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R16 | G7 | 10 | M_atm < M_sol | 10^11.44 GeV [11.406, 11.438] at 1.25 |  | 1.15e+11 at 10^11.80, +1, 5.48 | 1.24e+11 at 10^11.80, +1 | fail (fail / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.50 GeV [10.469, 10.500] at -0.75 |  | 3.12e+10 at 10^10.70, -0.5, 1.61 | 3.64e+10 at 10^10.90, -0.25 |  |  |
| R17 | G7 | 10 | M_atm < M_sol | 10^11.41 GeV [11.375, 11.406] at 1.25 | T_RH,min at a ratio-grid edge (log ratio 3) | 9.76e+10 at 10^11.75, +3, 5.76 | 1.01e+11 at 10^11.75, +3 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R18 | G7 | 10 | M_atm < M_sol | 10^11.56 GeV [11.531, 11.562] at 1 |  | 2.17e+11 at 10^12.10, +1, 5.79 | 2.61e+11 at 10^12.20, +1 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |
| R19 | G7 | 10 | M_atm < M_sol | 10^11.47 GeV [11.438, 11.469] at 0.25 | reached next to the excluded window (log ratio 0.25); T_RH,min next to the excluded window (log ratio 0.25) | 5.43e+11 at 10^11.65, +0.25, 0.82 | - | **pass** (pass / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.59 GeV [10.562, 10.594] at -1.25, -1, -0.75, -0.5 | T_RH,min next to the excluded window (log ratio -0.25) | 1.05e+10 at 10^10.70, -0.25, 4.79 | 2.55e+10 at 10^11.20, -0.5 |  |  |
| R20 | G7 | 10 | M_atm < M_sol | 10^11.44 GeV [11.406, 11.438] at 2.125, 2.25, 2.375 | T_RH,min on coarse-only pairs 7.50e+13 | 7.13e+13 at 10^11.70, +1.875, 0.01 | - | **pass** (pass / fail) | pass |
|  |  | 10 | M_sol < M_atm | 10^10.09 GeV [10.062, 10.094] at -1 |  | 1.18e+10 at 10^10.40, -0.5, 2.13 | 1.51e+10 at 10^10.75, -0.5 |  |  |
| R21 | G7 | 10 | M_sol < M_atm | 10^10.06 GeV [10.031, 10.062] at -1, -0.75 |  | 7.20e+09 at 10^10.20, -0.5, 2.20 | 7.94e+09 at 10^10.35, -0.5 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R22 | G7 | 10 | M_sol < M_atm | 10^9.91 GeV [9.875, 9.906] at -1 | T_RH,min next to the excluded window (log ratio -0.375); T_RH,min on coarse-only pairs 6.43e+09 | 6.42e+09 at 10^10.25, -0.375, 2.77 | 7.45e+09 at 10^10.50, -0.375 | **pass** (pass / pass) | pass |
|  |  |  | M_atm < M_sol | fails (phase 2) |  |  |  |  |  |
| R23 | G7 | 10 | M_atm < M_sol | 10^11.81 GeV [11.781, 11.812] at 0.875, 1 |  | 1.26e+12 at 10^11.90, +0.75, 0.63 | 4.62e+12 at 10^11.50, +0.75 | fail (fail / fail) | pass |
|  |  |  | M_sol < M_atm | fails (phase 2) |  |  |  |  |  |

## Compute and problems

Solves: 35974; solver CPU 27735 s (7.70 core-hours), excluding the A5 reproduction.

Problems: no failed solves, no non-perturbative bisection points

