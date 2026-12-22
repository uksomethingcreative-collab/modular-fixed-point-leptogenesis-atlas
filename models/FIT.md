# Fit stage: goodness of fit, fit regions and JUNO cuts (PLAN Section 3, amendment A8)

Written by the fitter, 22 December 2026, with `pipeline/fit/` (`nufit.py`, `rowmodels.py`, `fit.py`, `run_rows.py`, `write_outputs.py`). Machine-readable copy, with every row's benchmark parameters and Yhat, its four extreme points and its 16 Latin-hypercube points: `models/fit.json`. No leptogenesis was run and no gate leptogenesis number was read.

*Results seen when written:* the registry (admission, pre-screen), the rulings, PLAN amendments A1-A8; no leptogenesis result of any atlas model.

## Data

- **NuFIT 7.0** (arXiv:2612.27390, A8), tables `papers/nufit/v70/v70.release-TByes-{NO,IO}.txt.xz` (with tabulated SK atmospheric data, the default). The 1D projections T13, T23, DCP, DMS (log10 Δm²₂₁/eV²) and DMA (Δm²₃₁ for NO, Δm²₃₂ for IO, 10⁻³ eV²) are used, interpolated with monotone cubics. Hashes in `papers/MANIFEST.md` (checked).
- **JUNO in NuFIT 7.0:** the JUNO 207.2-day spectrum (156 data points) is in the global fit (paper Sec. 1, Sec. 3, App. A), both in the "12" sector and, through RMBL+J, in Δm²₃ℓ and the mass-ordering preference. So the Δm²₂₁ and Δm²₃ℓ profiles and the NO-IO offset used here contain JUNO data; the θ₁₂ profile (which also contains it) is not in the χ².
- **NO-IO offset:** Δχ²(IO−NO) = 14.229, the common minimum of all IO 1D profiles in the TByes-IO table; the paper quotes 14.2 (abstract; Table 2, "with ATM-tables"). For IO points the offset is removed from each of the five profiles and added once.
- **χ²** = sum of the five 1D profiles (an approximation to the full fit, PLAN Section 3).

3σ ranges (Δχ² ≤ 9 from each ordering's own minimum), from the profiles; they agree with the paper's Table 2 ("with ATM-tables") to its printed digits:

| Ordering | sin²θ₁₃ | sin²θ₂₃ | δ (°) | Δm²₂₁ (10⁻⁵ eV²) | Δm²₃ℓ (10⁻³ eV²) | sin²θ₁₂ (not in χ²) |
|---|---|---|---|---|---|---|
| NO | 0.02065 → 0.02398 | 0.4422 → 0.5791 | [128.0, 360) ∪ [0, 5.6] | 7.239 → 7.662 | 2.4619 → 2.5510 | 0.2874 → 0.3210 |
| IO | 0.02086 → 0.02405 | 0.4461 → 0.5811 | [207.3, 335.1] | 7.227 → 7.653 | -2.5555 → -2.4346 | 0.2871 → 0.3208 |

## Method (PLAN Section 3)

- **Re-minimisation** over each row's own light-neutrino fit parameters (its lead case's printed inputs; free heavy ratios do not enter), under the row's admitted convention element, from the admitted benchmark (Nelder-Mead, Powell, Nelder-Mead, then 8 seeded perturbed restarts; a local minimisation from the paper's point, as the plan says). Benchmark = paper point if χ²(paper) − χ²_min ≤ 9, else our minimum ("re-fitted").
- **Absolute fit cut** at our best fit: each of the five observables inside its 3σ range above.
- **Fit region** Δχ² ≤ 9 from the row's own minimum. The extremes of sin²θ₁₂ and δ, and of each parameter (the bounding box), by constrained optimisation (SLSQP with 9 − Δχ² ≥ 0 from several starts, then a penalised Nelder-Mead polish; best feasible point kept). δ is unwrapped around its value at the minimum; its range is printed as [from, to] going upward through the region. The optimiser bounds (eta ± 1, angles ± 180°, positive scales ×/÷ 10) are recorded per row; a box edge on such a bound is flagged.
- **16 Latin-hypercube points** per row: `scipy.stats.qmc.LatinHypercube(d, seed=numpy.random.default_rng(20261223 + i))`, batches of 64 over the bounding box scanned in order, the first 16 with Δχ² ≤ 9 kept. The sin²θ₁₂ and δ extremes were then re-optimised from the kept points as extra starts.
- **JUNO primary:** pass if [min, max] sin²θ₁₂ over the region overlaps 0.3092 ± 3 × 0.0087 = [0.2831, 0.3353]. **Secondary:** 0.3036 ± 3 × 0.0064 = [0.2844, 0.3228]. Pulls: at the benchmark, and of the region interval (0 if it contains the central value). "Differs" marks rows whose pass status differs between the two.
- **Lean mode** (PLAN Section 10): fails the fit cut, fails the JUNO primary cut, or low predictivity.
- **Paper-fit rows** (R04, R07, R08): the paper's quoted low-scale predictions, one point (no re-fit, region or LHS points).

### Readings made by the fitter (for the coordinator)

1. **Census index for the seed.** `CENSUS.md` lists papers, not cases. Index i = 0-based position of the row's lead case among all 93 registry cases, ordered by the paper order of `CENSUS.md` Section 1 (arXiv-id order), then registry order within a paper. R59a and R59b share one case and so one seed.
2. **1812.05620 (R64):** the admission builder fixes the overall scale from the paper's Δm²₃₁; here the overall scale is a fit parameter (`scale`, 1 at the paper's point), since it is one of the model's own parameters. The registry's low-predictivity flag (4 free parameters) is kept as it is.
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
| R01 | 2211.00654_CSD(1+sqrt6)_SK | 7.26 | 11.97 (4.70) | no | pass | 0.3178 | [0.3167, 0.3186] | [253.5, 262.8] | pass | pass | +0.99 / +0.86 | +2.23 / +2.05 |  | no | no | 16 / 447 | yes |
| R02 | 2211.00654_CSD(1-sqrt6)_SK | 3.62 | 27.76 (24.14) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 314 | yes |
| R03 | 2304.05958_CSD(1-sqrt6)_noSK | 3.62 | 18.95 (15.33) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 104 | yes |
| R04 | 2312.09010_natural | 4.74 | — (paper-fit) | no | pass | 0.3182 | 0.3182 (point) | 284.0 (point) | pass | pass | +1.04 / +1.04 | +2.28 / +2.28 |  | no | no | — | yes |
| R05 | 2601.09598_S4p_A | 3.62 | 26.08 (22.46) | yes | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.25 / +2.08 |  | no | no | 16 / 294 | yes |
| R06 | 2601.09598_S4p_B | 7.26 | 16.26 (8.99) | no | pass | 0.3180 | [0.3167, 0.3186] | [253.5, 262.8] | pass | pass | +1.02 / +0.86 | +2.26 / +2.05 |  | no | no | 16 / 288 | yes |
| R07 | 2103.16311 | 6.96 | — (paper-fit) | no | pass | 0.3040 | 0.3040 (point) | 197.0 (point) | pass | pass | -0.60 / -0.60 | +0.07 / +0.07 |  | yes | yes (low predictivity) | — | yes |
| R08 | 2103.02633 | 32.87 | — (paper-fit) | no | FAIL (Dm21) | 0.3184 | 0.3184 (point) | 285.6 (point) | pass | pass | +1.06 / +1.06 | +2.32 / +2.32 |  | yes | yes (fit cut, low predictivity) | — | no (zero at tree level) |
| R09 | 1908.02770 | 2.43 | 13.20 (10.77) | yes | pass | 0.3181 | [0.3170, 0.3193] | [255.1, 290.2] | pass | pass | +1.02 / +0.89 | +2.26 / +2.09 |  | yes | yes (low predictivity) | 16 / 39193 | no (zero at tree level) |
| R10 | 2511.16348-C | 2.43 | 3.90 (1.47) | no | pass | 0.3181 | [0.3170, 0.3193] | [255.1, 290.2] | pass | pass | +1.03 / +0.89 | +2.27 / +2.09 |  | yes | yes (low predictivity) | 16 / 55952 | no (zero at tree level) |
| R11 | 1906.02208 | 3.10 | 15.67 (12.57) | yes | pass | 0.3181 | [0.3169, 0.3193] | [254.8, 290.5] | pass | pass | +1.02 / +0.89 | +2.26 / +2.08 |  | yes | yes (low predictivity) | 5 / 9600000 | yes |
| R12 | 2107.04042_NO | 1.58 | 9.34 (7.76) | no | pass | 0.3409 | [0.3404, 0.3415] | [220.6, 300.6] | FAIL | FAIL | +3.64 / +3.58 | +5.83 / +5.74 |  | yes | yes (JUNO primary, low predictivity) | 0 / 9600000 | no (zero at tree level) |
| R13 | 2107.04042_IO | 15.95 | 18.61 (2.66) | no | pass | 0.3410 | [0.3400, 0.6594] | full circle | FAIL | FAIL | +3.65 / +3.54 | +5.84 / +5.69 |  | yes | yes (JUNO primary, low predictivity) | 12 / 9600000 | no (zero at tree level) |
| R14 | 1910.03460_S4_A | 20.76 | 24.79 (4.03) | no | FAIL (sin2t23) | 0.3179 | [0.3164, 0.3185] | [287.3, 296.2] | pass | pass | +0.99 / +0.83 | +2.23 / +2.01 |  | no | yes (fit cut) | 16 / 226 | yes |
| R15 | 2601.09598_A5_I | 1.93 | 8.62 (6.69) | no | pass | 0.2950 | [0.2938, 0.2962] | [245.6, 252.0] | pass | pass | -1.63 / -1.50 | -1.35 / -1.16 |  | no | no | 16 / 108 | yes |
| R16 | 2601.09598_A5_II | 0.37 | 4.12 (3.75) | no | pass | 0.3047 | [0.3036, 0.3059] | [150.1, 186.0] | pass | pass | -0.52 / -0.38 | +0.17 / +0.00 |  | no | no | 16 / 1150 | yes |
| R17 | 2601.09598_A5_III | 1.09 | 6.07 (4.99) | no | pass | 0.3044 | [0.3031, 0.3055] | [173.6, 210.6] | pass | pass | -0.55 / -0.42 | +0.13 / +0.00 |  | no | no | 16 / 992 | yes |
| R18 | 2601.09598_A5_IV | 5.25 | 10.91 (5.66) | no | pass | 0.3032 | [0.3020, 0.3043] | [258.0, 259.7] | pass | pass | -0.69 / -0.56 | -0.06 / +0.00 |  | no | no | 16 / 43 | yes |
| R19 | 2601.09598_A5_V | 4.12 | 7.10 (2.98) | no | pass | 0.2947 | [0.2936, 0.2961] | [288.2, 294.9] | pass | pass | -1.66 / -1.51 | -1.39 / -1.18 |  | no | no | 16 / 82 | yes |
| R20 | 2601.09598_A5_VI | 3.12 | 9.01 (5.90) | no | pass | 0.3032 | [0.3020, 0.3043] | [280.4, 282.0] | pass | pass | -0.69 / -0.56 | -0.06 / +0.00 |  | no | no | 16 / 36 | yes |
| R21 | 2601.09598_A5_VII | 4.34 | 8.16 (3.82) | no | pass | 0.3044 | [0.3031, 0.3055] | [329.4, 5.7] | pass | pass | -0.55 / -0.42 | +0.13 / +0.00 |  | no | no | 16 / 1634 | yes |
| R22 | 2601.09598_A5_VIII | 6.90 | 14.00 (7.10) | no | pass | 0.3055 | [0.3042, 0.3064] | [143.9, 216.5] | pass | pass | -0.43 / -0.32 | +0.30 / +0.09 |  | no | no | 16 / 1248 | yes |
| R23 | 2601.09598_A5_IX | 8.20 | 12.29 (4.09) | no | pass | 0.3045 | [0.3031, 0.3055] | [353.6, 30.2] | pass | pass | -0.54 / -0.43 | +0.14 / +0.00 |  | no | no | 16 / 1300 | yes |
| R24 | 2601.09598_A5_X | 0.52 | 5.02 (4.50) | no | pass | 0.2691 | [0.2679, 0.2703] | [139.4, 221.6] | FAIL | FAIL | -4.61 / -4.47 | -5.39 / -5.20 |  | no | yes (JUNO primary) | 16 / 4696 | yes |
| R25 | 2601.09598_A5_XI | 8.48 | 14.26 (5.78) | no | pass | 0.3288 | [0.3277, 0.3300] | [269.8, 273.8] | pass | FAIL | +2.25 / +2.13 | +3.93 / +3.77 | yes | no | no | 16 / 104 | yes |
| R26 | 2601.09598_A5_XII | 3.15 | 7.62 (4.46) | no | pass | 0.3288 | [0.3276, 0.3298] | [266.5, 270.5] | pass | FAIL | +2.25 / +2.11 | +3.94 / +3.74 | yes | no | no | 16 / 79 | yes |
| R27 | 2601.09598_A5_XIII | 4.66 | 7.66 (3.01) | no | pass | 0.2693 | [0.2679, 0.2704] | [318.2, 322.3] | FAIL | FAIL | -4.59 / -4.46 | -5.36 / -5.19 |  | no | yes (JUNO primary) | 16 / 116 | yes |
| R28 | 2601.09598_A5_XIV | 6.18 | 9.28 (3.10) | no | pass | 0.3338 | [0.3329, 0.3346] | [237.3, 247.9] | pass | FAIL | +2.83 / +2.72 | +4.72 / +4.57 | yes | no | no | 16 / 128 | yes |
| R29 | 2607.07865_N1 | 3.12 | 4.94 (1.82) | no | pass | 0.3181 | [0.3170, 0.3192] | [277.8, 285.1] | pass | pass | +1.02 / +0.89 | +2.26 / +2.09 |  | no | no | 16 / 185 | yes |
| R30 | 2607.07865_N2 | 4.91 | 6.02 (1.11) | no | pass | 0.3179 | [0.3168, 0.3190] | [255.8, 262.6] | pass | pass | +1.00 / +0.88 | +2.23 / +2.07 |  | no | no | 16 / 213 | yes |
| R31 | 2607.07865_N3 | 8.02 | 17.94 (9.92) | yes | pass | 0.3186 | [0.3175, 0.3196] | [254.1, 261.3] | pass | pass | +1.08 / +0.95 | +2.34 / +2.17 |  | no | no | 16 / 284 | yes |
| R32 | 2607.07865_N4 | 3.81 | 9.16 (5.35) | no | pass | 0.3182 | [0.3172, 0.3193] | [279.7, 287.1] | pass | pass | +1.03 / +0.91 | +2.27 / +2.12 |  | no | no | 16 / 195 | yes |
| R33 | 2607.07865_N5 | 3.11 | 4.56 (1.45) | no | pass | 0.3178 | [0.3170, 0.3193] | [278.1, 282.7] | pass | pass | +0.99 / +0.89 | +2.22 / +2.09 |  | no | no | 16 / 68 | yes |
| R34 | 2607.07865_N6 | 4.49 | 6.82 (2.33) | no | pass | 0.3181 | [0.3171, 0.3194] | [257.6, 262.2] | pass | pass | +1.03 / +0.91 | +2.27 / +2.12 |  | no | no | 16 / 91 | yes |
| R35 | 2607.07865_N7 | 7.26 | 10.21 (2.95) | no | pass | 0.3177 | [0.3167, 0.3186] | [253.5, 262.8] | pass | pass | +0.98 / +0.86 | +2.20 / +2.05 |  | no | no | 16 / 337 | yes |
| R36 | 2607.07865_N8 | 3.62 | 6.20 (2.58) | no | pass | 0.3180 | [0.3169, 0.3190] | [278.2, 288.8] | pass | pass | +1.01 / +0.89 | +2.24 / +2.08 |  | no | no | 16 / 315 | yes |
| R37 | 2607.07865_N9 | 2.60 | 3.23 (0.64) | no | pass | 0.3001 | [0.2989, 0.3013] | [162.9, 165.2] | pass | pass | -1.05 / -0.91 | -0.55 / -0.36 |  | no | no | 16 / 63 | yes |
| R38 | 2607.07865_N10 | 0.95 | 3.75 (2.80) | no | pass | 0.3003 | [0.2989, 0.3013] | [194.8, 197.1] | pass | pass | -1.03 / -0.91 | -0.52 / -0.36 |  | no | no | 16 / 75 | yes |
| R39 | 2607.07865_N11 | 5.15 | 5.72 (0.57) | no | pass | 0.3151 | [0.3142, 0.3164] | [237.7, 244.2] | pass | pass | +0.68 / +0.58 | +1.80 / +1.66 |  | no | no | 16 / 87 | yes |
| R40 | 2607.07865_N12 | 2.80 | 4.40 (1.60) | no | pass | 0.3122 | [0.3111, 0.3135] | [156.1, 162.7] | pass | pass | +0.35 / +0.22 | +1.35 / +1.18 |  | no | no | 16 / 78 | yes |
| R41 | 2607.07865_N13 | 0.51 | 2.32 (1.81) | no | pass | 0.3122 | [0.3111, 0.3134] | [197.4, 204.1] | pass | pass | +0.34 / +0.22 | +1.34 / +1.17 |  | no | no | 16 / 89 | yes |
| R42 | 2607.07865_N14 | 2.39 | 4.24 (1.85) | no | pass | 0.3240 | [0.3230, 0.3253] | [256.4, 261.9] | pass | FAIL | +1.70 / +1.59 | +3.19 / +3.04 | yes | no | no | 16 / 121 | yes |
| R43 | 2607.07865_N15 | 4.96 | 14.05 (9.09) | yes | pass | 0.3242 | [0.3232, 0.3254] | [278.5, 283.8] | pass | FAIL | +1.73 / +1.60 | +3.23 / +3.06 | yes | no | no | 16 / 101 | yes |
| R44 | 2607.07865_N16 | 0.70 | 9.62 (8.92) | no | pass | 0.3150 | [0.3142, 0.3165] | [186.2, 187.6] | pass | pass | +0.67 / +0.58 | +1.78 / +1.66 |  | no | no | 16 / 105 | yes |
| R45 | 2607.07865_N17 | 1.39 | 2.68 (1.29) | no | pass | 0.3153 | [0.3142, 0.3165] | [172.4, 173.8] | pass | pass | +0.70 / +0.58 | +1.83 / +1.66 |  | no | no | 16 / 110 | yes |
| R46 | 2607.07865_N18 | 8.27 | 10.88 (2.61) | no | pass | 0.3067 | [0.3058, 0.3079] | [292.9, 300.6] | pass | pass | -0.29 / -0.15 | +0.48 / +0.34 |  | no | no | 16 / 178 | yes |
| R47 | 2607.07865_N19 | 1.87 | 2.87 (1.00) | no | pass | 0.3063 | [0.3055, 0.3078] | [240.0, 248.2] | pass | pass | -0.33 / -0.17 | +0.43 / +0.30 |  | no | no | 16 / 179 | yes |
| R48 | 2607.07865_N20 | 3.17 | 5.14 (1.97) | no | pass | 0.2925 | [0.2913, 0.2937] | [244.6, 247.8] | pass | pass | -1.92 / -1.78 | -1.74 / -1.54 |  | no | no | 16 / 99 | yes |
| R49 | 2607.07865_N21 | 3.29 | 5.05 (1.76) | no | pass | 0.2924 | [0.2913, 0.2937] | [292.2, 295.4] | pass | pass | -1.94 / -1.78 | -1.76 / -1.54 |  | no | no | 16 / 80 | yes |
| R50 | 2607.07865_I1 | 24.01 | 30.72 (6.71) | no | pass | 0.3151 | [0.0035, 0.9965] | [207.3, 335.1] | pass | pass | +0.68 / +0.00 | +1.80 / +0.00 |  | no | no | 16 / 501 | yes |
| R51 | 2607.07865_I2 | 24.02 | 33.34 (9.32) | yes | pass | 0.0270 | [0.0034, 0.9962] | [207.3, 335.1] | pass | pass | -32.44 / +0.00 | -43.23 / +0.00 |  | no | no | 16 / 315 | yes |
| R52 | 2607.07865_I3 | 24.02 | 48.80 (24.78) | yes | pass | 0.9343 | [0.0056, 0.9977] | [207.3, 335.1] | pass | pass | +71.85 / +0.00 | +98.55 / +0.00 |  | no | no | 16 / 346 | yes |
| R53 | 2607.07865_I4 | 16.06 | 22.75 (6.69) | no | pass | 0.3100 | [0.2780, 0.7143] | [207.3, 335.1] | pass | pass | +0.09 / +0.00 | +0.99 / +0.00 |  | no | no | 16 / 194 | yes |
| R54 | 2607.07865_I5 | 17.23 | 37.36 (20.14) | yes | pass | 0.4741 | [0.2742, 0.7107] | [207.3, 335.1] | pass | pass | +18.96 / +0.00 | +26.65 / +0.00 |  | no | no | 16 / 225 | yes |
| R55 | 2607.07865_I6 | 23.71 | 348.32 (324.61) | yes | pass | 0.9030 | [0.0348, 0.9802] | [207.3, 335.1] | pass | pass | +68.25 / +0.00 | +93.65 / +0.00 |  | no | no | 16 / 378 | yes |
| R56 | 2607.07865_I7 | 23.71 | 278.85 (255.13) | yes | pass | 0.1639 | [0.0179, 0.9650] | [207.3, 334.8] | pass | pass | -16.70 / +0.00 | -21.82 / +0.00 |  | no | no | 16 / 496 | yes |
| R57 | 2607.07865_I8 | 23.29 | 58.33 (35.04) | yes | pass | 0.8089 | [0.0323, 0.9800] | [207.3, 332.4] | pass | pass | +57.44 / +0.00 | +78.96 / +0.00 |  | no | no | 16 / 410 | yes |
| R58 | 2607.07865_I9 | 20.60 | 398.56 (377.96) | yes | pass | 0.1176 | [0.1173, 0.3200] | [207.3, 335.1] | pass | pass | -22.03 / +0.00 | -29.07 / +0.00 |  | no | no | 16 / 201 | yes |
| R59a | 2607.07865_I10 | 20.60 | 2665.30 (2644.70) | yes | pass | 0.1176 | [0.1173, 0.3200] | [207.3, 335.1] | pass | pass | -22.03 / +0.00 | -29.07 / +0.00 |  | no | no | 16 / 310 | if ambiguous |
| R59b | 2607.07865_I10 | 20.60 | 80.56 (59.97) | yes | pass | 0.1215 | [0.1173, 0.3403] | [207.3, 335.1] | pass | pass | -21.58 / +0.00 | -28.46 / +0.00 |  | no | no | 16 / 187 | if ambiguous |
| R60 | 2607.07865_I11 | 23.29 | 34.81 (11.53) | yes | pass | 0.0830 | [0.0177, 0.9622] | [207.3, 335.1] | pass | pass | -26.00 / +0.00 | -34.47 / +0.00 |  | no | no | 16 / 648 | yes |
| R61 | 2607.07865_I12 | 24.77 | 56.74 (31.97) | yes | pass | 0.4549 | [0.3301, 0.6174] | [207.3, 335.1] | pass | FAIL | +16.74 / +2.40 | +23.64 / +4.14 | yes | no | no | 16 / 452 | yes |
| R62 | 2607.07865_I13 | 24.63 | 34.57 (9.94) | yes | FAIL (sin2t23) | 0.0763 | [0.0669, 0.3938] | [207.3, 335.1] | pass | pass | -26.78 / +0.00 | -35.52 / +0.00 |  | no | yes (fit cut) | 16 / 252 | yes |
| R63 | 2607.07865_I14 | 15.09 | 26.27 (11.18) | yes | pass | 0.0698 | [0.0669, 0.3615] | [207.3, 335.1] | pass | pass | -27.51 / +0.00 | -36.53 / +0.00 |  | no | no | 16 / 403 | yes |
| R64 | 1812.05620_fit1 | 3.44 | 7.27 (3.82) | no | pass | 0.3081 | [0.1097, 1.0000] | [270.0, 270.0] | pass | pass | -0.13 / +0.00 | +0.70 / +0.00 |  | no | no | 16 / 561945 | yes |

## Counts

Of 65 rows (63 admitted + 2 convention-ambiguous): fit cut passed 62; JUNO primary passed 61; JUNO secondary passed 55; both fit cut and JUNO primary 58.
Of the 58 rows to run (admitted, not zero at tree level): fit cut 56, JUNO primary 56, both 54; not in lean mode 52.

- Re-fitted (paper point more than Δχ² = 9 from our minimum): R02, R03, R05, R09, R11, R31, R43, R51, R52, R54, R55, R56, R57, R58, R59a, R59b, R60, R61, R62, R63.
- Lean mode: R07 (low predictivity), R08 (fit cut, low predictivity), R09 (low predictivity), R10 (low predictivity), R11 (low predictivity), R12 (JUNO primary, low predictivity), R13 (JUNO primary, low predictivity), R14 (fit cut), R24 (JUNO primary), R27 (JUNO primary), R62 (fit cut).
- JUNO status differs between primary and secondary: R25, R26, R28, R42, R43, R61.
- Bounding-box edge on an optimiser bound: R09, R10, R11, R12, R13, R64.
- Fit region reaching the other mass ordering (χ² evaluated with that ordering's profiles and offset): R13 (16 of 16 extreme/LHS points).
- Refinement ended with probe points still beyond the optimised extremes (extremes may be underestimated): none.
- Fewer than 16 Latin-hypercube points found within the draw cap: R11 (5), R12 (0), R13 (12).

## Problem for the coordinator: θ₁₂ is outside the χ², so some fits drift to excluded θ₁₂

PLAN Section 3 sums only the sin²θ₁₃, sin²θ₂₃, δ, Δm²₂₁ and Δm²₃ℓ profiles, so neither JUNO nor solar θ₁₂ data constrain the re-fit or the fit region; θ₁₂ is tested only through the JUNO interval cut. This was applied as written. For models where θ₁₂ moves together with δ or the splittings at fixed sin²θ₁₃ and sin²θ₂₃ (the 2607.07865 IO cases, whose θ₁₃ and θ₂₃ are fixed by the residual symmetry; 2107.04042 IO; 1812.05620), the χ² minimum moves to θ₁₂ far outside NuFIT 7.0's own 3σ range (0.2874 to 0.3210, NO), and the fit region then spans so much of sin²θ₁₂ that the JUNO interval cut is passed trivially. For a re-fitted row the benchmark itself (our minimum) then has an excluded θ₁₂.

- Our χ² minimum outside the NuFIT 7.0 θ₁₂ 3σ range (for its ordering): R12 (0.341), R13 (0.341), R24 (0.269), R25 (0.329), R26 (0.329), R27 (0.269), R28 (0.334), R42 (0.324), R43 (0.324), R50 (0.087), R51 (0.027), R52 (0.934), R53 (0.521), R54 (0.474), R55 (0.903), R56 (0.164), R57 (0.809), R58 (0.118), R59a (0.118), R59b (0.121), R60 (0.083), R61 (0.455), R62 (0.076), R63 (0.070). Where the row's sin²θ₁₂ interval is narrow this is the model's own prediction, which the JUNO cut tests as intended; where it is wide (list below) it is the drift described above.
- Benchmark (after the re-fit rule) outside that range: R12 (0.341), R13 (0.341), R24 (0.269), R25 (0.329), R26 (0.329), R27 (0.269), R28 (0.334), R42 (0.324), R43 (0.324), R51 (0.027), R52 (0.934), R54 (0.474), R55 (0.903), R56 (0.164), R57 (0.809), R58 (0.118), R59a (0.118), R59b (0.121), R60 (0.083), R61 (0.455), R62 (0.076), R63 (0.070).
- Fit-region sin²θ₁₂ interval wider than 0.05: R13 [0.340, 0.659], R50 [0.003, 0.996], R51 [0.003, 0.996], R52 [0.006, 0.998], R53 [0.278, 0.714], R54 [0.274, 0.711], R55 [0.035, 0.980], R56 [0.018, 0.965], R57 [0.032, 0.980], R58 [0.117, 0.320], R59a [0.117, 0.320], R59b [0.117, 0.340], R60 [0.018, 0.962], R61 [0.330, 0.617], R62 [0.067, 0.394], R63 [0.067, 0.361], R64 [0.110, 1.000].

These are reported, not acted on: a change (for example adding NuFIT 7.0's θ₁₂ profile, which already contains JUNO, or a JUNO θ₁₂ term) needs a dated amendment. The G8 IO paper points are far from our minima mainly through Δm²₂₁: the paper prints m₁ and m₂ (not Δm²₂₁), and in IO a 1% admission tolerance on the masses allows a large change of Δm²₂₁.

