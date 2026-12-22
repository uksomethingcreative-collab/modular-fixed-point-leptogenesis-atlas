# Pre-registered plan (draft v0.3, 22 December 2026)

v0.2 answered the first referee round (`referee/plan_v0.1_A.md`, physics; `referee/plan_v0.1_B.md`,
method). v0.3 answers the second (`referee/plan_v0.2_round2.md`, items N1–N10), with two decisions by Josh:
supersymmetric three-heavy-neutrino models use the SM solver as a labelled proxy in v1 (a three-state MSSM
solver is deferred to v2), and the radiative correction for zero-at-tree-level models is dropped. This file is authoritative: where `SCOPE.md`, `TEAM.md` or `GROUPS.md` differ, this file wins.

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
- **GUT-scale fits.** The admission test uses the paper's stated running. For leptogenesis, the paper's
  high-scale Yukawa matrix is used without further running (no MSSM running code with heavy-neutrino
  thresholds exists in this project), labelled "high-scale Yukawa, not run". These models are run at the
  paper's own best fit only (labelled "paper-fit"); their fit region is not explored.

## 3. Goodness of fit and JUNO

- **Data.** NuFIT 6.1 for sin²θ₁₃, sin²θ₂₃, δ and both Δm². Before any run, check whether NuFIT 6.1
  already includes JUNO data and record the answer. JUNO's θ₁₂ is kept out of the χ² and tested separately.
- **χ².** The sum of NuFIT 6.1's one-dimensional Δχ² profiles for sin²θ₁₃, sin²θ₂₃, δ, Δm²₂₁ and Δm²₃ℓ, for
  the model's mass ordering, with NuFIT's offset between the orderings included. The best fit is our own
  re-minimisation over the model's parameters, started from the paper's best fit.
- **Absolute fit cut** (independent of degrees of freedom): at that best fit, each of the five observables
  lies within its NuFIT 6.1 3σ range. Failures are reported, not counted as survivors.
- **Fit region.** Points with Δχ² ≤ 9 from the model's own minimum, using the same χ². The quantities that
  decide pass or fail (the extremes of sin²θ₁₂ and δ) are found by constrained optimisation, not sampling.
  Not done for "paper-fit" models (Section 2).
- **JUNO cut (primary).** The published 59-day result, sin²θ₁₂ = 0.3092 ± 0.0087. A model passes if the
  minimum or maximum of its predicted sin²θ₁₂ over its fit region (found by optimisation) lies within 3σ.
  When JUNO publishes the 207-day result in a journal or on arXiv, a dated amendment makes it primary.
- **JUNO (secondary).** The 207-day preliminary result, 0.3036 ± 0.0064. Every model's pull against both
  values is reported. Models whose status differs between the two are flagged.

## 4. De-duplication

- **Same structure:** two cases share a structure if they have the same modular group, fixed points,
  representations and weights in the neutrino sector, and so the same Dirac and right-handed matrices up to
  basis choice and free parameters.
- **Same fit:** the light-neutrino fit fixes, for each heavy state, the combination Ŷ = Y·diag(M_i)^(−1/2),
  which does not depend on the scanned heavy masses. Two cases of one structure are merged only if their
  Ŷ matrices at the best fit agree to 1% up to rephasing of lepton fields and permutation of heavy states,
  compared through invariants: the column moduli |Ŷ_αi| (columns sorted), and every flavoured CP invariant
  Im[Ŷ*_αi Ŷ_αj (Ŷ†Ŷ)_ij] divided by the largest. Fixed heavy-mass ratios must also agree.
- **Counting unit:** one atlas row per distinct Ŷ class. Structures with several distinct fits give several
  rows, grouped together. Survivor counts are given by row, by structure and by paper.
- A planted duplicate (one case entered twice under different bases) must be merged by the procedure
  (Section 8).

## 5. Tree-level CP pre-screen (before any run)

For every admitted model, compute analytically and numerically the CP invariants:
- **unflavoured:** Im[(Y†Y)ᵢⱼ²] for i ≠ j (vanish, for example, when Y†Y is real);
- **flavoured:** Im[Y*_αi Y_αj (Y†Y)ᵢⱼ] and Im[Y*_αi Y_αj (Y†Y)ⱼᵢ] for every flavour α and i ≠ j.

Outcomes:
- **"zero at tree level"** if every flavoured invariant vanishes (for example Y†Y ∝ 1, a Dirac matrix
  proportional to a unitary or permutation matrix), or if the heavy states are exactly degenerate. Reported,
  not counted as survivors, and not run further. No radiative or resonant correction is computed in v1; the
  atlas states that such a model would need one.
- **"flavoured only"** if the unflavoured invariants vanish but some flavoured ones do not (for example
  Y†Y real with complex Y). These are run normally: the primary treatment is flavoured.

Groups G2, G4, G9 (Model B) and G10 are expected to contain zero-at-tree-level cases; 1812.05620 is expected
to be "flavoured only".

## 6. Leptogenesis

- **Code.** ULYSSES 3.0.2 with the validated 2BE2F fix, or the upstream fixed release (the version is
  recorded per run).
- **Primary treatment.** Three-flavour density-matrix equations with every heavy state included (2DME for
  2RHN models, 3DME for 3RHN models, with N₃ in), at every mass, with no switching between flavour regimes.
  Vanishing initial abundance.
- **Supersymmetric models with two heavy states:** the primary is the A5 project's own MSSM density-matrix
  solver (`susy_dme/mssm_dme.py`: decays and inverse decays, widths and flavour decoherence scaled by
  (1 + tan²β)), at the paper's tan β (10 if none is stated). It is not part of ULYSSES.
- **Supersymmetric models with three heavy states:** no MSSM solver exists. They are run with the SM
  equations and labelled **"SM proxy"**. They get no gravitino verdict. A three-state MSSM solver is deferred
  to v2.
- **Instant reheating** is assumed throughout.
- **Scan.** Named heavy states; the ordering is reported as a permutation of them.
  - M₁ from 10⁸ GeV, with every M_i ≤ 2×10¹⁶ GeV (and below the paper's own cut-off scale if it states
    one). Each independent mass ratio from 10⁻³ to 10³, excluding the near-degenerate window |x − 1| < 0.1
    between any two heavy states. Where the model fixes a ratio, only the other directions are scanned.
  - Coarse grid: 0.25 in log₁₀ for M₁ and for a single ratio; 0.5 for each of two ratios (3RHN with two free
    ratios). Then bisection in M₁ to 0.05 in log₁₀ to find the minimum M₁ for each ordering.
  - Perturbativity: every |Y_ij| ≤ 1 at every point, or the point is excluded.
  - A minimum at the edge of the scan is reported as "≤ 10⁸ GeV" (or "at upper edge"), not as a value.
- **Success.** η_B ≥ 6.1×10⁻¹⁰, with the sign fixed by the model's own predicted δ, at two neighbouring grid
  points with the same sign. Neighbouring means one step apart along any scanned direction (a ratio
  axis, or M₁ when no ratio is free). Two points on opposite sides of the excluded window are not
  neighbours.
- **Supersymmetric models (two heavy states).** The minimum reheating temperature T_RH,min is computed
  directly (as in the A5 note, Section 5.2), not set equal to M₁. Two gravitino categories, each with a
  pass rule:
  - **Mini-split** (m₃/₂ ≈ 0.1–1 PeV, higgsino LSP at or above LEP's 100 GeV floor): pass if
    T_RH,min ≤ 1.4×10¹⁰ GeV. This is the value at which gravitino decays give Ω_LSP h² = 0.12 for a 100 GeV
    LSP with production coefficient c = 3.2 (A5 note Section 5.2). The thresholds for c = 2.3 and c = 4.5
    are reported as labels.
  - **Split** (m₃/₂ ≳ 2 PeV for a higgsino LSP, ≳ 40 PeV for a wino LSP): no reheating bound; the verdict
    equals the leptogenesis verdict.
  No single category is the headline. Survivor counts are given per category.

## 7. Survivors and labels

A model is a **survivor**, in a given gravitino category, if it is admitted, passes the absolute fit cut and
the primary JUNO cut, is not zero at tree level, and succeeds in the primary treatment at its benchmark
(and, if supersymmetric, passes that category).

These **labels** are reported but do not change survivor status. A systematic "changes the verdict" only if,
under it, success disappears over the whole scanned range, or the working ordering changes, or the minimum
M₁ (or T_RH,min) moves by more than 0.3 in log₁₀. Being near threshold at the minimum point does not count.
- **fit-dependent:** the verdict changes at any of 20 fit-region points: the four extreme points of
  sin²θ₁₂ and δ, plus 16 Latin-hypercube points (seed fixed at freezing). At each point the M₁ direction is
  scanned at the benchmark's ordering and ratio. Not done for "paper-fit" models;
- **treatment-dependent:** the verdict changes with thermal initial abundance, the Boltzmann cross-check
  (only where valid; for MSSM models, the A5 patched 2BE2F/2BE3F, two heavy states only), or ΔL = 1
  scatterings (ULYSSES 3DMEsct, SM only; for MSSM models this check is "not available");
- **tan β-dependent:** the verdict differs at tan β = 5 or 30;
- **washout-dependent:** the verdict differs with the sneutrino washout factor at 4/3 or 4;
- **resonant only:** success only inside |x − 1| < 0.1 (from a separate resonant run, reported apart).

Systematics are run on the coarse grid along the M₁ direction at the benchmark's ordering and ratio.

## 8. Validation gates (each must pass before the next step)

1. **A5 regression,** with the A5 settings: cases I–IX reproduce the published orderings and minimum M₁
   (SM) to within 0.1 in log₁₀, and the A5 MSSM results (minimum M₁ and the T_RH,min table of note Section 5.2)
   to within 0.1 in log₁₀.
2. **External benchmarks:** King, Molina Sedgwick and Rowley (2018) as in the A5 note; one published
   three-heavy-neutrino benchmark (chosen and recorded in `pipeline/BENCHMARKS.md` before running); one
   published MSSM benchmark.
3. **Unit tests:** a Dirac matrix proportional to a unitary matrix gives zero for every flavoured
   asymmetry; Y†Y real with complex Y gives zero unflavoured but non-zero flavoured asymmetries; the
   Davidson–Ibarra bound holds in the hierarchical limit; the Takagi factorisation reproduces a known
   non-diagonal case; the planted duplicate is merged.
4. **Blind cross-check:** a separate agent, given only the paper and `CONVENTIONS.md`, rebuilds every
   survivor, every "not reproducible" case, and a 20% random sample of the rest (seed fixed in this file
   at freezing). Agreement means the same admission outcome, the same tree-level CP status, the same
   ordering verdict, and minimum M₁ within 0.1 in log₁₀. Disagreements go to a third agent; all three
   results are recorded and the case is labelled "disputed" until resolved.
5. **Red team** of the finished atlas before release.

## 9. The descriptive map

- All admitted models are plotted in the (δ, sin²θ₂₃) plane, failures and survivors in different symbols,
  with each model's fit-region extent, separately for each heavy ordering. The CP-conjugate image
  (δ → 360° − δ) of each model is shown too. Its required ordering is not assumed: it is the ordering
  found by running the conjugate model, which is cheap. All patterns are conditional on the primary
  treatment, and the map says so.
- **Candidate patterns, fixed now:** (P1) the sign of sin δ among survivors that need a given ordering,
  labelled as partly built in, since conjugation links the two; (P2) the octant of θ₂₃ among survivors;
  (P3) whether survivors avoid any δ quadrant.
- A candidate pattern is reported as holding only if it holds for survivors from at least three different
  groups and at least three different papers. All three outcomes are reported whatever they are, with
  counts by distinct model and by paper. Models are not random draws, so no probabilities are quoted.

## 10. Budget, order and stopping

- **Budget:** 300 core-hours in total, recorded per run. The real cost per model is measured during gate 1
  and recorded here, by amendment, before group G1 starts.
- **Phases, breadth before depth.** Every model finishes a phase before any model starts the next:
  (1) admission, CP pre-screen, fit and JUNO cuts, de-duplication (cheap, all models);
  (2) coarse grid at the benchmark;
  (3) bisection for the minimum M₁ and, for MSSM models, T_RH,min;
  (4) labels (fit region and systematics).
  Within a phase the order is gates 1–3, then G7 (X–XIV), G1, G2–G6, G9–G11, G8. If the budget runs out,
  later phases are cut, never earlier ones.
- **Lean mode:** models failing the fit or JUNO cut, and low-predictivity models, stop after phase 2.
- Models not reached within the budget are listed as "not run (budget)", never silently dropped.
- If gate 1 or 2 fails, nothing new is run until the cause is found and recorded.

## Amendments

(none yet)
