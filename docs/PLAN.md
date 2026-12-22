# Pre-registered plan (draft v0.2, 22 December 2026)

v0.2 answers the first referee round (`referee/plan_v0.1_A.md`, physics; `referee/plan_v0.1_B.md`,
method). This file is authoritative: where `SCOPE.md`, `TEAM.md` or `GROUPS.md` differ, this file wins.

**Freezing.** After a second referee pass and Josh's sign-off, the commit is tagged `prereg-v1`. Nothing new
is computed before the tag exists. After that, changes go only through dated amendments at the end of this
file. Each amendment states which results had been seen when it was written and needs Josh's sign-off.
Any result it affects is reported under both the old and the new rule.

## 1. Question and outputs

**Question.** Among published modular-symmetry lepton models with every modulus exactly at a fixed point and
a type-I seesaw (`SCOPE.md`), which can produce the observed baryon asymmetry by thermal leptogenesis? Under
which heavy-neutrino orderings and mass scales? And which of those survive JUNO and, for supersymmetric
models, each gravitino category?

**Outputs.**
1. The atlas table: one row per distinct model (Section 4), with its admission status, χ² and JUNO pulls,
   tree-level CP status, leptogenesis verdict, ordering and minimum M₁, minimum T_RH, a verdict per
   gravitino category, tier flags, all labels from Section 7, and its predictions (δ, sin²θ₂₃, m_ββ, mass
   ordering).
2. The validated pipeline: model files plus the leptogenesis runner.
3. The descriptive map of Section 9.
4. A list of every case with its status, including "not reproducible", "convention-ambiguous" and "not run
   (budget)".

## 2. Conventions and admission

- **Conventions** are fixed in `pipeline/CONVENTIONS.md` before any reproducer starts: Dirac Yukawa rows
  e, μ, τ and columns N_i in the charged-lepton mass basis with N_i the mass eigenstates (Takagi
  factorisation when M_R is not diagonal), PDG parametrisation, and the ULYSSES conjugation convention as in
  the A5 analysis. Conventions change only by editing that file, the change applies to every model, and
  every model is then re-admitted.
- **Pre-listed convention set.** Each case is rebuilt under a fixed, finite set of conventions tried
  automatically: overall complex conjugation; the six charged-lepton permutations; the paper's stated
  rephasing. Nothing outside this set may be tried.
- **Admission test.** At the paper's best fit, the rebuild must reproduce every observable the paper quotes
  (sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ, mass ratios or masses, m_ββ where given). The tolerance is the larger of
  (a) the change in the observable when every input is varied within its last quoted digit, and (b) 0.5°
  for angles and phases, 1% for mass ratios. Region-validated models must reproduce the paper's ranges.
- **Outcomes.** "Admitted" if exactly one convention passes, or several pass and all give the same
  leptogenesis verdict. "Convention-ambiguous" if several pass with different verdicts: run and report all,
  but not counted as a survivor. "Not reproducible" if none passes: recorded with the discrepancy, not run.
- **GUT-scale fits.** The admission test uses the paper's stated running. For leptogenesis, the Yukawa
  matrix is run from the paper's scale down to each M_i at one loop with the paper's tan β, as in the A5
  analysis.

## 3. Goodness of fit and JUNO

- **Data.** NuFIT 6.1 for sin²θ₁₃, sin²θ₂₃, δ and both Δm². Before any run, check whether NuFIT 6.1
  already includes JUNO data and record the answer. JUNO's θ₁₂ is kept out of the χ² and tested separately.
- **Absolute fit cut.** Each model's best-fit χ² against these data (excluding θ₁₂) must be below the
  99.73% quantile for its number of degrees of freedom. Failures are reported, not counted as survivors.
- **Fit region.** Points with Δχ² ≤ 9 from the model's own minimum, using the same χ². The region is
  explored by direct minimisation, not sampling, for the quantities that decide pass or fail.
- **JUNO cut (primary).** The published 59-day result, sin²θ₁₂ = 0.3092 ± 0.0087. A model passes if the
  minimum or maximum of its predicted sin²θ₁₂ over its fit region (found by optimisation) lies within 3σ.
  When JUNO publishes the 207-day result in a journal or on arXiv, a dated amendment makes it primary.
- **JUNO (secondary).** The 207-day preliminary result, 0.3036 ± 0.0064. Every model's pull against both
  values is reported. Models whose status differs between the two are flagged.

## 4. De-duplication

- **Same structure:** two cases share a structure if they have the same modular group, fixed points,
  representations and weights in the neutrino sector, and so the same Dirac and right-handed matrices up to
  basis choice and free parameters.
- **Same fit:** two cases of one structure are merged into one atlas row only if, at their best fits, these
  basis-invariant, scale-normalised quantities agree to 1%: the singular values of the Dirac matrix divided
  by the largest; the ratios of the heavy masses where fixed; the CP invariants Im[(Y†Y)ᵢⱼ²] divided by
  their largest; and the light-neutrino observables. Otherwise they stay as separate fits of one structure.
- A planted duplicate (one case entered twice under different bases) must be merged by the procedure
  (Section 8).

## 5. Tree-level CP pre-screen (before any run)

For every admitted model, compute analytically and numerically whether every flavoured CP asymmetry vanishes
identically: for example exactly degenerate heavy neutrinos, or Y†Y proportional to the identity or real
(Dirac matrix proportional to a unitary or permutation matrix). Groups G2, G4, G9 (Model B) and G10 are
expected candidates.
- Such models are reported as "zero at tree level". They are not counted as survivors.
- One correction is run for them, in its own column: **radiative leptogenesis**, with the Yukawa matrix run
  from the paper's scale to M₁ in the SM or MSSM with the paper's tan β. The paper's scale and tan β fix it,
  so nothing is tuned. If the paper's scale is not stated, the correction is not run.

## 6. Leptogenesis

- **Code.** ULYSSES 3.0.2 with the validated 2BE2F fix, or the upstream fixed release (the version is
  recorded per run).
- **Primary treatment.** Three-flavour density-matrix equations with every heavy state included (2DME for
  2RHN models, 3DME for 3RHN models, with N₃ in), at every mass, with no switching between flavour regimes.
  Vanishing initial abundance. For supersymmetric models the primary is the MSSM version of the same
  equations, as in the A5 analysis, at the paper's own tan β (10 if it states none), with flavour
  decoherence rates scaled by (1 + tan²β).
- **Scan.** Named heavy states; the ordering is reported as a permutation of them.
  - M₁ from 10⁸ to 2×10¹⁶ GeV. Each independent mass ratio x from 10⁻³ to 10³, excluding the
    near-degenerate window |x − 1| < 0.1.
  - Coarse grid: 0.25 in log₁₀ for both M₁ and x. Then bisection in M₁ to 0.05 in log₁₀ to find the minimum
    M₁ for each ordering.
  - Perturbativity: every |Y_ij| ≤ 1 at every point, or the point is excluded.
  - A minimum at the edge of the scan is reported as "≤ 10⁸ GeV" (or "at upper edge"), not as a value.
- **Success.** η_B ≥ 6.1×10⁻¹⁰, with the sign fixed by the model's own predicted δ, over at least two
  adjacent grid points in x with no sign change.
- **Supersymmetric models.** The minimum reheating temperature needed is computed directly from the
  leptogenesis runs (as in the A5 note Section 5.2), not set equal to M₁. A verdict is given separately for
  each gravitino category: m₃/₂ = 0.1–1 PeV with a higgsino LSP; m₃/₂ ≈ 1–40 PeV; m₃/₂ ≳ 40 PeV. No single
  category is the headline. Survivor counts are given per category.

## 7. Survivors and labels

A model is a **survivor**, in a given gravitino category, if it is admitted, passes the absolute fit cut and
the primary JUNO cut, is not zero at tree level, and succeeds in the primary treatment at its benchmark
(and, if supersymmetric, passes that category).

These **labels** are reported but do not change survivor status:
- **fit-dependent:** the verdict differs somewhere in the fit region (checked with a 1D search in M₁ at the
  benchmark's ordering and x);
- **treatment-dependent:** the verdict differs with thermal initial abundance, the Boltzmann cross-check
  (only where valid), or ΔL = 1 scatterings;
- **tan β-dependent:** the verdict differs at tan β = 5 or 30;
- **washout-dependent:** the verdict differs with the sneutrino washout factor at 4/3 or 4;
- **resonant only:** success only inside |x − 1| < 0.1 (from a separate resonant run, reported apart).

Systematics are run only at each model's minimum-M₁ point.

## 8. Validation gates (each must pass before the next step)

1. **A5 regression,** with the A5 settings: cases I–IX reproduce the published orderings and minimum M₁
   to within 0.1 in log₁₀.
2. **External benchmarks:** King, Molina Sedgwick and Rowley (2018) as in the A5 note; one published
   three-heavy-neutrino benchmark (chosen and recorded in `pipeline/BENCHMARKS.md` before running); one
   published MSSM benchmark.
3. **Unit tests:** a model with Y†Y real gives zero asymmetry; the Davidson–Ibarra bound holds in the
   hierarchical limit; the Takagi factorisation reproduces a known non-diagonal case; the planted duplicate
   is merged.
4. **Blind cross-check:** a separate agent, given only the paper and `CONVENTIONS.md`, rebuilds every
   survivor, every "not reproducible" case, and a 20% random sample of the rest (seed fixed in this file
   at freezing). Agreement means the same admission outcome, the same tree-level CP status, the same
   ordering verdict, and minimum M₁ within 0.1 in log₁₀. Disagreements go to a third agent; all three
   results are recorded and the case is labelled "disputed" until resolved.
5. **Red team** of the finished atlas before release.

## 9. The descriptive map

- All admitted models are plotted in the (δ, sin²θ₂₃) plane, failures and survivors in different symbols,
  separately for each heavy ordering. The CP-conjugate image (δ → 360° − δ) of each model is shown too,
  with its own (opposite) ordering, because papers publish only one conjugate.
- **Candidate patterns, fixed now:** (P1) the sign of sin δ among survivors that need a given ordering;
  (P2) the octant of θ₂₃ among survivors; (P3) whether survivors avoid any δ quadrant.
- A candidate pattern is reported as holding only if it holds for survivors from at least three different
  groups and at least three different papers. All three outcomes are reported whatever they are, with
  counts by distinct model and by paper. Models are not random draws, so no probabilities are quoted.

## 10. Budget, order and stopping

- **Budget:** 300 core-hours in total, recorded per run. The real cost per model is measured during gate 1
  and recorded here, by amendment, before group G1 starts.
- **Order:** gates 1–3, then G7 (cases X–XIV), G1, G2–G6, G9–G11, then G8 (Δ(96)).
- **Lean mode:** models failing the fit or JUNO cut, and low-predictivity models, are run at the benchmark
  coarse grid only.
- Models not reached within the budget are listed as "not run (budget)", never silently dropped.
- If gate 1 or 2 fails, nothing new is run until the cause is found and recorded.

## Amendments

(none yet)
