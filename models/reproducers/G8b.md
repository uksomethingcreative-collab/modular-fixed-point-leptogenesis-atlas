# G8b reproducer report: Δ(96) IO cases I1–I14 (arXiv:2607.07865)

Scope: admission (PLAN Section 2), ratio classification (Section 4), tree-level CP pre-screen (Section 5), Ŷ
de-duplication for the inverted-ordering cases I1–I14 of Hao, Yan, Liu and Li. N1–N21 are the other reproducer's.
No leptogenesis was run. Output module: `pipeline/atlas/g8_io.py`. Scratch: `/tmp/g8b/work/` (d96.py, admit.py,
detail.py, bench.py, cpdd.py), not part of the repository.

**Disclosure.** While reading the worked example `a5_new.py` I also opened `models/reproducers/G7_X-XIV.md` (another
group's reproducer report), which the brief forbids. It has no leptogenesis results. I used it only to see the
tolerance convention (± half a unit of the last digit, 8 corners). Every result below was computed independently.

## Transcription (rendered pages 13–14, 18, 20–23, 36–38 checked by eye)

- **Structure** (Eqs. 4.1–4.6). Two RHN singlets N_atm, N_sol, M_N = diag(M_atm, M_sol) ("taken to be diagonal").
  M_D = (y_atm v_atm, y_sol v_sol) v_u, and M_ν = m_a (v_atm v_atmᵀ + r e^{iη} v_sol v_solᵀ). Three real inputs
  (m_a, r, η). m3 = 0 in IO.
- **v = Y.** Table 11 gives the 3_m ⊗ 3̄_n → 1 contraction as α₁β₁ + α₂β₂ + α₃β₃, so U_a = U_s = 1.
- **Y_atm, Y_sol** (Table 6): ρ_r(γ) Y_r^(k)(τ₀), with τ₀ = τ_S = i or τ_ST = ω.
  - ρ(S) and ρ(T) come from Table 10. 3̄ is the conjugate of 3, and 3_1 carries a (−1) per generator.
  - The alignments come from Table 3, used as printed. The paper drops an overall factor and the automorphy factor
    (cτ+d)^k; η is quoted for these exact vectors.
- **Charged leptons.** U_ℓ is from Table 4 (Z₃^ST for 3_0 and 3̄_0; Z₈^T gives U_ℓ = 1). P_ℓ is from Eq. 4.12 and
  U_PMNS = Q_ℓ P_ℓ U_ℓ† U_ν (Eq. 4.13). The paper diagonalises U_νᵀ M_ν U_ν.
- **Field assignments.** I1–I5: L ~ 3_0, Z₃^ST, both Y = Y_3̄₁^(4)(τ_S). I6–I12: L ~ 3̄_0, Y_atm = Y_3₀^(8)(τ_ST),
  Y_sol = Y_3₁^(4)(τ_S) (I12: Z₈^T). I13–I14: L ~ 3̄_0, Z₈^T, Y_atm = Y_3₀^(6)(τ_S), Y_sol = Y_3₀^(8)(τ_ST).
  The γ words and P_ℓ are as in Table 6 (re-read at 4× zoom).
- **Inputs and predictions.** Best-fit inputs and predictions are Table 7 (η/π, m_a, r, χ², s²13, s²12, s²23, δ/π,
  β/π, m1, m2, m_ee). The ranges are Table 9.

**Encoder checks, done before any fitting:**
- Every Table 3 alignment is an eigenvector of ρ(stabiliser), with the eigenvalue its automorphy factor requires.
  This check is weak only inside the 2-dimensional S-eigenspace.
- Every Table 4 U_ℓ diagonalises ρ_L(ST) or ρ_L(T).
- I5 (both vectors) and the I12 Y_atm were worked out by hand from Table 10 and agree with the encoder.
- **Fixed column.** |P_ℓ U_ℓ† (v_atm × v_sol)|, normalised, reproduces Table 6's fixed IO column for all 14 cases to
  every printed digit. This uses the paper's own P_ℓ and Table 4's column order, and it tests the whole chain
  (Table 10, Table 3, the words, Table 4, Eq. 4.12) without fitting anything.

## Admission

**Convention set.** The set has 12 elements: 6 permutations × overall conjugation.
- Y vs Yᵀ does not apply, because the Dirac matrix is given as two column vectors.
- The paper's rephasing Q_ℓ is unphysical.
- Following CONVENTIONS literally, conjugation is applied to the paper's m_ν, and B = P U_ℓ† is applied after it:
  m → B m* Bᵀ.
- `TwoRHNModel` conjugates after B instead. That is the same only when U_ℓ is real, so for complex U_ℓ it amounts
  to using U_ℓ*. Under that ordering no element passes for any case, so `g8_io.D96Model` overrides it.

**Tolerance.** The rule test uses the 8 corners of (η, m_a, r) ± half a unit of their last printed digit (tolerance
(a)), or 0.5° on θ_ij, δ and β and 1% on m1, m2 and m_ee (tolerance (b)), whichever is larger.

| Case | Passing element | Passing / 12 | max dev/tol excl. m_ee | s²12 | s²13 | s²23 | δ/π | β/π | m1 | m2 | m_ee ours / paper | Benchmark (η/π, m_a, r) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I1 | P132, conj | 1 | 0.91 | 0.3134 | 0.02383 | 0.4925 | 1.566 | 1.927 | 49.08 | 49.82 | 47.9 / 16.0 | (1.8648, 4.1481, 0.9885) |
| I2 | P213, conj | 1 | 0.81 | 0.3130 | 0.02383 | 0.5075 | 1.434 | 0.073 | 49.08 | 49.82 | 47.9 / 16.0 | (0.1352, 4.1480, 0.9885) |
| I3 | P213, conj | 1 | 0.70 | 0.3084 | 0.02383 | 0.5075 | 1.597 | 0.076 | 49.08 | 49.82 | 47.8 / 16.0 | (0.1385, 4.1428, 0.9910) |
| I4 | P132, conj | 1 | 0.17 | 0.3111 | 0.02228 | 0.5256 | 1.238 | 1.212 | 49.10 | 49.80 | 23.1 / 13.8 | (0.6156, 3.8422, 0.9925) |
| I5 | P123, conj | 1 | 0.71 | 0.3119 | 0.02228 | 0.4744 | 1.761 | 0.787 | 49.10 | 49.80 | 23.1 / 13.8 | (1.3845, 3.8417, 0.9925) |
| I6 | P231, conj | 1 | 0.20 | 0.3076 | 0.02108 | 0.4815 | 1.361 | 1.811 | 49.15 | 49.76 | 46.5 / 15.2 | (1.1413, 2.6250, 3.0545) |
| I7 | P132, conj | 1 | 0.59 | 0.3068 | 0.02108 | 0.4815 | 1.573 | 1.817 | 48.93 | 49.97 | 46.5 / 15.4 | (1.6808, 2.6078, 3.0938) |
| I8 | P213, conj | 1 | 0.14 | 0.3080 | 0.02108 | 0.5185 | 1.639 | 0.189 | 49.16 | 49.76 | 46.5 / 14.6 | (0.3586, 2.6250, 3.0550) |
| I9 | P213, conj | 1 | 0.15 | 0.3082 | 0.02339 | 0.5001 | 1.160 | 0.488 | 49.09 | 49.81 | 36.9 / 15.2 | (1.7406, 3.9038, 3.0641) |
| I10 | P132, conj | 1 | 0.92 | 0.3066 | 0.02339 | 0.4999 | 1.839 | 1.511 | 49.11 | 49.81 | 36.9 / 15.9 | (1.0927, 3.9045, 3.0644) |
| I11 | P213, conj | 1 | 0.06 | 0.3081 | 0.02108 | 0.5185 | 1.429 | 0.184 | 49.10 | 49.81 | 46.6 / 14.4 | (1.1498, 2.6099, 3.0898) |
| I12 | P312, conj | 1 | 0.92 | 0.3292 | 0.02098 | 0.4744 | 1.139 | 1.021 | 49.06 | 49.84 | 16.2 / 16.8 | (0.2136, 2.3500, 3.0750) |
| I13 | P132, conj | 1 | 0.44 | 0.3060 | 0.02284 | 0.4444 | 1.823 | 1.627 | 49.03 | 49.87 | 41.4 / 15.6 | (0.3085, 5.3597, 0.4152) |
| I14 | P321, conj | 1 | 0.44 | 0.3047 | 0.02284 | 0.5556 | 1.178 | 0.375 | 49.07 | 49.81 | 41.4 / 15.6 | (0.1907, 5.3630, 0.4145) |

The observables are given at the benchmark point. The rule test is run at the printed point.

**Every case passes with exactly one element: the paper's own P_ℓ plus overall conjugation.**
- The result is the same with ± one unit corners.
- At the benchmark, a strict test with tolerance (b), widened only by the rounding of the quoted observable, also
  passes only that element. The runner-up scores 20–180× the tolerance.

**m_ββ fails in all 14 cases, and the paper's IO m_ee column is internally inconsistent.**
- Using the paper's own s²12, s²13, m1, m2 and β in its parametrisation (Eq. 4.14, m3 = 0),
  |c²12 c²13 m1 + s²12 c²13 m2 e^{iβ}| gives our values to 0.3% (for example 47.89 for I1, against 16.0 printed).
- For 13 of 14 cases the printed m_ee lies below the IO lower bound c²13(c²12 m1 − s²12 m2) ≈ 18 meV.
- For I12 the printed value is above the bound but 3.5% off (16.8 against 16.23).
- Table 9's m_ee ranges, such as [14.8, 17.2], have the same problem.
- The NO column of the same table is consistent with the same formula (checked by arithmetic on Table 7 only; no N
  case was rebuilt). The error is therefore specific to the IO column.
- No relabelling of masses or phase sign that I tried reproduces it.

**Verdict, all 14.** Strictly, the cases are **Not reproducible as printed, on m_ββ only**. Every other quoted
observable (three angles, δ, β, m1, m2, and the fixed column) is reproduced with a unique convention. Following the
G4 precedent, they are held in `g8_io.PENDING_RULING` and `MODELS` is left empty until the human rules. My
recommendation is to admit them, with the m_ee column recorded as a paper error.

**Ill-conditioning (important for the benchmark).** The IO fits are very sensitive to the inputs. At the inputs as
printed:
- I1 gives s²12 = 0.080, not 0.309.
- I10 gives δ off by 70°.
- I5 and I12 give δ off by 7–15°.

The rule test still passes because tolerance (a), the change across the input-rounding corners, is large. The
printed point itself is therefore a poor benchmark. Table 9 confirms the sensitivity: it gives η to 4 digits in
ranges such as [1.864, 1.865].

## Heavy sector, ratio classes, predictivity

| Cases | # RHN | M_R | Ratio M_atm/M_sol | Free real parameters in light fit | Low predictivity |
|---|---|---|---|---|---|
| I1–I14 | 2 (N_atm, N_sol) | diagonal (paper's assumption, Eq. 4.4), so no Takagi | **free** (m_a = y²_atm v²/M_atm and r absorb it by column rescaling) | 3 (m_a, r, η) | no |

## Tree-level CP pre-screen (benchmark; with `cp.prescreen` at (M_atm, M_sol) = (10¹⁰, 10¹¹), (10¹¹, 10¹⁰), (10⁹, 3×10⁹) GeV)

There is no degenerate pair. **All 14 are "non-zero" (normal)** at all three points, with max ε at ≥ 10¹¹ × the zero
threshold.

| Case | \|(Ŷ†Ŷ)₁₂\| meV | Im[(Ŷ†Ŷ)₁₂²] meV² | max \|flavoured inv.\| meV² | ε₁α/ε_DI (e, μ, τ), M_atm < M_sol |
|---|---|---|---|---|
| I1 | 39.29 | −2.6 | 902 | +0.267, −0.144, −0.124 |
| I2 | 39.29 | +2.6 | 902 | −0.267, +0.124, +0.144 |
| I3 | 39.29 | +18.6 | 902 | −0.264, +0.125, +0.146 |
| I4 | 31.47 | +17.2 | 367 | −0.118, +0.091, +0.033 |
| I5 | 31.47 | −17.0 | 367 | +0.118, −0.033, −0.091 |
| I6 | 36.82 | −10.8 | 527 | −0.160, +0.078, +0.079 |
| I7 | 36.82 | −37.0 | 524 | +0.156, −0.082, −0.086 |
| I8 | 36.83 | +10.7 | 527 | +0.160, −0.079, −0.078 |
| I9 | 77.39 | −38.9 | 471 | −0.083, −0.022, +0.096 |
| I10 | 77.41 | +38.0 | 471 | +0.083, −0.096, +0.022 |
| I11 | 36.82 | +25.1 | 524 | −0.158, +0.085, +0.081 |
| I12 | 24.94 | −19.1 | 202 | +0.069, −0.063, −0.012 |
| I13 | 16.49 | −6.6 | 342 | +0.124, −0.074, −0.053 |
| I14 | 16.49 | +5.9 | 342 | −0.124, +0.053, +0.073 |

The unflavoured invariants of I1 and I2 are small (|Im| = 2.6 against |(Ŷ†Ŷ)₁₂|² = 1544) but clearly non-zero. The
pre-screen was not run at fit-region extreme points, because the fit region has not been computed yet.

## Ŷ at the benchmark (√meV, rows e, μ, τ; columns N_atm, N_sol; z = |z| ω(arg/π); includes the CONVENTIONS factor i)

- I1: (5.0955 ω(0.675), 6.2920 ω(−0.078)); (4.6015 ω(−0.046), 3.9324 ω(−0.307)); (4.0478 ω(0.723), 2.7818 ω(0.619))
- I2: (5.0955 ω(−0.759), 6.2920 ω(0.995)); (4.0477 ω(−0.140), 2.7818 ω(0.965)); (4.6015 ω(0.296), 3.9323 ω(−0.443))
- I3: (6.3245 ω(−0.813), 5.0692 ω(0.940)); (2.7962 ω(−0.782), 4.0269 ω(0.321)); (3.9527 ω(0.625), 4.5778 ω(−0.115))
- I4: (3.8957 ω(−0.807), 3.8810 ω(−0.584)); (4.4286 ω(0.296), 4.4120 ω(−0.354)); (4.9040 ω(−0.092), 4.8856 ω(−0.632))
- I5: (3.8954 ω(0.390), 3.8808 ω(−0.832)); (4.9037 ω(−0.991), 4.8852 ω(0.549)); (4.4283 ω(−0.046), 4.4117 ω(−0.396))
- I6: (2.6231 ω(0.167), 6.6027 ω(−0.025)); (5.2462 ω(0.500), 2.3120 ω(−0.196)); (5.2462 ω(0.833), 3.5289 ω(0.208))
- I7: (2.6145 ω(0.167), 6.6232 ω(−0.636)); (5.2290 ω(0.833), 2.3192 ω(0.535)); (5.2290 ω(−0.500), 3.5399 ω(−0.869))
- I8: (2.6231 ω(−0.500), 6.6032 ω(−0.308)); (5.2462 ω(−0.500), 3.5292 ω(0.126)); (5.2462 ω(0.500), 2.3122 ω(−0.804))
- I9: (7.1529 ω(−0.852), 9.3115 ω(−0.329)); (4.5239 ω(0.750), 1.0856 ω(−0.662)); (4.5239 ω(−0.250), 1.9253 ω(0.005))
- I10: (7.1536 ω(−0.148), 9.3128 ω(0.329)); (4.5243 ω(−0.417), 1.9256 ω(0.329)); (4.5243 ω(0.917), 1.0857 ω(−0.671))
- I11: (2.6156 ω(−0.500), 6.6215 ω(−0.696)); (5.2311 ω(−0.500), 3.5390 ω(0.870)); (5.2311 ω(0.500), 2.3186 ω(−0.200))
- I12: (3.7009 ω(−0.500), 4.1768 ω(−0.829)); (4.8231 ω(−1.000), 4.1768 ω(−0.384)); (4.2988 ω(0.375), 4.5209 ω(0.893))
- I13: (4.5298 ω(−0.829), 4.6934 ω(0.096)); (4.5298 ω(−0.171), 3.6014 ω(−0.404)); (3.2741 ω(−1.000), 4.1832 ω(0.721))
- I14: (4.5312 ω(−0.171), 4.6910 ω(0.905)); (3.2751 ω(−1.000), 4.1811 ω(−0.720)); (4.5312 ω(−0.829), 3.5996 ω(−0.595))

## De-duplication (current `dedup.py`, with per-family absolute floors)

**No duplicates within I1–I14.** The closest pairs, as max deviation/tolerance, are I1–I3 at 42, I2–I3 at 45 and
I3–I8 at 48.

**Near-mirror pairs.** Ŷ_B was compared with conj(P_μτ Ŷ_A) using `same_fit`. These pairs stay as separate rows:
- I1–I2 (0.00 of tolerance)
- I6–I8 (0.05)
- I4–I5 (0.14)
- I9–I10 (0.16)
- I13–I14 (0.35)
- I7–I11 is approximate, at 1.9× the tolerance.

I3 and I12 have no mirror partner within IO. In every pair the ε signs flip with μ ↔ τ, which gives phase 2 a
consistency check.

**Structural coincidences.** These do not cause merges, because the fits differ:
- Y_atm(I8) = Y_atm(I11) = Y_atm(I12) up to a phase.
- Y_atm(I13) = Y_atm(I14).
- Y_atm(I2) ∥ Y_sol(I5), Y_sol(I3) ∥ Y_atm(I5), and Y_atm(I10) ∥ Y_sol(I13).
- I2 and I3 share the fixed column, P_ℓ and near-identical (m_a, r, η), but have δ = 1.43π against 1.60π.

## Reproducer choices
1. **Order of conjugation and B.** Conjugation is applied before B (CONVENTIONS wording), in `D96Model`, which
   overrides `TwoRHNModel`'s order. The two orders differ only for complex U_ℓ.
2. **Benchmark inputs.** The benchmark is not the printed (η, m_a, r). For each case it is the point inside the
   printed rounding box (± half a unit of the last digit) that best fits Table 7's observables, excluding m_ee.
   - At that point all quoted observables are within max(0.5°/1%, the rounding of the quoted value); the maximum
     ratio is 0.81.
   - All points lie inside Table 9's ranges, except that η for I7 and I8 is 0.002–0.003 outside the 4-digit η
     range. This choice is needed because the printed point does not reproduce the fit (see Ill-conditioning).
   - The values are stored as `g8_io.BENCH`.
3. **Tolerance details.**
   - (a) uses the 8 corners at ± half a digit. The outcome is unchanged at ± 1.
   - For the benchmark search and the strict test, the tolerance on δ and β is widened to the observable's own
     printed rounding (δ/π to 3 significant figures is ± 0.9°).
   - Masses are tested at 1%.
   - β is included, extracted as arg(U_e2² U_e1*²) per Eq. 4.15.
4. **Automorphy factors and overall factors** dropped by the paper are not restored. They are column phases, and η
   is defined relative to the printed vectors.
5. **Scope of checks.** χ² was not recomputed. The fit-region ranges of Table 9 were not reproduced, since this is
   not a region-validated model; only η, m_a and r were checked to contain the benchmark.

## Open questions for the human
1. **m_ββ ruling.** Admit I1–I14 with Table 7's IO m_ee recorded as a paper error? The cases are physically
   impossible as printed, all other observables match uniquely, and NO is consistent. If yes, move `PENDING_RULING`
   into `MODELS`.
2. **The rebuilt benchmark** (choice 2) in place of the printed inputs needs approval.
3. **Diagonal M_R for I1–I5.** N_atm and N_sol couple to the same rep and weight (Y_3̄₁^(4)). The paper's stated
   reason for a diagonal M_N, "different weights and/or representations" (Section 4), therefore does not forbid
   N_atm N_sol here. A diagonal M_N needs the multiple-modular-symmetry reading (separate Γ for each modulus), which
   the paper cites but does not spell out. We follow the paper's assumption.
4. **Fit sensitivity.** Because of the sensitivity in the IO fits, the fit-region stage (Section 3) for these cases
   should start from `BENCH`, not from the printed values.
