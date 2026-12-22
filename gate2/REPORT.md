# Gate 2: external benchmarks (interim, 22 December 2026)

**Status: not passed. Nothing new is run (PLAN Section 10) until each failure's cause is found and recorded.**

## Solver fix found by B2 (recorded first, because it affects gate 1)
The A5 density-matrix solver (`pipeline/atlas/solvers/mssm_dme.py`, SM and MSSM modes) failed with non-finite values
for heavy-mass ratios above about 300. The cause was numerical: scipy's finite-difference Jacobian, whose adaptive
step overflows when one heavy state decays far earlier than the other. Fix: the equations are linear in the abundances,
so the exact Jacobian is supplied (ATLAS change 4); K1 and K2 are evaluated smoothly (ATLAS change 2). The equations
are unchanged.
- SM mode against ULYSSES 2DME, B2 inputs, M2/M1 = 3 to 1000: agreement to 1.4e-4 or better at every ratio (before
  the fix: failures at 300 and 1000).
- Gate 1 re-run of all 383 MSSM and T_RH points with the fixed solver: 383 pass, worst |Δlog₁₀| 0.011
  (`gate1/solverfix/`). A5 never used ratios above 10, so its results are unaffected.

## B3: King, Molina Sedgwick and Rowley (2018)
- Criteria 1, 3 and 4 pass for all four cases: δ within 5° of Table 3; ULYSSES 2BE2F within 25% of the paper's
  recipe; 2BE2F and 2DME equal to A5's values to better than 2%.
- Criterion 2 (ε and K equal to their Eqs. 24–25 to 1%): |ε_τ|, |ε_e+μ|, K_τ and K_e+μ agree to better than 0.1%.
  But ε carries the **opposite sign** to the paper's printed values. Both conventions give a positive baryon
  asymmetry: the paper's Y_B formula carries the compensating sign. **Decision needed (Josh):** whether criterion
  2's "equal" is read up to this sign convention.

## B1: Mummidi and Patel (2021), three heavy states
- Inputs reproduce the paper's Yukawas (2e-5), heavy masses, Y_ν singular values, mixing angles and mass splittings.
- An independent investigation (`referee/gate2_B1_investigation.md`) confirms our Yukawa and conjugation from the
  paper's own definitions: with that Yukawa, the paper's analytic Eq. 45 gives η_B = +6.10e-10, matching its
  Table I value of 6.10e-10.
- The paper's Table I is not self-consistent: δ = 354.6° and m_ββ = 0.0082 eV cannot both be reached with its own
  angles and masses (physical m_ββ ≈ 0.0004 eV under every convention).
- ULYSSES 3DME with the confirmed Yukawa gives η_B = +4.4e-12 (thermal start). The investigator's independent solve
  of the paper's printed density-matrix equations (Eqs. 17–27, not ULYSSES) gives +5.3e-12. The paper's numerical
  4.2e-10 is not reproducible from its own printed equations. τ washout of N1 (K ≈ 4900) far exceeds τ
  decoherence there, so the paper's two-flavour analytic estimate does not hold.
- **Result: fails the gate criterion (η_B / 4.2e-10 = 0.01). Cause: the benchmark's published numerical value, not
  the pipeline.** Whether to replace B1 is a decision for Josh (BENCHMARKS.md allows it only by a dated amendment
  that keeps this failed result on record).

## B2: Chen, Ding, King and Li (2019), MSSM
- Transcription checks pass: sin²θ₁₂ 0.318, sin²θ₁₃ 0.0220, sin²θ₂₃ 0.599, δ 296.3°, m₂ 8.674 meV, m₃ 50.17 meV,
  m_ee 3.243 meV.
- MSSM solver (fixed), tan β = 5, M₁ = 3.992e10 GeV, M₂ = 10³ M₁, zero start: **Y_B = 2.44e-11** (paper 8.7e-11,
  ratio 0.28). Sneutrino-washout band: 3.94e-11 (×4/3) and 1.09e-11 (×4). M₂/M₁ = 100 gives a value 3.4% away, so
  the hierarchical limit is reached. **Main criterion: FAIL.**
- Fallback trigger: the SM supplementary run (ULYSSES 2DME, M₁ = 1.176e11 GeV) gives Y_B = 5.59e-11 (ratio 0.64),
  not off by the same factor as the MSSM run.
- Ratio test (pre-registered): our MSSM/SM at equal M₁ = 1.30, against the paper's 2.95 (|Δlog₁₀| = 0.35 > 0.2).
  **FAIL.**
- **Cause not yet found.** The supersymmetric enhancement in our solver (×1.3) is well below the paper's (×2.95).
  Candidates: the sneutrino washout and source normalisation, the flavour-coupling matrix A^MSSM, and scatterings.
  This blocks every supersymmetric verdict until it is resolved.

## Update, 22 December 2026 (later)

**MSSM solver, change 5 (physics fix).** The audit (`referee/gate2_B2_audit.md`) found that m*_MSSM lacked a factor
sin²β (m* = 8π v_u² H/M²), so K_MSSM was too small by sin²β. Fixed. Gate 1 re-run of the 383 MSSM and T_RH points:
376 within 0.1 in log₁₀ (median shift 0.004); 7 move further (`gate1/mstarfix/`). All 7 are cases near a sign change
of η_B: A5's "treatment-dependent" cases I, IV and IX, and V at the M_atm < M_sol ordering, at x = 3 and mostly
tan β = 5. **A5's headline supersymmetric results** (II and V–VIII, M_sol < M_atm) **move by less than 0.1 in log₁₀.**
This is an erratum for A5, largest at tan β = 2 (about 20% in K), and should be recorded there.

**B2: cause found and confirmed.** The paper's MSSM washout is half the physical value. Its Eq. 42 puts
Y_ℓ^eq + Y_ℓ̃^eq in a denominator where Y_ℓ^eq alone belongs, inherited from Antusch, King and Riotto
(hep-ph/0609038). Two independent referees agree:
- the audit (`referee/gate2_B2_audit.md`) re-solved the paper's printed equations: 8.706e-11, reproducing the paper;
- the adversarial second referee (`referee/gate2_B2_second_referee.md`) confirmed it by derivation, by Plümacher's
  equations, by Davidson–Nardi–Nir and the Fong–Nardi–Riotto review (inverse decays double the washout, giving
  Y_B^MSSM/Y_B^SM ≈ √2), and by the full calculation of Giudice et al. (ratio 1.37–1.42 read from its figures;
  physical form 1.38, halved form 0.69).
- Qualification: with Bose-Einstein slepton counting the correction is 4/3, not 2. The paper states
  Maxwell–Boltzmann, for which the factor 2 holds.
- With change 5, our MSSM solver gives Y_B = 2.33e-11 (paper 8.7e-11) and **MSSM/SM = 1.246 at equal M₁, exactly the
  audit's prediction for the paper's own equations with the physical washout (1.246).**
B2's published value therefore cannot validate any correct MSSM code. The pre-registered criterion fails, with the cause
in the benchmark. The ungated evidence that our MSSM solver is right is the agreement, term by term and to 0.2%,
with an independent solver of the paper's equations once the washout is corrected.

**B1′ (Fong and Patel 2025):**
- Admission passes: angles to 4 digits, and sin δ = −0.629 equals the type-I value. The paper quotes only sin δ;
  our full δ is 219°.
- ULYSSES 3DME gives η_B = 9.82e-11 from a zero start and 9.86e-11 from a thermal start. The paper's statement
  that the result does not depend on the initial abundance is reproduced.
- The reference is 2.46e-10, so the ratio is **0.40**, just outside the 0.5–2 window. **FAIL, cause not yet found.**
- First suspects, named before running: the paper's spectator effects, and its explicit-Yukawa flavour
  decoherence, which ULYSSES does not include. Investigation to follow.

**B1′: cause found** (`referee/gate2_B1prime_investigation.md`). An independent solver of the paper's own Eqs. 42–63
reproduces both anchors. With the paper's choices it gives Y_B−L = 9.51e-11 (zero start) and 9.86e-11 (thermal
start), against the paper's 9.84e-11. With ULYSSES's choices it gives 3.927e-11, against ULYSSES's 3.933e-11 (0.2%).
The ratio of 0.41 comes from legitimate differences of treatment, not an error on either side:
- the main factor is flavour decoherence: explicit charged-lepton Yukawa interactions, with an asymmetry reservoir in
  τ_R that is out of reach of N₁'s strong τ washout (K₁τ ≈ 3800), against ULYSSES's commutator damping, whose τ
  rate is also about 3.4× faster. Together these give about 0.24–0.37, depending on the order of the steps;
- spectator effects partly offset it: removing them gives ×1.6;
- small normalisation effects (m*, washout normalisation, starting temperature) contribute a few per cent to 9%.
ULYSSES's full CP matrices equal the paper's Eq. 28 entry by entry, with the projectors identical.

## Gate 2 outcome
Every benchmark failure now has its cause found and recorded (PLAN Section 10), so work may proceed:
- B3 passes (amendment A3);
- B1 is defective (its table is inconsistent and its numerical value cannot be reproduced; replaced under A4);
- B2's published MSSM washout is halved (confirmed by two referees); our solver matches the paper's equations once
  that is corrected;
- B1′ differs by treatment (decoherence model and spectators), reproduced from both sides to 0.2–3%.

**Consequence for the atlas** (stated as a limitation in the write-up): in strong τ-washout regimes, η_B carries a
treatment uncertainty of up to a factor of about 3 from the decoherence model and spectators. The atlas's
"decoherence-dependent" label (rates ×0.3 and ×3) partly covers the first. Spectator effects are not modelled.
