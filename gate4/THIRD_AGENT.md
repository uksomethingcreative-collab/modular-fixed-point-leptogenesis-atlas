# Gate 4: third-agent resolution of the 5 disputed cases (PLAN Section 8 item 4)

Third, independent agent, 28 December 2026. Read: `gate4/COMPARISON.md`, `docs/PLAN.md` Sections 2, 5, 6 and A3, A5–A7,
`pipeline/CONVENTIONS.md`, `referee/reproducer_rulings.md` (R1–R13), `referee/phase2_check.md` (a)–(e),
`models/registry.json`, `models/fit.json`, `models/reproducers/G1.md`, `G8b.md`, `results/phase2|3/R61.json`,
`gate4/blind_A` and `gate4/blind_C` (REPORT.md, results, `m2103.py`), and the papers 2103.16311, 2309.15901, 1910.03460.
Own scripts and per-case JSON: `gate4/third/`. Nothing committed or pushed.

| Case | Atlas | Blind | Third agent | Agrees with |
|---|---|---|---|---|
| 50 `2607.07865_I12` (R61), M_atm < M_sol | success, 10^12.00 (merged grid) | fail | **success, 10^12.00** (merged grid; coarse-only: fail) | atlas |
| 55 `2103.16311_localmin1` | Not reproducible (R4) | Admitted | **Not reproducible** (ruling-consistent; R4 premise flagged) | atlas |
| 56 `2103.16311_localmin2` | Not reproducible (R4) | Admitted | **Not reproducible** (as 55) | atlas |
| 58 `2309.15901_CSD(1+√6)` | Not reproducible (R6) | Admitted | **Not reproducible** | atlas |
| 69 `1910.03460_A4_3RHN` | Not reproducible (R3) | Admitted | **Not reproducible** | atlas |

## Case 50 (R61, ordering M_atm < M_sol)

Own driver (`case50_driver.py`, `case50_verdict.py`): physics from `pipeline/atlas/solvers/mssm_dme.py` (tan β = 10,
Y = Ŷ√M/v, perturbativity |Y|/sin β ≤ 1, cap 2×10¹⁶); own 0.25 M₁ grid from 10⁸ to the top perturbative value at every
ratio point; strict sign-change rule (lowest onset only; fail if η one step below is ≤ 0, ruling (a)); refined midpoints
admitted only where the coarse neighbours change sign at a common M₁ (ruling (b), merged grid decides); bisection to 1/32
dex. Full positive side (12 coarse points plus all midpoints) at three inputs:

| Input | Refined points triggered | Succeeding ratio points | Pair | Bisected minimum (log₁₀ M₁) |
|---|---|---|---|---|
| Atlas benchmark (re-fit, `fit.json`) | 0.375, 0.625, 0.875, 1.125, 1.375, 1.625 | 1.125 (bracket 11.75/12.0, η 4.32e-10 / 6.19e-10), 1.25 (12.0/12.25, η 5.76e-10 / 7.99e-10) | 1.125/1.25 | 12.00 (at 1.125); 12.06 at 1.25 |
| Paper point, blind A's own encoder (printed 3-digit inputs) | same set | 1.125 (η(12.0) 6.22e-10), 1.25 (η(12.25) 8.06e-10) | 1.125/1.25 | 12.00 |
| Paper point, atlas R5 box point | 1.125, 1.375 (only 1.0–1.5 run) | 1.125, 1.25 | 1.125/1.25 | 12.00 |

All other positive-side points fail (0.25 by the sign-change rule; the rest never reach 6.1e-10). No coarse pair succeeds.
The atlas values are reproduced to the printed digits. **Verdict: success, minimum M₁ = 10^12.0 GeV, depending on the
merged grid (coarse-only: fail), as the atlas and ruling (b) record.** Ŷ from blind A's encoder and from `fit.json` agree
in all invariants to <0.3%, so the benchmark is not the cause. Cause: blind A's search shortcut (REPORT choice 5) at log
ratio 1.25 evaluated only 12.0 (5.78e-10), 13.0, 13.75, and skipped 12.25 and 12.5, where η ≈ 8.06e-10 and 8.1e-10
(clean bracket). Fragility to note: at 1.125 the success at 10^12.0 clears 6.1e-10 by only 1.5–2%. No effect on
survival or mini-split (T_RH,min comes from M_sol < M_atm).

## Cases 55, 56 (2103.16311 local minima)

Facts. App. B (Eqs. B.7, B.8) prints every charged-lepton/down input (α, β, α′, β′, ε, ε′, γ′_d/γ_d) for both minima;
φ̃ = 0.1 is stated in Sec. 5 for the numerical analysis as a whole (not only the global fit); τ = τ_ST is fixed. U_ℓ
itself is printed only at the global fit (Eq. 51). Own rebuild (`check_2103.py`): Eqs. (35)–(36) with Table 4 inputs give
|U_ℓ| equal to Eq. 51 to 1.3×10⁻⁴, so the "≈" in Eq. 35 hides no factor the printed couplings do not absorb (the G1
reproducer's worry). At the local minima, with the same element as the admitted global fit (conjugate m_ν, then U_ℓ):
sin²θ₁₂ 0.30714 / 0.30721, sin²θ₁₃ 0.02234 / 0.02231, sin²θ₂₃ 0.58281 / 0.58286, δ 158.23° / 158.23°, m₂/m₃ 0.17234 /
0.17232 (LM1); LM2 likewise (0.31343, 0.02239, 0.57138, 154.43°, 0.17171). Both are well inside tolerance. (I checked 4
of the 24 elements, not uniqueness; blind C reports a unique element.)

**Outcome under the binding rulings: Not reproducible (R4: "the local minima … are Not reproducible, because U_ℓ is not
printed").** **R4's factual premise looks wrong:** a printed U_ℓ is not needed. The plan rebuilds from the paper's inputs,
and here they are all printed and reproduce the paper's own global U_ℓ. If Josh overturns this part of R4, both minima
would be Admitted. No survivor impact: n_free 22 (low predictivity, lean, not counted). Blind C's leptogenesis success is
in M_atm < M_sol, which the atlas's natural range for this paper (R10/C4: M_sol/M_atm ∈ [10⁻³, 10⁻¹]) excludes. C's own
M_sol < M_atm fails over the full range, so inside the natural range both minima would fail, as R07 does.

## Case 58 (2309.15901 CSD(1+√6))

Facts checked in the paper (Eqs. 33, 35): the benchmark prints y_ℓ, r = 7.317×10⁻² and β = 1.2378 (unit not stated), and
then only "very close to the LMS best-fit point, with χ² ∼ 1.9". No mixing angle, δ, mass or mass ratio is quoted, and
neither m_a nor m_b is printed. Under R2, χ² does not decide admission, and R6 is explicit. Fitting the unprinted scale
(blind C fitted m_b; the G1 reproducer fitted m_a) is not in the Section 2 convention set. **Not reproducible.** R6's
premises are correct.

## Case 69 (1910.03460 A4_3RHN)

Facts (`check_1910_A4_3RHN.py`). Sec. 5 states G_e = Z₃^ST for this example. In the paper's A4 basis (Eq. 96, T
diagonal), ρ(ST) is **not** diagonal (|ρ(ST)| entries 1/3, 2/3; eigenvalues 1, ω, ω²), so U_e is a non-trivial
matrix (|U_e| entries 1/3 and 2/3). The statement "ρ(ST) is diagonal, U_e = 1" holds only in the S4 section's basis.
- With U_e from ρ(ST), under all 6 permutations and conjugation: **0 of 12 pass**. The best element misses by about 50×
  the tolerance summed over the observables.
- With U_e = 1, the case passes. s₁₂ is 0.289 against 0.310, and δ is off by 5.4°. Both are inside R1 tolerances built
  from joint corners of the input box plus A6, which are large for this quasi-degenerate spectrum: 0.057 for s₁₂ and 15°
  for δ.

So the paper's numbers correspond to diagonal charged leptons, contradicting its own stated stabiliser. Setting U_e = 1
replaces the stated fixed point, which is a misprint correction and not a convention-set element. **Not reproducible
(R3)**. R3's description is factually right. No survivor impact (n_free 5, SM proxy, lean).

## For Josh

1. **R4 on the 2103.16311 local minima rests on a wrong premise.** U_ℓ is rebuildable from printed inputs and verified
   against Eq. 51. If R4 is amended, cases 55 and 56 become Admitted. They are still not counted (low predictivity), and
   in the atlas's natural ratio range they would fail leptogenesis on blind C's own numbers. Until then the outcome is Not
   reproducible.
2. **Case 50:** the atlas is right. Blind A's "fail" comes from its disclosed M₁ search shortcut. The 10^12.0 minimum
   depends on the merged grid and has a margin of only about 2% (ruling (b) already flags this for the write-up).
