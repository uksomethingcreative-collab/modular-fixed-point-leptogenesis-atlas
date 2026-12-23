# Fit stage: goodness of fit, fit regions and JUNO cuts (PLAN Section 3, amendments A8 and A9)

Written by the fitter, 22 December 2026, with `pipeline/fit/` (`nufit.py`, `rowmodels.py`, `fit.py`, `run_rows.py`, `write_outputs.py`). Machine-readable copy, with every row's benchmark parameters and Yhat, its four extreme points and its 16 Latin-hypercube points: `models/fit.json`. No leptogenesis was run and no gate leptogenesis number was read.

*Results seen when written:* the registry (admission, pre-screen), the rulings, PLAN amendments A1-A9, and the provisional NuFIT 7.0 fit stage that A9 replaces; no leptogenesis result of any atlas model.

## Data

- **NuFIT 7.0** (arXiv:2612.27390, A8), tables `papers/nufit/v70/v70.release-TByes-{NO,IO}.txt.xz` (with tabulated SK atmospheric data, the default). The 1D projections T13, T23, DCP, DMS (log10 Δm²₂₁/eV²) and DMA (Δm²₃₁ for NO, Δm²₃₂ for IO, 10⁻³ eV²) are used, interpolated with monotone cubics. Hashes in `papers/MANIFEST.md` (checked).
- **JUNO in NuFIT 7.0:** the JUNO 207.2-day spectrum (156 data points) is in the global fit (paper Sec. 1, Sec. 3, App. A), both in the "12" sector and, through RMBL+J, in Δm²₃ℓ and the mass-ordering preference. So the Δm²₂₁ and Δm²₃ℓ profiles and the NO-IO offset used here contain JUNO data. The 7.0 θ₁₂ profile (which also contains it) is not used.
- **NuFIT 6.0 sin²θ₁₂ profile (A9):** `papers/nufit/v60/v60.release-TByes-{NO,IO}.txt.xz`, section "T12 projection" (solar plus KamLAND, before JUNO), for the point's ordering, minus that profile's own minimum (the 6.0 IO profile carries the 6.0 IO−NO offset, 6.075). Hashes re-checked against `papers/MANIFEST.md`.
- **NO-IO offset:** Δχ²(IO−NO) = 14.229, the common minimum of all IO 1D profiles in the TByes-IO table; the paper quotes 14.2 (abstract; Table 2, "with ATM-tables"). For IO points the offset is removed from each of the five NuFIT 7.0 profiles and added once; the 6.0 θ₁₂ term carries no offset.
- **χ²** = sum of six 1D profiles: NuFIT 7.0 sin²θ₁₃, sin²θ₂₃, δ, Δm²₂₁, Δm²₃ℓ, and NuFIT 6.0 sin²θ₁₂ (A9). An approximation to the full fit, PLAN Section 3.

3σ ranges (Δχ² ≤ 9 from each ordering's own minimum), from the profiles. The five 7.0 ranges agree with the 7.0 paper's Table 2 ("with ATM-tables") to its printed digits; the 6.0 sin²θ₁₂ range agrees with NuFIT 6.0 (0.275 → 0.345). The NuFIT 7.0 sin²θ₁₂ range (with JUNO) is shown for information only:

| Ordering | sin²θ₁₃ | sin²θ₂₃ | δ (°) | Δm²₂₁ (10⁻⁵ eV²) | Δm²₃ℓ (10⁻³ eV²) | sin²θ₁₂ (NuFIT 6.0, in χ² and cut) | sin²θ₁₂ (NuFIT 7.0, not used) |
|---|---|---|---|---|---|---|---|
| NO | 0.02065 → 0.02398 | 0.4422 → 0.5791 | [128.0, 360) ∪ [0, 5.6] | 7.239 → 7.662 | 2.4619 → 2.5510 | 0.2749 → 0.3447 | 0.2874 → 0.3210 |
| IO | 0.02086 → 0.02405 | 0.4461 → 0.5811 | [207.3, 335.1] | 7.227 → 7.653 | -2.5555 → -2.4346 | 0.2749 → 0.3447 | 0.2871 → 0.3208 |

## Method (PLAN Section 3)

- **Re-minimisation** over each row's own light-neutrino fit parameters (its lead case's printed inputs; free heavy ratios do not enter), under the row's admitted convention element, from the admitted benchmark (Nelder-Mead, Powell, Nelder-Mead, then 8 seeded perturbed restarts; a local minimisation from the paper's point, as the plan says). Benchmark = paper point if χ²(paper) − χ²_min ≤ 9, else our minimum ("re-fitted").
- **Absolute fit cut** at our best fit: each of the six observables (the five 7.0 ones and, A9, sin²θ₁₂ from 6.0) inside its 3σ range above.
- **Fit region** Δχ² ≤ 9 from the row's own minimum. The extremes of sin²θ₁₂ and δ, and of each parameter (the bounding box), by constrained optimisation (SLSQP with 9 − Δχ² ≥ 0 from several starts, then a penalised Nelder-Mead polish; best feasible point kept). δ is unwrapped around its value at the minimum; its range is printed as [from, to] going upward through the region. Periodic parameters (eta, period 2; the angles θ, α₁, α₂, period 360°) are treated as periodic: the χ² wraps them, and the region is searched within one period centred on the minimum; a region that fills the whole period is reported as "full period". Other bounds: positive scales ×/÷ 1000, couplings ± max(20|y|, 10). A box edge on a non-periodic bound is flagged.
- **16 Latin-hypercube points** per row: `scipy.stats.qmc.LatinHypercube(d, seed=numpy.random.default_rng(20261223 + i))`, batches of 64 over the bounding box scanned in order, the first 16 with Δχ² ≤ 9 kept. The sin²θ₁₂ and δ extremes were then re-optimised from the kept points as extra starts.
- **JUNO primary:** pass if [min, max] sin²θ₁₂ over the region overlaps 0.3092 ± 3 × 0.0087 = [0.2831, 0.3353]. **Secondary:** 0.3036 ± 3 × 0.0064 = [0.2844, 0.3228]. Pulls: at the benchmark, and of the region interval (0 if it contains the central value). "Differs" marks rows whose pass status differs between the two.
- **Lean mode** (PLAN Section 10): fails the fit cut, fails the JUNO primary cut, or low predictivity.
- **Paper-fit rows** (R04, R07, R08): the paper's quoted low-scale predictions, one point (no re-fit, region or LHS points).

### Readings made by the fitter (for the coordinator)

1. **Census index for the seed.** `CENSUS.md` lists papers, not cases. Index i = 0-based position of the row's lead case among all 93 registry cases, ordered by the paper order of `CENSUS.md` Section 1 (arXiv-id order), then registry order within a paper. R59a and R59b share one case and so one seed.
2. **1812.05620 (R64):** the admission builder normalises m_ν to the paper's Δm²₃₁, so the overall size of (y, y₁, y₂, y₃) is an exact flat direction of the χ² (checked: unchanged under y_i → λ y_i). y is held at the paper's −1.28 and the overall scale is a fit parameter (`scale`, 1 at the paper's point): four free parameters (y₁, y₂, y₃, scale), matching the registry's count. The registry's low-predictivity flag is kept as it is.
3. **R59b** (I10, P132 conj U_l*): `registry.json` stores only the first class's R5 benchmark; the second class's was recomputed with the registrar's own `_r5_benchmark` and reproduces the stored R59b Yhat exactly.
4. **G2 region rows (R09, R10):** the TM1 parametrisation of `atlas.g2_g3` (θ_R, α₁, α₂, Δm²₂₁, Δm²₃₁), normal ordering only (the sum-rule solver is written for NO), from the registry's representative point. Both rows are zero at tree level.
5. **R08 (2103.02633, paper-fit):** the paper quotes no low-scale splittings; its printed fit inputs Δm²₂₁ = 7.073, Δm²₃₁ = 2.506 (Eqs. 40-41) are used. R07: Δm² from the quoted m₂, m₃ with m₁ = 0.
6. **R09, R10 have no paper best fit** (region-validated papers): their "paper point" is the registry's representative point (a reproducer choice), and the re-fit rule is applied to it in the same way.
7. **Region extremes, robustness steps.** A first pass with local optimisers only showed that, for the 4- and 5-parameter rows, region points existed outside the optimised box (for 2107.04042 IO, a separate branch reaching sin²θ₁₂ = 0.66). The final run therefore adds, for every target (each parameter's min and max, and the sin²θ₁₂ and δ extremes): a seeded differential-evolution search over the optimiser bounds with the constraint Δχ² ≤ 9, polished by the local constrained optimiser; cross-starts (every target re-optimised from every extreme point found); and seeded probe points used as extra starts until none lies beyond the extremes. These steps are optimisation, as the plan requires; they only supply better starting points. A disconnected region can still in principle hide a branch.
8. Every start point was checked to reproduce the registry Yhat (m_ν agrees to machine precision for all 65 rows).

## Results

χ²(paper) is at the admitted benchmark; Δ = χ²(paper) − χ²_min. Fit cut: failing observables listed. Pull P / S = against the primary (0.3092 ± 0.0087) / secondary (0.3036 ± 0.0064) value, at the benchmark; "reg" = of the region interval. Run: whether the row goes to leptogenesis at all (registry; zero-at-tree-level rows do not).

| Row | Lead case | χ²_min | χ²(paper) (Δ) | Re-fitted | Fit cut | sin²θ₁₂ bench | sin²θ₁₂ range | δ range (°) | JUNO prim. | JUNO sec. | Pull P bench / reg | Pull S bench / reg | Differs | LP | Lean mode | LHS kept / drawn | Run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 2211.00654_CSD(1+sqrt6)_SK | 7.96 | 12.69 (4.73) | no | pass | 0.3178 | [0.3167, 0.3186] | [253.5, 262.9] | pass | pass | +0.99 / +0.86 | +2.23 / +2.05 |  | no | no | 16 / 447 | yes |
| R02 | 2211.00654_CSD(1-sqrt6)_SK | 4.36 | 28.38 (24.02) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 314 | yes |
| R03 | 2304.05958_CSD(1-sqrt6)_noSK | 4.36 | 19.78 (15.42) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 104 | yes |
| R04 | 2312.09010_natural | 5.52 | — (paper-fit) | no | pass | 0.3182 | 0.3182 (point) | 284.0 (point) | pass | pass | +1.04 / +1.04 | +2.28 / +2.28 |  | no | no | — | yes |
| R05 | 2601.09598_S4p_A | 4.36 | 26.85 (22.49) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 294 | yes |
| R06 | 2601.09598_S4p_B | 7.96 | 17.01 (9.05) | yes | pass | 0.3177 | [0.3167, 0.3186] | [253.5, 262.9] | pass | pass | +0.97 / +0.86 | +2.20 / +2.05 |  | no | no | 16 / 288 | yes |
| R07 | 2103.16311 | 6.99 | — (paper-fit) | no | pass | 0.3040 | 0.3040 (point) | 197.0 (point) | pass | pass | -0.60 / -0.60 | +0.07 / +0.07 |  | yes | yes (low predictivity) | — | yes |
| R08 | 2103.02633 | 33.68 | — (paper-fit) | no | FAIL (Dm21) | 0.3184 | 0.3184 (point) | 285.6 (point) | pass | pass | +1.06 / +1.06 | +2.32 / +2.32 |  | yes | yes (fit cut, low predictivity) | — | no (zero at tree level) |
| R09 | 1908.02770 | 3.18 | 13.99 (10.81) | yes | pass | 0.3181 | [0.3169, 0.3193] | [255.1, 290.1] | pass | pass | +1.02 / +0.89 | +2.26 / +2.09 |  | yes | yes (low predictivity) | 16 / 64834 | no (zero at tree level) |
| R10 | 2511.16348-C | 3.18 | 4.67 (1.49) | no | pass | 0.3181 | [0.3169, 0.3193] | [255.1, 290.1] | pass | pass | +1.03 / +0.89 | +2.27 / +2.09 |  | yes | yes (low predictivity) | 16 / 54288 | no (zero at tree level) |
| R11 | 1906.02208 | 3.86 | 16.43 (12.57) | yes | pass | 0.3181 | [0.3169, 0.3193] | [254.8, 290.5] | pass | pass | +1.02 / +0.89 | +2.26 / +2.08 |  | yes | yes (low predictivity) | 16 / 6843581 | yes |
| R12 | 2107.04042_NO | 8.94 | 16.67 (7.73) | no | pass | 0.3409 | [0.3404, 0.3415] | [220.6, 300.6] | FAIL | FAIL | +3.64 / +3.58 | +5.83 / +5.74 |  | yes | yes (JUNO primary, low predictivity) | 16 / 7008342 | no (zero at tree level) |
| R13 | 2107.04042_IO | 23.31 | 25.96 (2.65) | no | pass | 0.3410 | [0.3404, 0.3415] | [225.3, 300.0] | FAIL | FAIL | +3.65 / +3.59 | +5.84 / +5.76 |  | yes | yes (JUNO primary, low predictivity) | 16 / 974091 | no (zero at tree level) |
| R14 | 1910.03460_S4_A | 21.43 | 25.51 (4.08) | no | FAIL (sin2t23) | 0.3179 | [0.3164, 0.3185] | [287.3, 296.2] | pass | pass | +0.99 / +0.83 | +2.23 / +2.01 |  | no | yes (fit cut) | 16 / 226 | yes |
| R15 | 2601.09598_A5_I | 3.14 | 9.83 (6.69) | no | pass | 0.2950 | [0.2938, 0.2962] | [245.5, 251.9] | pass | pass | -1.63 / -1.49 | -1.35 / -1.16 |  | no | no | 16 / 108 | yes |
| R16 | 2601.09598_A5_II | 0.38 | 4.13 (3.74) | no | pass | 0.3047 | [0.3036, 0.3059] | [181.7, 186.0] | pass | pass | -0.52 / -0.38 | +0.17 / +0.00 |  | no | no | 16 / 55 | yes |
| R17 | 2601.09598_A5_III | 1.11 | 6.09 (4.98) | no | pass | 0.3044 | [0.3031, 0.3055] | [173.6, 210.6] | pass | pass | -0.55 / -0.42 | +0.13 / +0.00 |  | no | no | 16 / 992 | yes |
| R18 | 2601.09598_A5_IV | 5.33 | 10.98 (5.65) | no | pass | 0.3032 | [0.3020, 0.3043] | [258.0, 259.7] | pass | pass | -0.69 / -0.56 | -0.06 / +0.00 |  | no | no | 16 / 43 | yes |
| R19 | 2601.09598_A5_V | 5.36 | 8.35 (2.99) | no | pass | 0.2947 | [0.2937, 0.2961] | [288.2, 295.0] | pass | pass | -1.66 / -1.51 | -1.39 / -1.18 |  | no | no | 16 / 82 | yes |
| R20 | 2601.09598_A5_VI | 3.20 | 9.09 (5.89) | no | pass | 0.3032 | [0.3020, 0.3044] | [280.4, 282.0] | pass | pass | -0.69 / -0.56 | -0.06 / +0.00 |  | no | no | 16 / 36 | yes |
| R21 | 2601.09598_A5_VII | 4.36 | 8.17 (3.81) | no | pass | 0.3044 | [0.3032, 0.3055] | [329.4, 5.7] | pass | pass | -0.55 / -0.42 | +0.13 / +0.00 |  | no | no | 16 / 1634 | yes |
| R22 | 2601.09598_A5_VIII | 6.90 | 14.00 (7.10) | no | pass | 0.3055 | [0.3042, 0.3064] | [215.3, 216.5] | pass | pass | -0.43 / -0.32 | +0.30 / +0.09 |  | no | no | 16 / 61 | yes |
| R23 | 2601.09598_A5_IX | 8.21 | 12.30 (4.09) | no | pass | 0.3045 | [0.3031, 0.3055] | [353.6, 30.2] | pass | pass | -0.54 / -0.43 | +0.14 / +0.00 |  | no | no | 16 / 1300 | yes |
| R24 | 2601.09598_A5_X | 13.31 | 17.78 (4.48) | no | FAIL (sin2t12) | 0.2691 | [0.2679, 0.2704] | [139.3, 221.7] | FAIL | FAIL | -4.61 / -4.46 | -5.39 / -5.19 |  | no | yes (fit cut, JUNO primary) | 16 / 142 | yes |
| R25 | 2601.09598_A5_XI | 11.58 | 17.35 (5.77) | no | pass | 0.3288 | [0.3277, 0.3299] | [269.8, 273.7] | pass | FAIL | +2.25 / +2.13 | +3.93 / +3.77 | yes | no | no | 16 / 104 | yes |
| R26 | 2601.09598_A5_XII | 6.21 | 10.71 (4.51) | no | pass | 0.3288 | [0.3275, 0.3298] | [266.6, 270.6] | pass | FAIL | +2.25 / +2.11 | +3.94 / +3.74 | yes | no | no | 16 / 67 | yes |
| R27 | 2601.09598_A5_XIII | 17.39 | 20.28 (2.89) | no | FAIL (sin2t12) | 0.2693 | [0.2679, 0.2705] | [318.2, 322.3] | FAIL | FAIL | -4.59 / -4.45 | -5.36 / -5.18 |  | no | yes (fit cut, JUNO primary) | 16 / 119 | yes |
| R28 | 2601.09598_A5_XIV | 10.81 | 13.93 (3.13) | no | pass | 0.3338 | [0.3329, 0.3346] | [237.4, 248.0] | pass | FAIL | +2.83 / +2.72 | +4.72 / +4.57 | yes | no | no | 16 / 128 | yes |
| R29 | 2607.07865_N1 | 3.87 | 5.69 (1.82) | no | pass | 0.3181 | [0.3170, 0.3192] | [277.8, 285.0] | pass | pass | +1.02 / +0.89 | +2.26 / +2.09 |  | no | no | 16 / 185 | yes |
| R30 | 2607.07865_N2 | 5.64 | 6.75 (1.11) | no | pass | 0.3179 | [0.3168, 0.3190] | [255.8, 262.6] | pass | pass | +1.00 / +0.88 | +2.23 / +2.07 |  | no | no | 16 / 213 | yes |
| R31 | 2607.07865_N3 | 8.85 | 18.71 (9.86) | yes | pass | 0.3186 | [0.3175, 0.3195] | [254.0, 261.3] | pass | pass | +1.07 / +0.95 | +2.34 / +2.17 |  | no | no | 16 / 284 | yes |
| R32 | 2607.07865_N4 | 4.58 | 9.93 (5.35) | no | pass | 0.3182 | [0.3172, 0.3193] | [279.7, 287.1] | pass | pass | +1.03 / +0.91 | +2.27 / +2.12 |  | no | no | 16 / 195 | yes |
| R33 | 2607.07865_N5 | 3.86 | 5.27 (1.41) | no | pass | 0.3178 | [0.3170, 0.3192] | [278.1, 282.7] | pass | pass | +0.99 / +0.89 | +2.22 / +2.09 |  | no | no | 16 / 68 | yes |
| R34 | 2607.07865_N6 | 5.26 | 7.58 (2.32) | no | pass | 0.3181 | [0.3171, 0.3194] | [257.6, 262.2] | pass | pass | +1.03 / +0.91 | +2.27 / +2.11 |  | no | no | 16 / 91 | yes |
| R35 | 2607.07865_N7 | 7.96 | 10.91 (2.96) | no | pass | 0.3177 | [0.3167, 0.3186] | [253.5, 262.9] | pass | pass | +0.98 / +0.86 | +2.20 / +2.05 |  | no | no | 16 / 337 | yes |
| R36 | 2607.07865_N8 | 4.36 | 6.93 (2.57) | no | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.24 / +2.08 |  | no | no | 16 / 315 | yes |
| R37 | 2607.07865_N9 | 2.98 | 3.62 (0.64) | no | pass | 0.3001 | [0.2989, 0.3013] | [162.9, 165.2] | pass | pass | -1.05 / -0.90 | -0.55 / -0.35 |  | no | no | 16 / 63 | yes |
| R38 | 2607.07865_N10 | 1.33 | 4.12 (2.79) | no | pass | 0.3003 | [0.2989, 0.3013] | [194.8, 197.1] | pass | pass | -1.03 / -0.91 | -0.52 / -0.36 |  | no | no | 16 / 75 | yes |
| R39 | 2607.07865_N11 | 5.54 | 6.10 (0.56) | no | pass | 0.3151 | [0.3142, 0.3164] | [237.7, 244.2] | pass | pass | +0.68 / +0.58 | +1.80 / +1.66 |  | no | no | 16 / 87 | yes |
| R40 | 2607.07865_N12 | 2.90 | 4.49 (1.59) | no | pass | 0.3122 | [0.3111, 0.3135] | [156.1, 162.7] | pass | pass | +0.35 / +0.22 | +1.35 / +1.18 |  | no | no | 16 / 78 | yes |
| R41 | 2607.07865_N13 | 0.60 | 2.41 (1.81) | no | pass | 0.3122 | [0.3111, 0.3134] | [197.4, 204.1] | pass | pass | +0.34 / +0.22 | +1.34 / +1.17 |  | no | no | 16 / 89 | yes |
| R42 | 2607.07865_N14 | 4.28 | 6.12 (1.83) | no | pass | 0.3240 | [0.3230, 0.3253] | [256.5, 261.9] | pass | FAIL | +1.70 / +1.59 | +3.19 / +3.03 | yes | no | no | 16 / 121 | yes |
| R43 | 2607.07865_N15 | 6.88 | 15.95 (9.07) | yes | pass | 0.3242 | [0.3231, 0.3254] | [278.4, 283.8] | pass | FAIL | +1.73 / +1.60 | +3.22 / +3.05 | yes | no | no | 16 / 101 | yes |
| R44 | 2607.07865_N16 | 1.09 | 9.98 (8.89) | no | pass | 0.3150 | [0.3142, 0.3165] | [186.2, 187.6] | pass | pass | +0.67 / +0.57 | +1.78 / +1.66 |  | no | no | 16 / 105 | yes |
| R45 | 2607.07865_N17 | 1.79 | 3.07 (1.28) | no | pass | 0.3153 | [0.3142, 0.3165] | [172.4, 173.8] | pass | pass | +0.70 / +0.57 | +1.83 / +1.66 |  | no | no | 16 / 110 | yes |
| R46 | 2607.07865_N18 | 8.27 | 10.88 (2.61) | no | pass | 0.3067 | [0.3058, 0.3079] | [292.9, 300.6] | pass | pass | -0.29 / -0.15 | +0.48 / +0.34 |  | no | no | 16 / 178 | yes |
| R47 | 2607.07865_N19 | 1.87 | 2.87 (1.00) | no | pass | 0.3063 | [0.3055, 0.3078] | [240.0, 248.2] | pass | pass | -0.33 / -0.17 | +0.43 / +0.30 |  | no | no | 16 / 179 | yes |
| R48 | 2607.07865_N20 | 4.93 | 6.91 (1.98) | no | pass | 0.2925 | [0.2913, 0.2937] | [244.6, 247.8] | pass | pass | -1.92 / -1.78 | -1.74 / -1.54 |  | no | no | 16 / 99 | yes |
| R49 | 2607.07865_N21 | 5.06 | 6.84 (1.79) | no | pass | 0.2924 | [0.2913, 0.2937] | [292.3, 295.5] | pass | pass | -1.94 / -1.78 | -1.76 / -1.54 |  | no | no | 16 / 80 | yes |
| R50 | 2607.07865_I1 | 24.05 | 31.09 (7.04) | no | pass | 0.3151 | [0.2749, 0.3447] | [281.2, 282.3] | pass | pass | +0.68 / +0.00 | +1.80 / +0.00 |  | no | no | 16 / 38 | yes |
| R51 | 2607.07865_I2 | 24.64 | 33.69 (9.04) | yes | pass | 0.3080 | [0.2749, 0.3447] | [257.7, 258.8] | pass | pass | -0.14 / +0.00 | +0.68 / +0.00 |  | no | no | 16 / 41 | yes |
| R52 | 2607.07865_I3 | 24.27 | 48.81 (24.54) | yes | pass | 0.3100 | [0.2750, 0.3448] | [287.0, 288.1] | pass | pass | +0.09 / +0.00 | +1.00 / +0.00 |  | no | no | 16 / 45 | yes |
| R53 | 2607.07865_I4 | 21.28 | 22.75 (1.47) | no | pass | 0.3100 | [0.2811, 0.3494] | [209.2, 235.4] | pass | pass | +0.09 / +0.00 | +0.99 / +0.00 |  | no | no | 16 / 152 | yes |
| R54 | 2607.07865_I5 | 21.18 | 37.41 (16.22) | yes | pass | 0.3123 | [0.2817, 0.3494] | [304.6, 330.5] | pass | pass | +0.36 / +0.00 | +1.36 / +0.00 |  | no | no | 16 / 69 | yes |
| R55 | 2607.07865_I6 | 25.48 | 348.32 (322.84) | yes | pass | 0.3101 | [0.2752, 0.3451] | [243.6, 246.5] | pass | pass | +0.10 / +0.00 | +1.01 / +0.00 |  | no | no | 16 / 49 | yes |
| R56 | 2607.07865_I7 | 23.78 | 278.85 (255.06) | yes | pass | 0.3078 | [0.2749, 0.3447] | [281.4, 284.2] | pass | pass | -0.16 / +0.00 | +0.65 / +0.00 |  | no | no | 16 / 46 | yes |
| R57 | 2607.07865_I8 | 24.00 | 58.58 (34.58) | yes | pass | 0.3101 | [0.2751, 0.3450] | [293.5, 296.4] | pass | pass | +0.10 / +0.00 | +1.01 / +0.00 |  | no | no | 16 / 46 | yes |
| R58 | 2607.07865_I9 | 29.05 | 398.61 (369.56) | yes | pass | 0.3043 | [0.2730, 0.3418] | [204.7, 349.5] | pass | pass | -0.57 / +0.00 | +0.10 / +0.00 |  | no | no | 16 / 1685 | yes |
| R59a | 2607.07865_I10 | 29.05 | 2694.94 (2665.89) | yes | pass | 0.3043 | [0.2730, 0.3418] | [204.7, 349.5] | pass | pass | -0.57 / +0.00 | +0.10 / +0.00 |  | no | no | 16 / 2467 | if ambiguous |
| R59b | 2607.07865_I10 | 28.14 | 80.57 (52.43) | yes | pass | 0.3041 | [0.2727, 0.3413] | [190.8, 335.3] | pass | pass | -0.58 / +0.00 | +0.08 / +0.00 |  | no | no | 16 / 2467 | if ambiguous |
| R60 | 2607.07865_I11 | 23.97 | 34.82 (10.84) | yes | pass | 0.3050 | [0.2748, 0.3445] | [255.8, 258.6] | pass | pass | -0.48 / +0.00 | +0.22 / +0.00 |  | no | no | 16 / 39 | yes |
| R61 | 2607.07865_I12 | 36.51 | 60.10 (23.59) | yes | pass | 0.3341 | [0.3286, 0.3619] | [186.2, 237.4] | pass | FAIL | +2.86 / +2.23 | +4.77 / +3.90 | yes | no | no | 16 / 84 | yes |
| R62 | 2607.07865_I13 | 31.35 | 34.59 (3.24) | no | FAIL (sin2t23) | 0.3046 | [0.2735, 0.3426] | [325.1, 331.2] | pass | pass | -0.53 / +0.00 | +0.16 / +0.00 |  | no | yes (fit cut) | 16 / 61 | yes |
| R63 | 2607.07865_I14 | 22.82 | 26.28 (3.46) | no | pass | 0.3045 | [0.2737, 0.3428] | [208.8, 214.9] | pass | pass | -0.54 / +0.00 | +0.15 / +0.00 |  | no | no | 16 / 53 | yes |
| R64 | 1812.05620_fit1 | 3.44 | 7.27 (3.82) | no | pass | 0.3081 | [0.2749, 0.3447] | [270.0, 270.0] | pass | pass | -0.13 / +0.00 | +0.70 / +0.00 |  | no | no | 16 / 352 | yes |

## Counts

Of 65 rows (63 admitted + 2 convention-ambiguous): fit cut passed 60; JUNO primary passed 61; JUNO secondary passed 55; both fit cut and JUNO primary 58.
Of the 58 rows to run (admitted, not zero at tree level): fit cut 54, JUNO primary 56, both 54; not in lean mode 52.

- Re-fitted (paper point more than Δχ² = 9 from our minimum): R02, R03, R05, R06, R09, R11, R31, R43, R51, R52, R54, R55, R56, R57, R58, R59a, R59b, R60, R61.
- Lean mode: R07 (low predictivity), R08 (fit cut, low predictivity), R09 (low predictivity), R10 (low predictivity), R11 (low predictivity), R12 (JUNO primary, low predictivity), R13 (JUNO primary, low predictivity), R14 (fit cut), R24 (fit cut, JUNO primary), R27 (fit cut, JUNO primary), R62 (fit cut).
- JUNO status differs between primary and secondary: R25, R26, R28, R42, R43, R61.
- Bounding-box edge on a non-periodic optimiser bound: none.
- Fit region filling the full period of a periodic parameter: R09 (th, a1, a2), R10 (th, a1, a2), R11 (th), R12 (th), R13 (th).
- Fit region reaching the other mass ordering (χ² evaluated with that ordering's profiles and offset): none.
- Refinement ended with probe points still beyond the optimised extremes (extremes may be underestimated): none.
- Region too thin for the plan's Latin-hypercube rejection draw (fewer than 16 points in 75 minutes of drawing; kept / drawn): none.

## θ₁₂ after A9

- Best fit outside the NuFIT 6.0 sin²θ₁₂ 3σ range (these fail the fit cut on sin2t12): R24 (0.269), R27 (0.269).
- Fit-region sin²θ₁₂ interval wider than 0.05: R50 [0.275, 0.345], R51 [0.275, 0.345], R52 [0.275, 0.345], R53 [0.281, 0.349], R54 [0.282, 0.349], R55 [0.275, 0.345], R56 [0.275, 0.345], R57 [0.275, 0.345], R58 [0.273, 0.342], R59a [0.273, 0.342], R59b [0.273, 0.341], R60 [0.275, 0.345], R62 [0.274, 0.343], R63 [0.274, 0.343], R64 [0.275, 0.345].

## Changes after the fit-stage referee (`referee/fit_stage_check.md` and the coordinator's ruling)

1. **Ordering restriction** (ruling on R13): every row is minimised, and its region taken, over points of its own mass ordering only (the ordering of its admitted benchmark). Only R13 had points of the other ordering; R13 was re-run in full.
2. **Branch-aware δ search:** δ is treated as periodic. For every target on a 5° grid round the circle, χ² + 100 (δ − t)² is minimised from the nearest known region point and from the previous target's solution. The covering arc of all region points found sets the δ reference, and the δ extremes are then re-optimised from the points near both ends. This is now part of `fit.py`. It was run as a check on every fitted row, started from its stored region points (`delta_check.py`). Rows whose arc reached more than 0.5° beyond the stored range were re-run in full with the same seeds.

δ check: 61 rows scanned; widened: R17, R21, R23, R24, R58, R59a, R59b.

| Row | δ range before | δ range now | χ²_min before → now | re-fitted before → now | LHS points redrawn |
|---|---|---|---|---|---|
| R13 | [221.0, 274.8] | [225.3, 300.0] | 23.31 → 23.31 | no → no | yes |
| R17 | [206.5, 210.6] | [173.6, 210.6] | 1.11 → 1.11 | no → no | yes |
| R21 | [329.4, 333.5] | [329.4, 5.7] | 4.36 → 4.36 | no → no | yes |
| R23 | [353.6, 357.8] | [353.6, 30.2] | 8.21 → 8.21 | no → no | yes |
| R24 | [217.7, 221.7] | [139.3, 221.7] | 13.31 → 13.31 | no → no | no |
| R58 | [204.7, 213.7] | [204.7, 349.5] | 29.05 → 29.05 | yes → yes | yes |
| R59a | [204.7, 213.7] | [204.7, 349.5] | 29.05 → 29.05 | yes → yes | yes |
| R59b | [326.3, 335.3] | [190.8, 335.3] | 28.14 → 28.14 | yes → yes | yes |

## Changes from the provisional NuFIT 7.0 run (before A9)

The provisional run (`models/FIT.md` in the commit before A9) used the five NuFIT 7.0 profiles only. Besides adding the NuFIT 6.0 θ₁₂ term and the sixth fit-cut observable, this run changed the technical handling: periodic parameters wrap (one period about the minimum), wider non-periodic bounds, R64's flat coupling direction removed, and an LHS cap of 75 minutes per row instead of 9.6 million draws.

Rows whose fit cut, JUNO primary/secondary, re-fitted flag or lean mode changed (cut, prim, sec, refit, lean):

- R06: refit no→yes
- R24: cut yes→no
- R27: cut yes→no
- R62: refit yes→no
- R63: refit yes→no

Totals over 65 rows (fit cut, JUNO primary, JUNO secondary, re-fitted, lean mode): provisional (62, 61, 55, 20, 11); now (60, 61, 55, 19, 11).

