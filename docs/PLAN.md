# Pre-registered plan (draft v0.1, 22 December 2026; to be refereed before any computing)

Everything below is fixed before any leptogenesis is computed for a new model. Changes after that
point are allowed only as dated amendments at the end of this file, each with its reason, and any
result affected is reported under both the original and the amended rule.

## 1. Question and outputs

**Question.** Among published modular-symmetry lepton models with every modulus exactly at a fixed point
and a type-I seesaw (`docs/SCOPE.md`), which can produce the observed baryon asymmetry by thermal
leptogenesis, under which heavy-neutrino orderings and mass scales, and which of those survive JUNO and,
for supersymmetric models, the gravitino bound?

**Outputs.**
1. The atlas table: one row per distinct model (Section 3), with its admission status, JUNO status,
   leptogenesis status, required ordering and minimum M₁, SUSY/gravitino status, tier flags, and its
   low-energy predictions (δ, sin²θ₂₃, m_ββ, mass ordering) for DUNE, Hyper-K and 0νββ.
2. The validated, reusable pipeline: model files plus the leptogenesis runner.
3. A descriptive map of the survivors in the (δ, sin²θ₂₃) plane (Section 8).

## 2. Admission: rebuilding each model from its paper

- Each case is rebuilt from the downloaded PDF alone, citing equation and table numbers.
- **Admission test.** At the paper's best-fit parameters, the rebuild must reproduce every observable the
  paper quotes (sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ, Δm² ratios or masses, m_ββ where given) to the precision the
  paper quotes, and in any case within 0.5° for angles and phases and 1% for mass ratios. Region-validated
  models (tier flag) must reproduce the paper's allowed ranges instead.
- **Failure.** A case that cannot be admitted after one documented attempt to resolve conventions (basis,
  conjugation, rephasing, label order) is recorded as "not reproducible" with the discrepancy. It is not
  patched to fit, and it is not run.
- **Conventions.** All rebuilds are expressed in one convention (`pipeline/CONVENTIONS.md`, written before
  the reproducers start): Dirac Yukawa as rows e, μ, τ and columns N_i in the charged-lepton mass basis;
  PDG parametrisation; ULYSSES's complex-conjugation convention handled as in the A5 analysis, with the
  sign fixed by reproducing the paper's δ.
- **Running.** Low-energy predictions come from the paper's own fit. For papers that fit at the GUT scale,
  the reproducer uses the paper's stated running conventions for the admission test; leptogenesis uses the
  high-scale Yukawa matrices the paper itself provides.

## 3. De-duplication

Two admitted cases are the same atlas model if, at their admitted parameter points, their Dirac Yukawa
matrices (charged-lepton mass basis) and right-handed mass matrices agree up to rephasing of lepton
fields and relabelling of heavy states, to 1% in every entry. Cases that share a light-neutrino texture but
differ at high energy stay separate. Duplicates are listed under one row, with every source paper credited.

## 4. JUNO and oscillation inputs

- **Primary sin²θ₁₂ cut:** JUNO's 207-day preliminary result (July 2026), sin²θ₁₂ = 0.3036 ± 0.0064.
  A model passes if its predicted sin²θ₁₂, anywhere in its own fit region (Section 5), lies within 3σ.
- **Robustness check:** the published 59-day value, 0.3092 ± 0.0087. Any model whose status differs
  between the two is flagged.
- Other parameters: NuFIT 6.1, 3σ ranges, for the fit-region sampling only.
- Models failing JUNO are still run through leptogenesis (cheap) and reported, but they are not counted
  as survivors.

## 5. Parameter points

- **Benchmark:** the paper's best fit.
- **Fit region:** for models with a best fit, sample the model's own parameters around it, keeping points
  with Δχ² ≤ 9 against current oscillation data (as in the A5 preflight), with at least 20 points per
  model. Leptogenesis conclusions are reported at the benchmark and checked at every sampled point.
- **Heavy masses.** Where the model fixes the heavy-neutrino mass ratios, they are used as given and only
  the overall scale is scanned. Where they are free (most 2RHN models), scan M₁ = 10^9–10^14 GeV and
  each independent ratio over 10⁻³–10³, on a fixed logarithmic grid recorded in the run files.

## 6. Leptogenesis

- **Code:** ULYSSES 3.0.2 with the 2BE2F fix already validated in the A5 work (or the upstream fixed
  release once available; both are recorded).
- **Primary treatment:** flavoured density-matrix equations matched to the flavour regime (three-flavour
  below about 10⁹ GeV, two-flavour from 10⁹ to 10¹² GeV, unflavoured above), with vanishing initial
  heavy-neutrino abundance. **Secondary:** thermal initial abundance, and a Boltzmann cross-check at every
  model's minimum-M₁ point.
- **Success:** η_B ≥ 6.1×10⁻¹⁰ with the correct sign somewhere on the scan, consistent with the model's
  predicted δ (no CP-conjugate flipping). Reported quantities: the ordering(s) that work and the minimum M₁.
- **Treatment dependence:** a result that holds in the primary treatment but not in the Boltzmann check
  (or the reverse) is labelled "treatment-dependent", as in the A5 note.
- **Zero by construction.** If the tree-level CP asymmetry vanishes identically (exactly degenerate heavy
  neutrinos, or a Dirac matrix proportional to a unitary matrix), the result is reported as "zero at tree
  level". No splitting, resonance or higher-order effect is tuned in. Separately, the model may be
  reported with the single most natural correction the source paper itself names, if it names one.
- **Supersymmetric models:** the MSSM density-matrix treatment from the A5 analysis, at tan β = 10 (and 2
  and 30 as systematics). The gravitino bound is applied with the categories from the A5 analysis
  (gravitino masses of 0.1–1 PeV and above about 1–40 PeV), and the reheating temperature is set to M₁.

## 7. Validation gates (in order; each must pass before the next step)

1. **A5 reproduction.** The pipeline reproduces the published a5-modular-leptogenesis results for cases
   I–IX (orderings and minimum M₁ to within 10%) before any new model is run.
2. **Benchmark:** the King, Molina Sedgwick and Rowley (2018) Littlest Seesaw benchmark is reproduced as in
   the A5 note (signs and ε, K to three figures).
3. **Blind cross-check:** a separate agent rebuilds a random 20% of admitted models (at least one per group)
   from the paper alone, without seeing the reproducer's code, and must reach the same admission result and
   the same leptogenesis conclusion.
4. **Red team** of the finished atlas before release.

## 8. The survivor map (descriptive only)

A survivor passes admission, the JUNO cut, and leptogenesis (and the gravitino bound, if supersymmetric).
Survivors are plotted in the (δ, sin²θ₂₃) plane, **separately for each heavy-neutrino ordering**, because
for a given model the required ordering is tied to the sign of sin δ. Models are not random draws from
any distribution, so no probabilities or significance levels are quoted. A "pattern" is reported only if
survivors from at least three different groups (`models/GROUPS.md`) share it; otherwise the map is
reported as showing no pattern.

## 9. Stopping and scale

- Groups are run in order of size of evidence for the atlas: G7 (validation), G1, G2–G6, G9–G11, then G8.
- If gate 1 or 2 fails, nothing new is run until the cause is found and recorded.
- If more than a third of the cases in a group fail admission, that group is paused and its conventions
  are reviewed before continuing.

## Amendments

(none yet)
