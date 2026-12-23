# Independent referee check of the fit stage (PLAN Section 3, A8, A9)

Referee, 23 December 2026. I read `docs/PLAN.md` (Sections 2, 3, 10, Seeds, A1 to A9), `models/FIT.md`, `models/fit.json`, `models/REGISTRY.md`, `pipeline/fit/*.py` and `papers/MANIFEST.md` (NuFIT sections). I read no gate leptogenesis numbers. Scratch scripts are in `/tmp/fitref/` (`mychi2.py`, `chk1*.py` to `chk6.py`). They use only the pipeline's `RowModel` (parameters to m_ν). The parser, χ², optimisers and region searches are my own.

## 1. χ² from the raw tables

- **Parser:** I wrote my own parser for the 1D sections at the end of `v70/v70.release-TByes-{NO,IO}.txt.xz` and `v60/...TByes-{NO,IO}` (T12).
- **IO offset:** the minimum of every 7.0 IO profile is 14.22913, which agrees with Table 2 of 2612.27390 ("Inverted Ordering (Δχ² = 14.2)", with ATM tables). The 6.0 T12 minima are 0 for NO and 6.075 for IO. In the code the 7.0 offset enters once and the 6.0 term carries no offset. Agreed.
- **3σ ranges:** all five 7.0 ranges, for both orderings, match Table 2 "with ATM-tables" to the printed digits. For example, δ for NO is 128° to 366°, and for IO the range runs from −2.555 to −2.435. The 6.0 sin²θ₁₂ range, 0.2749 to 0.3447, matches 0.275 to 0.345 in Table 1 of 2410.05380 (IC24 with SK). Agreed.
- **χ² values:** I evaluated 1,370 stored points: every benchmark, minimum, extreme point and LHS point of all 65 rows.
  - With PCHIP interpolation, the largest difference from fit.json is 1.4e-10. The per-term values at our_min match to 1e-14.
  - Linear interpolation shifts χ² by up to 0.18 and a cubic spline by up to 0.07. Three re-fitted flags lie within 0.1 of the threshold: R06 (Δ = 9.05), R43 (9.07) and R51 (9.05). All three stay above 9 under every interpolation I tried.
- **Fit cut:** my own range test gives all 65 rows the same fit-cut verdict as fit.json. Agreed.

## 2. Independent re-minimisation and extremes (10 rows)

Method: Nelder-Mead and Powell from the paper point plus 30 perturbed restarts; a Metropolis walk that stays inside the region; COBYLA for the constrained extremes. I also ran a walk and Gaussian probes (3,000 to 20,000 points) for every fitted row.

- **Full agreement:** R01, R16, R12, R24, R25, R27, R43, R64 and R59b match fit.json in χ²_min, Δχ²(paper), the re-fitted flag, the sin²θ₁₂ range (to 1e-4) and both JUNO verdicts.
- **R13 (disagree):** I find a global minimum of χ² = 8.94 at a **normal-ordering** point, the same minimum as R12. The fitter has 23.31, which is the local IO minimum reached from the paper's point. On my minimum, Δχ²(paper) = 17.0, so R13 would be re-fitted (no → yes) and its benchmark moves to NO. fit.json itself contains R13 LHS points with Δχ² as low as −7.68. Its "minimum" is therefore not the minimum of its own region. The verdicts do not change: the fit cut passes, JUNO primary and secondary fail, the row stays in lean mode, and it is zero at tree level, so it is not run.
- **Missed δ branches (no verdict changes):** the stored δ ranges are too narrow on four rows. The sin²θ₁₂ ranges are unchanged, so JUNO is unaffected. The d_min/d_max extreme points, the bounding box and the 16 LHS points (which feed the Section 7 fit-dependent label) need redoing.

| Row | Stored δ range (°) | δ range found here (°) |
|---|---|---|
| R23 | [353.6, 357.8] | to 390.2 |
| R58 | [204.7, 213.7] | to 349.5 |
| R59a | [204.7, 213.7] | to 349.5 |
| R59b | [326.3, 335.3] | from 190.8 |

## 3. Seeds, LHS and lean mode

- **Census index:** I recomputed it from the paper order in CENSUS.md §1 and registry order within each paper. It matches every row, and seed = 20261223 + index throughout.
- **LHS selection:** I re-ran the selection rule (LatinHypercube with default_rng(seed), batches of 64 over the stored box, first 16 points with Δχ² ≤ 9) for R01, R16 and R64. It reproduces the stored points exactly, including the number drawn.
- **Lean mode and low predictivity:** lean mode equals (fit-cut fail OR JUNO-primary fail OR low predictivity) on all rows. Low predictivity equals ≥ 5 fitted parameters and agrees with the registry. Agreed.

## 4. Fitter's readings

| Reading | Ruling |
|---|---|
| 1. Census-index seeds | **R** (gate 4 should use the same ordering) |
| 2. R59b benchmark | **R**: the Yhat check gives 0.0, and the row is re-fitted anyway |
| 3. R64 flat direction | **R**: the direction is exactly flat (λ = 0.5, 2 and −1 checked); fixing y with a free scale spans the same mass matrices with 4 parameters |
| 4 to 6. Paper-fit and G2 rows | **R**: R08's Δm² inputs are the paper's own sample values; the row fails Dm21 but is not run |
| 7. Optimisation steps | **R**, but incomplete (see Section 2) |

**Needs Josh (A):** R13. Should a row labelled as an IO fit be minimised over both orderings? The global minimum is in NO and duplicates R12. The alternative is to restrict R13 to IO, which removes the NO points from its region. Either choice makes the χ² minimum consistent with the region.

## Coordinator's ruling on the R13 question (2026-12-22)
This is a reading, not an amendment. Referee ruling R4 (`referee/reproducer_rulings.md`) makes the NO and IO fits of
one model separate rows, and PLAN Section 3 evaluates the χ² "for the model's mass ordering". An IO row is therefore
minimised over IO points only, and its region excludes normal-ordering points, which belong to the NO row (R12).
R13 is re-minimised with that restriction.
