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
