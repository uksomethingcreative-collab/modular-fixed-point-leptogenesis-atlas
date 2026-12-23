# Gate 4 blind cross-check, shard D (14 cases)

Rebuilt from the papers, `pipeline/CONVENTIONS.md` and PLAN Sections 2, 5 and 6 (A3, A5–A7). Per-case JSON is in
`results/<key>.json`; scripts are in this folder (`common.py`, `admission.py`, `lepto.py`, `case*.py`, `run*.py`, `save*.py`).
Leptogenesis used the vendored A5 MSSM DME solver (`mssm_dme.py`), one process at a time. ULYSSES was not needed.

**Reading note:** I also saw PLAN amendments A1, A2, A4, A8 and A9, and Section 8, while printing the end of PLAN.md. None of
them was used.

## Results

| key | admission | tree-level CP | leptogenesis (primary) |
|---|---|---|---|
| 1812.05620_fit1 | Admitted (2 equivalent elements: P=emt no conj, P=etm conj; same Y); label "paper inconsistency" (m_ee dropped, A7) | flavoured only | MSSM, tan β = 5. N_a lighter: success, M1min = 10^11.22 (at M_s/M_a = 10^0.25). N_s lighter: success, M1min = 10^11.19 (at M_a/M_s = 10^1.0), **only via the refined ratio grid** |
| 1812.05620_fit2 | Not reproducible | not assessed | not run |
| 1906.02208 | Admitted (unique: P=emt, conj) | normal | MSSM, tan β = 10 (not stated in the paper). Fixed ratio M_1/M_2 = 1.80, so N_2 is lighter: success, M1min = 10^10.34. N_1 lighter: not realisable |
| 2107.04042_NO | Admitted (P=emt, conj) | zero at tree level (Y = P23 W*, unitary) | not run |
| 2111.05674_NH | Not reproducible | not assessed | not run |
| 2111.05674_IH | Not reproducible (marginal) | not assessed | not run |
| 2212.10666-kN0_NO | Not reproducible (region) | not assessed; structurally zero (\|M_R\| eigenvalues all equal) | not run |
| 2212.10666-kN0_IO | Not reproducible (region) | as above | not run |
| 2401.17810 A/B/C × NO/IO (6) | Not reproducible | not assessed; structurally zero (Y ∝ unitary) | not run |

**Counts:** 3 admitted, 11 not reproducible, 0 convention-ambiguous. Tree-level CP for the admitted cases: 1 flavoured only,
1 normal, 1 zero. Orderings: 1812 fit1 succeeds in both orderings; 1906 succeeds in its only ordering.

## Choices and ambiguities (most important first)

1. **1812 fit1: which reading of the paper.** Eq. 43 taken literally, with the printed ξ̃ = 0.1, ṽ₂ = 0.01 and y^N = 1, puts
   weight 0.1 on the β-term. That gives θ13 = 14.2° (paper: 8.61°), so no convention element passes.
   - The paper calls y, y1, y2, y3 the "effective parameters" and says the VEV ratios "do not enter the fit directly". So I
     read the prefactors as absorbed: m ∝ ββᵀ + ααᵀ. On this reading every quoted observable is reproduced except m_ee.
   - m_ee contradicts the paper's own printed m2, m3, angles, δ and α23 = 180°: those give 3.73 or 1.48 meV, not 2.587 meV.
     So m_ee is dropped under A7.
   - If the atlas uses the literal reading, fit1 is Not reproducible.
   - I treated ξ̃, ṽ₂ and y^N as exact chosen values, not rounded ones. Read as rounded, the tolerance would be large enough
     to admit almost anything.
   - Fit 2 fails under both readings and at any weight.
2. **1812 fit1: heavy-mass ratio.** At fixed Ŷ the ratio is free, since rescaling y1, y2, y3 or ṽ₂ absorbs it, and the paper
   states no range. I scanned 10⁻³ to 10³. PLAN Section 4 calls these right-handed parameters "natural-range".
   - The paper's own value, M_a/M_s = ξ̃³ = 10⁻³, sits at the scan edge, and it fails there.
   - The N_s-lighter success comes from a window between 10^1.0 and 10^1.125. That window appears only after the
     sign-change refinement. On the coarse 0.25 grid this ordering fails ("windows narrower than one grid step fail").
3. **1906: fixed ratio.** Eq. 62 uses one common Dirac coupling. With Ŷ fixed, a different M_1/M_2 cannot be absorbed unless
   θ_R is 0° or 90°, so I classed the ratio as fixed at 1.80 rather than free. tan β = 10 is the default, because the paper
   states none.
4. **2111 IH.** Every observable passes for the element (U_ℓ*, P=emt, conj) except m_ee: 46.8 vs 47.5 meV, a 1.5% gap
   against a 1% tolerance. A rounding-box Monte Carlo reaches at most 47.05 meV. The paper's m_ee agrees with its own other
   numbers, so A7 does not apply. sin θ12 is barely fixed by the printed digits (it ranges from 0.30 to 0.72). An atlas
   verdict of Admitted would be a near-call disagreement. A supplementary leptogenesis scan was started but timed out and is
   not recorded. 2111 NH fails clearly (Δm²_atm 4.14 vs 2.47 ×10⁻³ eV²).
5. **2401.17810, "as printed".** The printed g and g′ fix the mass spectrum independently of any convention. That spectrum
   contradicts the printed α and the printed M2/M1 and M3/M1, which agree with each other. Reading the phases in degrees also
   fails.
6. **2212.10666 regions.** Only the Yᵀ reading gives NO points, and only over g 2.48–2.54 and |φ| ≤ 0.03π, against the
   paper's 2.35–2.68 and ±0.07π. No element gives IO points. I tested τν = i only, which the paper states is equivalent to
   τ2′. The λ ratios come from the text.
7. **Overall-scale fixing.** Where the paper prints no scale, I fixed it from one quoted quantity: Δm²31 for 1812, m_lightest
   for 2401. The rounding of that quantity was included in tolerance (a). Tolerance (a) is the sum over inputs of the larger
   one-sided change.
8. **Minimum-M₁ bisection.** Bisection stops at 0.031 in log₁₀, which meets the 0.05 requirement.
