# G8a reproducer report: Δ(96) Modular Littlest Seesaw, normal-ordering cases N1–N21 (arXiv:2607.07865)

Scope: N1–N21 only (I1–I14 are a separate reproducer). Module: `pipeline/atlas/g8_no.py`. Scratch: `/tmp/g8a/work`.
No leptogenesis was run. Files written: this report and `g8_no.py` only.

## 1. Sources transcribed

| Item | Where | Use |
|---|---|---|
| Superpotential, Dirac and Majorana terms | Eq. (4.1), (4.3)–(4.4) | M_D = (y_atm v_atm, y_sol v_sol) v_u, v = U_a Y(⟨τ⟩) |
| M_R | text below Eq. (4.4): M_N = diag(M_atm, M_sol) | 2 RHN, diagonal |
| Light matrix, parameters | Eqs. (4.5)–(4.6) | M_ν = m_a v_atm v_atmᵀ + r e^(iη) v_sol v_solᵀ (m_a > 0, r, η) |
| PMNS | Eqs. (4.9), (4.12)–(4.13) | U_PMNS = Q_ℓ P_ℓ U_ℓ† U_ν, U_νᵀ M_ν U_ν diagonal |
| ρ(S), ρ(T) | Table 10 (T-diagonal basis) | ρ of a word = product left to right |
| VVMF alignments at τ_S = i, τ_ST = ω | Table 3 (lowest and next-to-lowest weight) | Y(γτ₀) = ρ(γ) Y(τ₀), overall factor dropped as the paper says |
| Singlet CG | Table 11: 3⊗3̄ → α₁β₁+α₂β₂+α₃β₃; 3̂⊗3̂ → α₁β₁+α₃β₂+α₂β₃ | U_a = 1 (3, 3̄), U_a = P₂₃ (3̂) |
| U_ℓ | Table 4 (Z₃^ST per ρ_ℓ; Z₈^T = 1) | charged-lepton basis |
| Case definitions | Table 6 (ρ_ℓ, G_ℓ, P_ℓ, Y_atm, Y_sol, fixed column) | one row per case |
| Best fit and predictions | Table 7 (η/π, m_a, r, χ², s13, s12, s23, δ/π, β/π, m2, m3, m_ee) | admission |
| Ranges | Table 8 | not used (not a region-validated model) |

**General encoder.** All 21 cases are built by one encoder from those tables; per case only the Table 6 row and Table 7 row
are typed. Built-in checks (`g8_no._check()`), all passing:
- every Table 3 alignment is an eigenvector of ρ(S) with eigenvalue i^k (τ = i) or of ρ(ST) with eigenvalue e^(−iπk/3)
  (τ = ω), as automorphy requires (residual < 2e-15 for all 24 entries) — a check on the transcription of Table 3 and Table 10;
- the fixed PMNS column |P_ℓ U_ℓ† (v_atm × v_sol)/|…|| reproduces Table 6's column for all 21 cases (TM1 (√(2/3), 1/√6, 1/√6)
  for N1–N8; the printed 3-digit columns for N9–N21);
- **hand check (N8):** in the charged-lepton mass basis the paper's v_atm ∝ (1, 1−√6, −(1+√6)) and v_sol ∝ (0, 1, 1), i.e.
  CSD(1−√6) after a τ-row sign; N7 likewise reproduces the CSD(1+√6) structure, as the paper states (Section 5.1).
  Note: in N7 and N8 it is the paper's *N_atm* that carries the (1, n, 2−n) "solar-type" direction and *N_sol* the (0, 1, −1)
  one; named states follow the paper's labels (CONVENTIONS), so the heavy-ordering verdict for N7/N8 should be read with this in mind.

Fit scale: low scale, against NuFIT 6.1 with SK (Table 5); no running. The model is written as a superpotential (H_u, H_d), so it
is supersymmetric; **tan β is not stated** → 10 (PLAN default). Ŷ uses v (= v_u convention), independent of tan β.

## 2. Convention search and admission

Pre-listed set tried automatically for each case: the six permutations P, overall conjugation, with conjugation applied either
to the paper's M_ν before the U_ℓ rotation ("conj+rot") or after it ("rot+conj"); Y vs Yᵀ is not applicable (vectors);
the paper states no rephasing beyond the unphysical Q_ℓ. 24 elements per case.

**Result: in every case the only passing element (under any tolerance reading) is P = the paper's own P_ℓ with conj+rot**,
m = P_ℓ U_ℓ† M_ν* U_ℓ* P_ℓᵀ, which is exactly the paper's U_PMNS = P_ℓ U_ℓ† U_ν read in our m = U d Uᵀ convention. For
Z₈^T cases (U_ℓ = 1) conj+rot and rot+conj are the same matrix. For N7 (3̂₀, Z₃^ST) rot+conj also passes under the
output-rounding reading, but gives the same Ŷ (`same_fit` true), so the verdict is unaffected. The chosen element reproduces
the paper's δ itself, not its conjugate. Stored in `TwoRHNModel` form as U_ℓ → U_ℓ*, conj = True, perm = P_ℓ (as `g1.py`).

Tolerance (PLAN Section 2): max of (a) the largest change of the observable when η, m_a, r are each varied by ±½ unit of
their last printed digit (3×3×3 grid), and (b) 0.5° in θ_ij, δ, β; 1% for m2, m3, m_ee. Observables tested: s12, s13, s23,
δ, β, m2, m3, m_ee. χ²_min was not recomputed (needs the NuFIT 6.1 profiles; not an admission observable).

| Case | ρℓ, Gℓ, Pℓ | rebuilt s12 / s13 / s23 / δ/π / β/π / m2 / m3 / mee | paper (Table 7) | largest miss vs strict tolerance | verdict |
|---|---|---|---|---|---|
| N1 | 3₀, Z3^ST, P321 | 0.3181 / 0.02239 / 0.5437 / 1.561 / 1.241 / 8.650 / 50.24 / 3.319 | 0.3180 / 0.02247 / 0.546 / 1.56 / 1.24 / 8.68 / 50.1 / 3.32 | beta: 0.26° vs 0.60° | Admitted |
| N2 | 3₀, Z3^ST, P321 | 0.3179 / 0.02263 / 0.4571 / 1.440 / 0.757 / 8.655 / 50.17 / 3.328 | 0.3179 / 0.02266 / 0.457 / 1.44 / 0.757 / 8.66 / 50.2 / 3.33 | d: 0.07° vs 0.50° | Admitted |
| N3 | 3₀, Z3^ST, P312 | 0.3182 / 0.02221 / 0.4499 / 1.429 / 1.631 / 8.758 / 50.19 / 2.978 | 0.3183 / 0.02205 / 0.450 / 1.43 / 1.63 / 8.70 / 50.1 / 2.96 | mee: 0.61% vs 1.00% | Admitted |
| N4 | 3₀, Z3^ST, P312 | 0.3182 / 0.02226 / 0.5565 / 1.580 / 0.360 / 8.653 / 50.38 / 2.978 | 0.3180 / 0.02248 / 0.555 / 1.58 / 0.362 / 8.69 / 50.1 / 2.98 | m3: 0.56% vs 1.01% | Admitted |
| N5 | 3̄₀, Z3^ST, P321 | 0.3178 / 0.02278 / 0.5460 / 1.564 / 0.404 / 8.664 / 50.00 / 3.023 | 0.3180 / 0.02255 / 0.545 / 1.56 / 0.402 / 8.68 / 50.1 / 3.01 | d: 0.66° vs 0.50° | Pending ruling (passes only with output rounding) |
| N6 | 3̄₀, Z3^ST, P321 | 0.3181 / 0.02229 / 0.4573 / 1.440 / 1.601 / 8.678 / 50.18 / 2.982 | 0.3181 / 0.02237 / 0.457 / 1.44 / 1.60 / 8.67 / 50.2 / 2.98 | beta: 0.17° vs 0.50° | Admitted |
| N7 | 3̂₀, Z3^ST, P321 | 0.3177 / 0.02291 / 0.4522 / 1.434 / 0.462 / 8.665 / 50.27 / 2.327 | 0.3177 / 0.02293 / 0.452 / 1.43 / 0.463 / 8.66 / 50.2 / 2.32 | d: 0.72° vs 0.50° | Pending ruling (passes only with output rounding) |
| N8 | 3̂₀, Z3^ST, P321 | 0.3180 / 0.02255 / 0.5522 / 1.573 / 1.529 / 8.663 / 50.26 / 2.313 | 0.3179 / 0.02256 / 0.554 / 1.57 / 1.53 / 8.68 / 50.2 / 2.31 | d: 0.53° vs 1.03° | Admitted |
| N9 | 3₀, Z8^T, P132 | 0.3001 / 0.02232 / 0.5281 / 0.913 / 1.944 / 8.664 / 50.05 / 3.458 | 0.3001 / 0.02237 / 0.528 / 0.913 / 1.94 / 8.68 / 50.1 / 3.47 | beta: 0.67° vs 0.50° | Pending ruling (passes only with output rounding) |
| N10 | 3₀, Z8^T, P312 | 0.3003 / 0.02209 / 0.5289 / 1.086 / 0.059 / 8.697 / 50.06 / 3.459 | 0.3001 / 0.02235 / 0.528 / 1.09 / 0.0558 / 8.68 / 50.2 / 3.46 | d: 0.74° vs 0.50° | Pending ruling (passes only with output rounding) |
| N11 | 3₀, Z8^T, P312 | 0.3151 / 0.02232 / 0.5685 / 1.340 / 1.997 / 8.664 / 50.04 / 2.291 | 0.3151 / 0.02230 / 0.568 / 1.34 / 2.00 / 8.69 / 50.1 / 2.30 | beta: 0.63° vs 0.79° | Admitted |
| N12 | 3₀, Z3^ST, P231 | 0.3122 / 0.02239 / 0.5405 / 0.886 / 0.618 / 8.671 / 50.17 / 3.208 | 0.3122 / 0.02242 / 0.540 / 0.886 / 0.618 / 8.68 / 50.1 / 3.21 | m3: 0.14% vs 1.00% | Admitted |
| N13 | 3₀, Z3^ST, P231 | 0.3122 / 0.02247 / 0.5405 / 1.115 / 1.379 / 8.665 / 50.21 / 3.207 | 0.3121 / 0.02249 / 0.540 / 1.12 / 1.38 / 8.68 / 50.2 / 3.21 | d: 0.83° vs 0.50° | Pending ruling (passes only with output rounding) |
| N14 | 3̄₀, Z3^ST, P231 | 0.3239 / 0.02266 / 0.5439 / 1.445 / 0.585 / 8.644 / 50.37 / 2.880 | 0.3240 / 0.02259 / 0.542 / 1.44 / 0.588 / 8.68 / 50.2 / 2.88 | d: 0.91° vs 1.57° | Admitted |
| N15 | 3̄₀, Z3^ST, P213 | 0.3241 / 0.02236 / 0.4563 / 1.555 / 1.414 / 8.611 / 50.48 / 2.872 | 0.3241 / 0.02243 / 0.460 / 1.56 / 1.41 / 8.68 / 50.1 / 2.87 | m3: 0.76% vs 1.29% | Admitted |
| N16 | 3̄₀, Z8^T, P132 | 0.3150 / 0.02287 / 0.4910 / 1.042 / 0.052 / 8.722 / 49.80 / 3.751 | 0.3152 / 0.02259 / 0.492 / 1.04 / 0.0500 / 8.68 / 50.1 / 3.74 | d: 0.38° vs 0.65° | Admitted |
| N17 | 3̄₀, Z8^T, P132 | 0.3153 / 0.02247 / 0.4927 / 0.960 / 1.951 / 8.677 / 50.06 / 3.735 | 0.3152 / 0.02258 / 0.492 / 0.961 / 1.95 / 8.68 / 50.2 / 3.74 | beta: 0.14° vs 0.50° | Admitted |
| N18 | 3̄₀, Z8^T, P123 | 0.3067 / 0.02216 / 0.4509 / 1.647 / 1.250 / 8.700 / 50.09 / 2.692 | 0.3067 / 0.02213 / 0.451 / 1.65 / 1.25 / 8.69 / 50.1 / 2.69 | d: 0.58° vs 0.50° | Pending ruling (passes only with output rounding) |
| N19 | 3̄₀, Z8^T, P312 | 0.3063 / 0.02258 / 0.5528 / 1.360 / 0.737 / 8.663 / 50.01 / 2.686 | 0.3065 / 0.02242 / 0.552 / 1.36 / 0.741 / 8.68 / 50.1 / 2.69 | beta: 0.75° vs 1.07° | Admitted |
| N20 | 3̄₀, Z8^T, P312 | 0.2925 / 0.02239 / 0.4611 / 1.369 / 1.023 / 8.652 / 50.25 / 3.383 | 0.2925 / 0.02235 / 0.460 / 1.37 / 1.02 / 8.67 / 50.2 / 3.38 | beta: 0.53° vs 0.50° | Pending ruling (passes only with output rounding) |
| N21 | 3̄₀, Z8^T, P123 | 0.2924 / 0.02254 / 0.5411 / 1.634 / 0.977 / 8.684 / 50.06 / 3.385 | 0.2925 / 0.02238 / 0.541 / 1.63 / 0.976 / 8.68 / 50.1 / 3.38 | d: 0.71° vs 0.50° | Pending ruling (passes only with output rounding) |


Summary of readings (number of cases passing, always with the single element above):
- strict (inputs ±½ digit): **13** — N1, N2, N3, N4, N6, N8, N11, N12, N14, N15, N16, N17, N19;
- inputs ±1 digit: 15 (adds N5, N10);
- strict plus the paper's own output rounding (½ unit of the printed digit of each observable): **21**.

The 8 strict failures (N5, N7, N9, N10, N13, N18, N20, N21) miss only δ or β, by 0.53–0.83°, which is inside the rounding of
δ/π and β/π as printed (2 decimals = ±0.9°). Everything else (angles, masses, m_ee) agrees. These are recorded as
**pending ruling** (in `PENDING`, not `MODELS`), following the precedent in `g1.py`. If the human allows output rounding,
all 21 are Admitted with a unique convention. None is "convention-ambiguous"; none is "not reproducible" in substance.

## 3. Structure, ratios, predictivity (all 21 cases identical in these respects)

- Heavy neutrinos: 2 (N_atm, N_sol). M_R diagonal (no Takagi needed).
- Heavy-mass ratio M_sol/M_atm: **free** (y_atm, y_sol absorb it, Eq. 4.6; Ŷ independent of the heavy masses).
- Free real parameters in the light fit: 3 (m_a, r, η) → not low-predictivity.
- tan β = 10 (not stated); labels: none of "paper-fit"/"high-scale" apply.

## 4. Tree-level CP pre-screen (PLAN Section 5)

Evaluated at the benchmark with M_atm/M_sol = 10 and 0.1 (ratios free; Ŷ unchanged). No degeneracy (M_R ratio free, scan
excludes |x−1| < 0.1). **All 21: non-zero ("normal")** — both unflavoured Im[(Ŷ†Ŷ)₁₂²] and the flavoured invariants are
non-zero, max |ε| ~ 1e-6 at M₁ = 1e11 GeV, far above 1e-12 of Davidson–Ibarra.

Ŷ invariants (Ŷ in √meV units, columns atm, sol; |Ŷ_α i|, (Ŷ†Ŷ), Im[(Ŷ†Ŷ)₁₂²]):

| Case | |Ŷ| atm (e, μ, τ) | |Ŷ| sol (e, μ, τ) | (Ŷ†Ŷ)₁₁ | (Ŷ†Ŷ)₂₂ | |(Ŷ†Ŷ)₁₂| | Im[(Ŷ†Ŷ)₁₂²] |
|---|---|---|---|---|---|---|
| N1 | 1.822, 1.877, 4.147 | 0, 4.672, 4.672 | 24.04 | 43.65 | 24.79 | +611.8 |
| N2 | 1.824, 4.153, 1.880 | 0, 4.663, 4.663 | 24.10 | 43.49 | 24.78 | −611.2 |
| N3 | 0, 4.96, 4.96 | 1.726, 1.263, 4.715 | 49.20 | 26.80 | 29.65 | −836.1 |
| N4 | 0, 4.94, 4.94 | 1.726, 4.714, 1.263 | 48.80 | 26.80 | 29.53 | +837.3 |
| N5 | 2.637, 5.274, 5.274 | 2.174, 3.318, 6.208 | 62.58 | 54.27 | 54.43 | +2045.8 |
| N6 | 2.635, 5.270, 5.270 | 2.181, 6.229, 3.329 | 62.48 | 54.65 | 54.58 | −2063.5 |
| N7 | 1.525, 5.262, 2.211 | 0, 5.586, 5.586 | 34.90 | 62.40 | 41.74 | −1208.5 |
| N8 | 1.521, 2.205, 5.247 | 0, 5.601, 5.601 | 34.70 | 62.74 | 41.73 | +1192.2 |
| N9 | 0.717, 5.447, 3.885 | 1.946, 0.806, 3.543 | 45.27 | 16.99 | 18.32 | −312.9 |
| N10 | 0.718, 5.452, 3.888 | 1.948, 0.807, 3.547 | 45.36 | 17.03 | 18.36 | +315.8 |
| N11 | 0.734, 5.574, 3.975 | 1.658, 0.687, 3.018 | 47.41 | 12.32 | 12.28 | −120.9 |
| N12 | 0.671, 5.702, 4.354 | 1.671, 2.643, 1.671 | 51.91 | 12.57 | 14.75 | −174.1 |
| N13 | 0.671, 5.702, 4.354 | 1.671, 2.643, 1.671 | 51.91 | 12.57 | 14.75 | +175.4 |
| N14 | 0.597, 7.387, 5.248 | 1.786, 6.667, 2.440 | 82.47 | 53.59 | 63.12 | +1845.9 |
| N15 | 0.597, 5.251, 7.392 | 1.784, 2.437, 6.658 | 82.57 | 53.45 | 63.08 | −1843.3 |
| N16 | 1.200, 4.722, 2.490 | 1.813, 4.377, 5.634 | 29.94 | 54.18 | 34.46 | −1001.8 |
| N17 | 1.200, 4.722, 2.490 | 1.813, 4.377, 5.634 | 29.94 | 54.18 | 34.46 | +1009.7 |
| N18 | 1.574, 0, 3.800 | 0.509, 4.523, 5.888 | 16.92 | 55.38 | 22.39 | +321.7 |
| N19 | 1.574, 3.800, 0 | 0.507, 5.871, 4.510 | 16.92 | 55.06 | 22.32 | −332.8 |
| N20 | 1.814, 4.379, 3.352 | 0.402, 4.648, 3.571 | 33.70 | 34.51 | 26.99 | −715.4 |
| N21 | 1.814, 3.352, 4.379 | 0.402, 3.571, 4.648 | 33.70 | 34.51 | 26.99 | +717.0 |

## 5. Duplicates and mirror pairs (current `dedup.same_fit`, with the per-family floor)

- **Duplicates within N1–N21: none.** No pair is `same_fit`.
- **Near-mirror pairs (μ↔τ swap + CP conjugation), passing `same_fit` at 1%:** N1/N2, N3/N4, N14/N15.
- **Near-mirror at the structural level but outside 1% at the printed best fits** (max relative deviation of invariants):
  N7/N8 (1.4%), N5/N6 (2.1%), N18/N19 (3.8%), N20/N21 (6.1%).
- **Exact CP-conjugate structures** (identical |Ŷ|, CP invariants of opposite sign; best fits differ slightly, 1.3–3.5%):
  N9/N10, N12/N13, N16/N17. These give η_B of opposite sign at the same masses. All stay separate rows, named as pairs.
- N11 has no partner.
- **Cross-group (informational, not de-duplicated here):** N8 is `same_fit` with G1's `2312.09010_natural`, and its near-mirror
  is G1's `2601.09598_S4p_B`; N7 is the near-mirror of `2312.09010_natural`. This is the paper's own statement that N7/N8 are the
  S4 CSD(1±√6) Modular Littlest Seesaw. The lead should merge across groups.

## 6. Reproducer choices and ambiguities

1. **Conjugation order.** "Overall conjugation" read as conjugating the paper's M_ν before the U_ℓ rotation (= U_ℓ → U_ℓ* in
   `TwoRHNModel`); both orders were tried; only this one passes where they differ (Z₃^ST cases). Same reading as G1.
2. **Table 3 normalisation.** Used exactly as printed ("overall factor omitted… used in place of the true VEVs"); the factor
   (cτ+d)^k for images is also dropped (alignment = ρ(g)Y(τ₀), as Table 6 writes it). m_a and r depend on this choice; the rebuild
   reproduces m2, m3 and m_ee at the paper's m_a, r, confirming it.
3. **Word convention** ρ(g₁g₂) = ρ(g₁)ρ(g₂), product left to right; confirmed by all 21 fixed columns.
4. **3̄ ⊗ 3 contraction** (L ~ 3̄₀ in N5, N6, N14–N21) taken as the same δ-contraction as 3 ⊗ 3̄ listed in Table 11.
5. **N12/N13**: L ~ 3₀ with Y ~ 3̄₁ gives a 1₁ singlet, so N^c must be 1₁; not stated, irrelevant to the masses.
6. **Supersymmetric, tan β unstated → 10.** Low-scale fit, no running.
7. **Admission tolerance reading**: strict (±½ input digit) used for `MODELS`; output-rounding cases put in `PENDING`.

## 7. Open questions for the human

1. Rule on the 8 pending cases (N5, N7, N9, N10, N13, N18, N20, N21): their only misses (δ or β, 0.53–0.83°) are below the
   paper's printed rounding of δ/π, β/π (±0.9°). Allowing output rounding admits all 21.
2. N7/N8 duplicate G1 cases (2312.09010 natural, 2601.09598 S4′ B); cross-group merge is for the lead.
3. In N7/N8 the paper's "atm"/"sol" labels are swapped relative to the usual Littlest Seesaw roles; confirm that named states
   follow the paper's labels.
