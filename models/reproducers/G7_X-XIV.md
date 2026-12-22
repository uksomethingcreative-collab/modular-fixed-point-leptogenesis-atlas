# G7 reproducer report: A5 cases X–XIV (arXiv:2601.09598)

Scope: admission (PLAN Section 2), ratio classification (Section 4), tree-level CP pre-screen (Section 5) and
Ŷ de-duplication for cases X–XIV. No leptogenesis was run; no gate reports or leptogenesis results were read.
Output module: `pipeline/atlas/a5_new.py` (`MODELS`, keys 'X'..'XIV'). Scratch scripts: `/tmp/g7/` (cases.py,
admit.py, full.py, cpdd.py), not part of the repository.

## Transcription (paper Section 5.1, 5.1.2; checked against rendered pages 23, 29–31)

Common to all five: modular group A5 (or A5′, identical in 3, 3′, 1), charged-lepton stabiliser γℓ = T,
⟨τℓ⟩ = i∞, so Uℓ = 1 up to phases and permutations (Eq. 5.14). Field assignment Eq. 5.11c: L ~ (3′, 2),
N_atm^c ~ (1, 0), N_sol^c ~ (1, 2). Dirac columns M_D = (y_atm Y_atm, y_sol Y_sol) v_u (Eq. 3.9), Y_atm = Y_3′^(2)(τ_atm),
Y_sol = Y_3′^(4)(τ_sol). M_N = diag(M_atm, M_sol) (Eq. 3.10). m_ν = m_a Y_atm Y_atmᵀ + m_s e^{iη} Y_sol Y_solᵀ (Eq. 3.11–3.12),
m1 = 0. U_PMNS = Qℓ† Pℓ† Uℓ† Uν with a Clebsch–Gordan P132 on Uν's first column (Eq. 3.15). The paper gives no
explicit charged-lepton mass matrix: only Uℓ from the residual symmetry.

Exact alignments (s5 = √5): a∓ = (1 − s5 ∓ 2√(85 − 38 s5))/(2√2) = −0.558, −0.316; b2 = (−1 − s5 + 2√(85 + 38 s5))/(2√2) = 8.075,
b3 = (1 + s5 + 2√(85 + 38 s5))/(2√2) = 10.363; c_big = −(3 + s5 + √(30 + 6 s5))/(4√2) = −2.090,
c_small = (−3 − s5 + √(30 + 6 s5))/(4√2) = 0.239. ω(x) = e^{iπx}.

| Case | Eq. | ⟨τ_atm⟩ | ⟨τ_sol⟩ | Y_atm | Y_sol | Pℓ (paper) |
|---|---|---|---|---|---|---|
| X | 5.35 | τ_S = i | T²ST⁴τ_ST = 45/26 + i√3/26 | (1, a−, a+) | (1, c_big, c_small) | P312 |
| XI | 5.37 | TST⁴τ_S = 13/17 + i/17 | ST³τ_ST = −5/14 + i√3/14 | (1, b2 ω(1/5), b3 ω(4/5)) | (1, c_small, c_big) | P132 |
| XII | 5.39 | STτ_S = −1/2 + i/2 | TST³τ_ST = 9/14 + i√3/14 | (1, b2 ω(3/5), b3 ω(2/5)) | (1, c_small ω(4/5), −c_big ω(1/5)) | 1 |
| XIII | 5.41 | τ_S = i | T³ST²τ_ST = 5/2 + i√3/6 | (1, a−, a+) | (1, c_big, c_small) | P213 |
| XIV | 5.43 | ST⁴τ_S = −4/17 + i/17 | ST³τ_ST = −5/14 + i√3/14 | (1, b2 ω(−3/5), b3 ω(−2/5)) | (1, c_small, c_big) | 1 |

Best fit, Table 5 (m_a, m2, m3, m_ββ in meV; η, δ, β in units of π; m1 = 0):

| Case | χ² | m_a | m_s/m_a | η | s²12 | s²13 | s²23 | δ | β | m2 | m3 | m_ββ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 8.443 | 24.879 | 0.212 | 1.659 | 0.269 | 0.02230 | 0.489 | 1.214 | 0.034 | 8.577 | 50.323 | 2.639 |
| XI | 10.640 | 0.309 | 11.252 | 0.347 | 0.329 | 0.02211 | 0.447 | 1.507 | 1.244 | 8.606 | 50.300 | 3.625 |
| XII | 18.454 | 0.309 | 11.248 | 1.652 | 0.329 | 0.02207 | 0.552 | 1.493 | 0.757 | 8.610 | 50.297 | 3.624 |
| XIII | 21.992 | 24.765 | 0.215 | 0.343 | 0.269 | 0.02205 | 0.509 | 1.783 | 1.968 | 8.610 | 50.297 | 2.627 |
| XIV | 24.340 | 0.309 | 8.255 | 0.434 | 0.334 | 0.02154 | 0.568 | 1.347 | 0.690 | 8.627 | 50.283 | 2.632 |

Also quoted and checked: first PMNS column (Eqs. 5.36, 5.38, 5.40, 5.42, 5.44) and (φ, ϕ) of Table 6.

## Admission

Convention set tried automatically: 6 charged-lepton permutations × overall conjugation (12 elements); Uℓ = 1,
so U_ℓ vs U_ℓ* does not arise. Y vs Yᵀ: not applicable (two Dirac columns given explicitly as column vectors;
Yᵀ is not a 3×3 Dirac matrix). Paper's rephasing: Qℓ, unphysical (absorbed). Observables computed with
`conventions.angles` (PMNS convention m = U diag(m) Uᵀ) and β from the Takagi U as β = 2[arg U_e2 − arg U_e3 − δ].
Tolerance: larger of (a) the maximum change over the 8 corners of (m_a, r, η) ± half a unit of their last
quoted digit and (b) 0.5° for θ_ij, δ, β (angles compared as θ, not s²) and 1% for m2, m3, m_ββ and m2/m3.
(b) dominated everywhere.

| Case | Passing elements | Our convention (perm, conj) | s²12 | s²13 | s²23 | δ/π | β/π | m2 | m3 | m_ββ | max dev / tol | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | 1 of 12 | (2,1,0), conj | 0.26909 | 0.02236 | 0.48837 | 1.21363 | 0.03439 | 8.572 | 50.287 | 2.638 | 0.14 (β 0.07°) | **Admitted** |
| XI | 1 of 12 | (0,1,2), conj | 0.32878 | 0.02213 | 0.44713 | 1.50660 | 1.24441 | 8.616 | 50.383 | 3.630 | 0.17 (m3 0.17%) | **Admitted** |
| XII | 1 of 12 | (0,2,1), conj | 0.32882 | 0.02207 | 0.55245 | 1.49280 | 0.75668 | 8.618 | 50.352 | 3.628 | 0.12 (β) | **Admitted** |
| XIII | 1 of 12 | (2,0,1), conj | 0.26930 | 0.02208 | 0.50853 | 1.78274 | 1.96750 | 8.614 | 50.286 | 2.627 | 0.18 (β 0.09°) | **Admitted** |
| XIV | 1 of 12 | (0,2,1), conj | 0.33378 | 0.02155 | 0.56770 | 1.34705 | 0.68943 | 8.626 | 50.286 | 2.632 | 0.21 (β 0.10°) | **Admitted** |

Largest deviations: angles ≤ 0.04°, δ ≤ 0.07°, β ≤ 0.10°, masses ≤ 0.17%. The only near-misses are the CP
conjugates (same permutation, no conjugation: δ → 2π − δ), excluded by CONVENTIONS ("the paper's δ itself").
First PMNS column moduli and (φ, ϕ) of Table 6 agree to all quoted digits for every case. The permutation we
select differs from the paper's Pℓ by exactly the CG P132 of Eq. 3.15 in all five cases (consistent), and all
five need overall conjugation (the paper diagonalises Uνᵀ M_ν Uν, i.e. its U is our U*). `TwoRHNModel.basis()`
(the scoring used for I–IX) selects the same element in every case (score ≤ 0.08; runner-up ≥ 658).

## Heavy sector, ratio classes, predictivity

| Case | # RHN | M_R | Ratio M_atm/M_sol | Free real parameters in the light fit | Low predictivity |
|---|---|---|---|---|---|
| X–XIV (each) | 2 (N_atm, N_sol) | diagonal (Eq. 3.10, cross term forbidden by weights 0 + 2); no Takagi | **free** (absorbed by y_atm, y_sol column rescaling: m_a = y_atm² v²/M_atm, m_s = y_sol² v²/M_sol) | 3 (m_a, m_s, η) | no |

## Tree-level CP pre-screen (Section 5), at the best fit

Evaluated with `cp.prescreen` at (M_atm, M_sol) = (10¹⁰, 10¹¹), (10¹¹, 10¹⁰), (10⁹, 3×10⁹) GeV; no degenerate
pair (masses free and scanned outside |x − 1| < 0.1). Ŷ in √meV units, invariants of Ŷ:

| Case | abs (Ŷ†Ŷ)₁₂ (meV) | Im[(Ŷ†Ŷ)₁₂²] (meV²) | max abs flavoured inv. of Ŷ (meV²) | ε₁α / ε_DI, α = e, μ, τ (M_atm = 10¹⁰ < M_sol = 10¹¹) | max ε / zero threshold | Verdict |
|---|---|---|---|---|---|---|---|
| X | 23.96 | +503.9 | 281 | −0.010, +0.160, +0.137 | 2×10¹¹ | **normal** (non-zero) |
| XI | 24.04 | −487.7 | 423 | −0.009, −0.014, −0.159 | 2×10¹¹ | **normal** |
| XII | 24.04 | +486.6 | 422 | +0.009, +0.158, +0.014 | 2×10¹¹ | **normal** |
| XIII | 24.02 | −508.1 | 284 | +0.011, −0.139, −0.162 | 2×10¹¹ | **normal** |
| XIV | 17.57 | +202.8 | 224 | +0.003, +0.084, −0.011 | 2×10¹¹ | **normal** |

Not evaluated at the fit-region extreme points (fit region not yet computed; phase 1 step after this report).

## Ŷ = v Y diag(M)^(−1/2) at the best fit (√meV; columns N_atm, N_sol; rows e, μ, τ; chosen convention)

- X: (1.5749 ω(−0.500), 0.5493 ω(−0.330)); (2.7847 ω(−0.500), 4.8008 ω(0.670)); (4.9879 ω(0.500), 2.2966 ω(−0.330))
- XI: (0.5559 ω(0.500), 1.8646 ω(0.327)); (4.4885 ω(0.300), 0.4460 ω(0.327)); (5.7605 ω(−0.300), 3.8979 ω(−0.673))
- XII: (0.5559 ω(0.500), 1.8643 ω(−0.326)); (5.7605 ω(0.100), 3.8972 ω(−0.526)); (4.4885 ω(−0.100), 0.4459 ω(0.874))
- XIII: (1.5713 ω(−0.500), 0.5519 ω(0.329)); (4.9764 ω(0.500), 2.3075 ω(0.329)); (2.7783 ω(−0.500), 4.8236 ω(−0.672))
- XIV: (0.5559 ω(0.500), 1.5971 ω(0.283)); (5.7605 ω(0.900), 3.3386 ω(−0.717)); (4.4885 ω(−0.900), 0.3820 ω(0.283))

(The factor i of CONVENTIONS is included; it does not affect any invariant.)

## De-duplication

`dedup.same_fit` on all pairs among X–XIV and between each of X–XIV and I–IX (from `a5.MODELS`, their own
`basis()`): **no duplicates**. Closest pairs (max deviation / tolerance): X–XIII 110, X–VIII 110, X–IV 113,
XIII–VIII 132, XI–XIV 502, XI–XII 599.

Structural notes (not merges under PLAN Section 4, which never permutes flavour rows or conjugates):
- X and XIII have the identical alignment (Y_atm, Y_sol) and differ only in Pℓ (the paper says so, below Eq. 5.42);
  τ_sol is a different fixed point with the same alignment vector. At the best fits, XIII ≈ the μ↔τ mirror of the
  CP conjugate of X (η 0.343 ≈ 2 − 1.659, s²23 0.509 ≈ 1 − 0.489, δ 1.783 ≈ 2 − (1.214 − 1)), with different numbers (r
  0.215 vs 0.212).
- XI and XII are the same kind of pair: their Ŷ moduli agree to ≈ 0.03% after a μ↔τ swap, with every CP invariant of
  opposite sign. They are distinct rows, but their leptogenesis results should come out near-mirrored (sign flips;
  differences only from μ vs τ flavour effects) — a useful internal consistency check for phase 2.
- X/XIII share Y_atm with case VIII (γℓ = ST); fits differ (no merge).

## Reproducer choices
1. Alignment vectors taken as the exact surds printed in Eqs. 5.35–5.43 (agree with the printed 3-digit values).
   They were not re-derived from level-5 modular-form q-expansions at the fixed points; their consistency is
   supported by every Table 5 observable, the printed first PMNS columns and Table 6.
2. "Varied within its last quoted digit" read as ± half a unit of the last digit of m_a, r, η (all 8 corners).
   Immaterial here: tolerance (b) dominates for every observable, and with ± one unit the outcome is unchanged
   (largest deviation is ≤ 0.21 of tolerance).
3. Masses m2, m3, m_ββ tested at 1% (the PLAN gives 1% for mass ratios; m2/m3 also tested at 1%).
4. β (Majorana phase, quoted in Table 5) included in the admission test with the 0.5° phase tolerance; extracted
   in our PMNS convention after the chosen conjugation. All pass.
5. Eq. 3.11 prints M_ν = −M_D M_N M_Dᵀ (the inverse is missing; read as M_N⁻¹) and m_a = −y²v²/M with m_a > 0 in Table 5:
   the overall sign is an overall phase of m_ν, irrelevant to the observables and handled by the CONVENTIONS factor i.
6. CP pre-screen evaluated at three representative heavy-mass points (both orderings) since the ratio is free; the
   verdict does not depend on them.
7. χ² not recomputed (the admission test does not require it; the paper's χ² uses its own global-fit input, ref. [4]).

## Open questions for the human
- None blocking. All five admitted with a unique convention.
- Note for later phases: the paper states (Section 6) that X and XIII (s²12 = 0.269) are outside JUNO's 3σ range;
  the atlas's own JUNO cut (Section 3) will decide this.
- X/XIII and XI/XII are near-mirror pairs (μ↔τ plus CP conjugation). Under PLAN Section 4 they are four separate rows.
  If you want them flagged together in the atlas (e.g. a "mirror pair" note), that is a presentation choice, not
  covered by the plan.
