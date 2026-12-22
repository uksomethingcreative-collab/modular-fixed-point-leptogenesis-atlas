# Pre-registered plan (v1.0 for freezing, 22 December 2026)

v0.2 answered the first referee round (`referee/plan_v0.1_A.md`, physics; `referee/plan_v0.1_B.md`,
method). v0.3 answers the second (`referee/plan_v0.2_round2.md`, items N1–N10), with two decisions by Josh:
supersymmetric three-heavy-neutrino models use the SM solver as a labelled proxy in v1 (a three-state MSSM
solver is deferred to v2), and the radiative correction for zero-at-tree-level models is dropped. v0.4 added
the round-3 fixes (`referee/plan_v0.3_round3.md`). v1.0 adds the freeze-package fixes
(`referee/freeze_package_check.md`, F1–F4 and the pre-tag minor items). This file is authoritative: where `SCOPE.md`, `TEAM.md` or `GROUPS.md` differ, this file wins.

**Freezing.** After Josh's sign-off, the commit is tagged `prereg-v1`. The tag must contain
`pipeline/CONVENTIONS.md`, `pipeline/BENCHMARKS.md` (the chosen three-heavy-neutrino and MSSM benchmarks) and
the two random seeds (cross-check sample, Latin-hypercube points), all written before the tag. Nothing new
is computed before the tag exists. After that, changes go only through dated amendments at the end of this
file. Each amendment states which results had been seen when it was written and needs Josh's sign-off.
Any result it affects is reported under both the old and the new rule.

## 1. Question and outputs

**Question.** Among published modular-symmetry lepton models with every modulus exactly at a fixed point and
a type-I seesaw (`SCOPE.md`), which can produce the observed baryon asymmetry by thermal leptogenesis? Under
which heavy-neutrino orderings and mass scales? And which of those survive JUNO and, for supersymmetric
models, each gravitino category (two-heavy-neutrino models only in v1)?

**Outputs.**
1. The atlas table: one row per distinct model (Section 4), with its admission status, χ² and JUNO pulls,
   tree-level CP status, leptogenesis verdict, ordering and minimum M₁, minimum T_RH, a verdict per
   gravitino category, tier flags, all labels from Section 7, and its predictions (δ, sin²θ₂₃, m_ββ, Σm_ν,
   mass ordering). 2111.05674's row is labelled "indicative".
2. The validated pipeline: model files plus the leptogenesis runner.
3. The descriptive map of Section 9.
4. A list of every case with its status, including "not reproducible", "convention-ambiguous" and "not run
   (budget)".

**What v1 can and cannot claim (consequences of the two decisions).** The census has 11 supersymmetric
three-heavy-neutrino cases (G2: 3, G4: 4, G5: 2, G9 Model B: 1, G10: 1). About 9 are expected to be zero at
tree level and about 2 to be SM proxy; the counts are updated after the pre-screen.
- SM-proxy rows and zero-at-tree-level rows are **never survivors** in any category, including split
  supersymmetry. They are shown in the table with their own status: "SM proxy" or "not assessed beyond tree
  level".
- Zero-at-tree-level models are **not failures** and are excluded from every denominator. Exactly degenerate
  heavy states are the standard setting for resonant leptogenesis, which v1 does not compute.
- The supersymmetric survivor set in v1 contains two-heavy-neutrino models only, and the atlas says so.

## 2. Conventions and admission

- **Conventions** are fixed in `pipeline/CONVENTIONS.md` before any reproducer starts: Dirac Yukawa rows
  e, μ, τ and columns N_i in the charged-lepton mass basis with N_i the mass eigenstates (Takagi
  factorisation when M_R is not diagonal), PDG parametrisation, and the ULYSSES conjugation convention as in
  the A5 analysis. Conventions change only by editing that file, the change applies to every model, and
  every model is then re-admitted.
- **Benchmark (the point where survival is decided).** The paper's admitted best-fit point, unless it lies
  more than Δχ² = 9 from our own NuFIT 6.1 minimum (Section 3), in which case our minimum is used and the row
  is flagged "re-fitted". For "paper-fit" models, the paper's point. "The benchmark's ordering and ratio" means
  the ordering and ratio at which the benchmark's minimum M₁ is reached.
- **Pre-listed convention set.** Each case is rebuilt under a fixed, finite set of conventions tried
  automatically: overall complex conjugation; the six charged-lepton permutations; Y versus Yᵀ; the paper's
  stated rephasing. Nothing outside this set may be tried.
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
  paper's own best fit only (labelled "paper-fit"); their fit region is not explored. Their fit and JUNO cuts
  use the paper's quoted low-scale predictions (one point, no interval). No model's Yukawa matrix is run from
  its fit scale to M_i in v1.

## 3. Goodness of fit and JUNO

- **Data.** NuFIT 6.1 for sin²θ₁₃, sin²θ₂₃, δ and both Δm². Before any run, check whether NuFIT 6.1
  already includes JUNO data and record the answer. JUNO's θ₁₂ is kept out of the χ² and tested separately.
- **χ².** The sum of NuFIT 6.1's one-dimensional Δχ² profiles for sin²θ₁₃, sin²θ₂₃, δ, Δm²₂₁ and Δm²₃ℓ, for
  the model's mass ordering. For inverted ordering, the NuFIT offset between the orderings is removed from
  each profile and added once. The profiles used include Super-Kamiokande atmospheric data (NuFIT's default
  "with SK" tables). Summing 1D profiles is an approximation to the full fit, stated as such. The best fit is our own
  re-minimisation over the model's parameters, started from the paper's best fit.
- **Absolute fit cut** (independent of degrees of freedom): at that best fit, each of the five observables
  lies within its NuFIT 6.1 3σ range. Failures are reported, not counted as survivors. The cut is
  deliberately lenient, so the χ² value is reported beside it for every model.
- **Low predictivity** (tier flag): a model with five or more free real parameters in its light-neutrino fit.
- **Fit region.** Points with Δχ² ≤ 9 from the model's own minimum, using the same χ². The quantities that
  decide pass or fail (the extremes of sin²θ₁₂ and δ) are found by constrained optimisation, not sampling.
  The 16 Latin-hypercube points of Section 7 are drawn in the region's bounding box, keeping the first 16
  inside Δχ² ≤ 9 (seeded).
  Not done for "paper-fit" models (Section 2).
- **JUNO cut (primary).** The published 59-day result, sin²θ₁₂ = 0.3092 ± 0.0087. A model passes if the
  interval [minimum, maximum] of its predicted sin²θ₁₂ over its fit region (found by optimisation) overlaps
  the 3σ band.
  When JUNO publishes the 207-day result in a journal or on arXiv, a dated amendment makes it primary.
- **JUNO (secondary).** The 207-day preliminary result, 0.3036 ± 0.0064. Every model's pull against both
  values is reported. Models whose status differs between the two are flagged.

## 4. De-duplication

- **Same structure:** two cases share a structure if they have the same modular group, fixed points,
  representations and weights in the neutrino sector, and so the same Dirac and right-handed matrices up to
  basis choice and free parameters.
- **Free ratios and the rescaling rule.** Define Ŷ = v Y diag(M_i)^(−1/2) in the heavy-mass basis (v = v_u for
  supersymmetric models, so Ŷ does not depend on tan β). A heavy-mass ratio is **free** only if the model's
  own couplings can absorb it by a pure rescaling of the matching column in the mass basis. Then Ŷ is fixed by
  the light-neutrino fit, and the scan sets Y = Ŷ diag(M_i)^(1/2)/v. Otherwise the ratio is **fixed** (set by
  the model) or **natural-range** (a model parameter not fixed by oscillations, such as 1812.05620's
  right-handed parameters or 2103.16311's weighton). For natural-range ratios, the stated or natural range is
  scanned, Ŷ is recomputed at every point, and the row is labelled. Each reproducer records every ratio as
  fixed, natural-range or free.
- **Same fit:** for free ratios, Ŷ does not depend on the scanned heavy masses. Two cases of one structure are merged only if their
  Ŷ matrices at the best fit agree to 1% up to rephasing of lepton fields and permutation of heavy states,
  compared through invariants: the column moduli |Ŷ_αi| (columns sorted), |(Ŷ†Ŷ)ᵢⱼ|, and every flavoured CP
  invariant Im[Ŷ*_αi Ŷ_αj (Ŷ†Ŷ)ᵢⱼ] and Im[Ŷ*_αi Ŷ_αj (Ŷ†Ŷ)ⱼᵢ]. The tolerance is 1% relative or 10⁻³ of the
  largest, whichever is larger, so that texture zeros compare cleanly. Heavy states may be re-signed but not
  freely rephased. Fixed ratios must also agree. Cases are compared only after the ratio classification.
- **Counting unit:** one atlas row per distinct Ŷ class. Structures with several distinct fits give several
  rows, grouped together. Survivor counts are given by row, by structure and by paper.
- A planted duplicate (one case entered twice under different bases) must be merged by the procedure
  (Section 8).

## 5. Tree-level CP pre-screen (before any run)

First test for degeneracy: full degeneracy of all heavy states, or a degenerate pair among three. Within a
degenerate subspace the basis is arbitrary, so the pair's mutual terms are set to zero and only the
remaining terms are evaluated. Then compute, in the heavy-mass basis, the full flavoured asymmetry matrix
ε⁽ⁱ⁾_αβ (both loop terms, every α, β and i), and record these CP invariants:
- **unflavoured:** Im[(Y†Y)ᵢⱼ²] for i ≠ j (vanish, for example, when Y†Y is real);
- **flavoured:** Im[Y*_αi Y_αj (Y†Y)ᵢⱼ] and Im[Y*_αi Y_αj (Y†Y)ⱼᵢ] for every flavour α and i ≠ j.

Outcomes:
- **Zero threshold:** an element counts as zero if it is below 10⁻¹² of the Davidson–Ibarra value at the
  same M₁. The pre-screen is evaluated at the benchmark and at the fit-region extreme points; a structural
  zero must vanish at all of them.
- **"zero at tree level"** if every element of ε⁽ⁱ⁾_αβ vanishes (for example Y†Y ∝ 1, a Dirac matrix
  proportional to a unitary or permutation matrix), or if the heavy states are exactly degenerate. Reported,
  not counted as survivors, and not run further. No radiative or resonant correction is computed in v1; the
  atlas states that such a model would need one.
- **"flavoured only"** if the unflavoured invariants vanish but some flavoured ones do not (for example
  Y†Y real with complex Y). These are run normally: the primary treatment is flavoured.

Groups G2, G4, G9 (Model B) and G10 are expected to contain zero-at-tree-level cases; 1812.05620 is expected
to be "flavoured only". 2212.10666 is recorded as zero for two separate reasons (exact degeneracy and real
couplings).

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
- **Success.** η_B ≥ 6.1×10⁻¹⁰ with the sign fixed by the model's own predicted δ.
  - A **ratio point** (one value of each free ratio) succeeds if success occurs at some M₁ grid value up to the
    cap, with every |Y_ij| ≤ 1, and the M₁ bracket used for bisection contains no sign change.
  - A model succeeds for an ordering if two ratio points one step apart, on the same side of every excluded
    window, both succeed. With no free ratio, two consecutive M₁ grid values must both succeed. In that case
    the test is close to automatic (η_B grows with M₁ within a regime), which is acceptable because the ratio
    is then a prediction of the model.
  - Windows narrower than one grid step fail by design.
  - The bisection bracket is the last failing and first succeeding coarse M₁ value. Near any sign change in a
    ratio, the ratio grid is refined once by a factor of 2.
- **Supersymmetric models (two heavy states).** The minimum reheating temperature T_RH,min is computed
  directly (as in the A5 note, Section 5.2), not set equal to M₁. Two gravitino categories, each with a
  pass rule:
  - **Mini-split:** the gravitino decays before nucleosynthesis, but too late for LSP annihilation to erase
    the LSPs it produces (m₃/₂ ≈ 0.1–1 PeV), with a higgsino LSP at or above LEP's 100 GeV floor. Pass if
    T_RH,min ≤ 1.37×10¹⁰ GeV. This is the value at which gravitino decays give Ω_LSP h² = 0.12 for a 100 GeV
    LSP with production coefficient c = 3.2 (A5 note Section 5.2). The thresholds for c = 2.3
    (≈ 1.9×10¹⁰ GeV) and c = 4.5 (≈ 1.0×10¹⁰ GeV) are reported as labels, and T_RH,min is also computed at
    tan β = 2 as a label, since A5 found shifts of about 30%.
  - **Split** (m₃/₂ ≳ 2 PeV for a higgsino LSP, ≳ 40 PeV for a wino LSP): no reheating bound; the verdict
    equals the leptogenesis verdict.
  - The 1–2 PeV range between the two categories depends on factor-2 estimates (A5's edges) and is reported
    as ambiguous. A light-gravitino category (T_RH ≲ 10⁶ GeV) is not included: it fails by construction,
    because the scan starts at 10⁸ GeV.
  - Instant reheating makes T_RH,min an upper estimate; this is stated. T_RH,min is minimised over M₁,
    ratio and ordering.
  No single category is the headline. Survivor counts are given per category.

## 7. Survivors and labels

A model is a **survivor**, in a given gravitino category, if it is admitted, passes the absolute fit cut and
the primary JUNO cut, is not zero at tree level, and succeeds in the primary treatment at its benchmark
(and, if supersymmetric, passes that category). Low-predictivity models stop after phase 2 (lean mode), so
supersymmetric ones never get T_RH,min and cannot be mini-split survivors; they are reported but not counted as
a test of the framework.

These **labels** are reported but do not change survivor status. A systematic "changes the verdict" only if,
under it, success disappears over the whole scanned range, or the working ordering changes, or the minimum
M₁ (or T_RH,min) moves by more than 0.3 in log₁₀. Being near threshold at the minimum point does not count.
- **fit-dependent:** the verdict changes at any of 20 fit-region points: the four extreme points of
  sin²θ₁₂ and δ, plus 16 Latin-hypercube points (seed fixed at freezing). At each point the M₁ direction is
  scanned at the benchmark's ordering and ratio. Not done for "paper-fit" models;
- **treatment-dependent:** the verdict changes with thermal initial abundance, the Boltzmann cross-check
  (only where valid; for MSSM models, the A5 patched 2BE2F/2BE3F, two heavy states only), or ΔL = 1
  scatterings (ULYSSES 3DMEsct, SM only; for MSSM models this check is "not available");
- **tan β-dependent:** the verdict differs at tan β = 2 or 30;
- **decoherence-dependent:** the verdict differs with the flavour decoherence rates scaled by 0.3 or 3;
- **washout-dependent:** the verdict differs with the sneutrino washout factor at 4/3 or 4;
- (No "resonant only" label in v1: no resonant solver is used, in line with the decision to drop resonant and
  radiative corrections.)

**How systematics are run.** For each systematic, the minimum M₁ (or T_RH,min) is re-bisected to 0.05 in log₁₀ at
the benchmark's ordering and ratio, starting from the primary bracket. "Changes the verdict" then means: the
sign flips, there is no success up to the cap, or the minimum moves by more than 0.3 in log₁₀ (this replaces
the general rule above for systematics). Many supersymmetric rows are expected to be washout-dependent: A5's
washout systematic alone moved M₁ by up to 0.43 in log₁₀.

## 8. Validation gates (each must pass before the next step)

1. **A5 regression,** with the A5 settings, against the A5 repository at commit 1221b18 (a5-modular-leptogenesis).
   The references are A5's stored outputs, not the rounded values in its note: `data/a5_scan_2DME.json`,
   `data/a5_extra_scan_dme0.json` (SM 2DME scans), `susy_dme/scan_I.json`, `susy_dme/scan_V.json` (MSSM scans)
   and `susy_dme/trh_0.json`, `susy_dme/trh_1.json` (T_RH,min). Pass: at every grid point stored in those files,
   the sign of η_B agrees, and |log₁₀ η_B| agrees to 0.1; and the minimum M₁ and T_RH,min derived from them
   agree to 0.1 in log₁₀.
2. **External benchmarks:** King, Molina Sedgwick and Rowley (2018) as in the A5 note; one published
   three-heavy-neutrino benchmark (chosen and recorded in `pipeline/BENCHMARKS.md` before running); one
   published MSSM benchmark.
3. **Unit tests:** a Dirac matrix proportional to a unitary matrix gives zero for every flavoured
   asymmetry; Y†Y real with complex Y gives zero unflavoured but non-zero flavoured asymmetries; the
   Davidson–Ibarra bound holds in the hierarchical limit; the Takagi factorisation reproduces a known
   non-diagonal case; the planted duplicate is merged.
4. **Blind cross-check:** a separate agent, given only the paper, `CONVENTIONS.md` and this file's Sections
   2, 5 and 6 (rules, no results), rebuilds every survivor, every "not reproducible" case, and a 20% random
   sample of the rest. Sample: population = all other admitted cases, in `models/CENSUS.md` order; N their
   number; n = ⌈0.2N⌉; drawn with `numpy.random.default_rng(20261222).choice(N, n, replace=False)`. It runs
   after phase 3 and before phase 4. Agreement means the same admission outcome, the same tree-level CP status, the same
   ordering verdict, and minimum M₁ within 0.1 in log₁₀. Disagreements go to a third agent; all three
   results are recorded and the case is labelled "disputed" until resolved.
5. **Red team** of the finished atlas before release.

## 9. The descriptive map

- All admitted models are plotted in the (δ, sin²θ₂₃) plane, failures and survivors in different symbols,
  with each model's fit-region extent, separately for each heavy ordering. The CP-conjugate image
  (δ → 360° − δ) of each model is shown too. Its required ordering is read from the existing runs, since the
  conjugate model's η_B is −η_B of the original at every point, with one rerun per group as a check. All patterns are conditional on the primary
  treatment, and the map says so.
- **Candidate patterns, fixed now:** (P1) the sign of sin δ among survivors that need a given ordering,
  labelled as partly built in, since conjugation links the two, and compared only between structures with
  the same named heavy states; (P2) the octant of θ₂₃ among survivors;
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
- **Phase 2 has its own share:** 200 of the 300 core-hours. If, after G7–G11, phase 2 is projected to overrun,
  G8 is run on a 0.5-in-log₁₀ grid. If that still overruns, a seeded random subset of G8 is run. The rest are
  listed as "not run (budget)".
- **Lean mode:** models failing the fit or JUNO cut, and low-predictivity models, stop after phase 2.
- Models not reached within the budget are listed as "not run (budget)", never silently dropped.
- If gate 1 or 2 fails, nothing new is run until the cause is found and recorded.

## Seeds (fixed at freezing)

- Blind cross-check sample (gate 4): seed 20261222, numpy default_rng.
- Latin-hypercube fit-region points (Section 7): numpy default_rng with seed 20261223 plus the case's index
  in `models/CENSUS.md` order (not its atlas row number, which is set only after de-duplication).

## Amendments

**A1 (22 December 2026, approved by Josh). Measured cost per point (Section 10).** Recorded as Section 10
requires, before group G1 starts. From gate 1 (`gate1/REPORT.md`), on the project's cloud machine: SM 2DME
0.15 s per point; MSSM density-matrix 1.15 s per point; T_RH solve 0.9 s per point. Gate 1 used 0.23
core-hours, recorded as validation. *Results seen when written:* gate 1 only (A5 regression); no atlas model had
been run.

**A2 (22 December 2026, approved by Josh). No overall core-hour cap (Section 10).** The 300 core-hour total, and
the 200 core-hour share for phase 2, are removed at Josh's request, given A1's costs. Everything else in Section
10 stands: the breadth-first phase order, the group order, lean mode, and listing any model not run, with the
reason. The G8 fallbacks (0.5-in-log₁₀ grid, then a seeded subset) are no longer triggered by a budget.
Their trigger is now a run that is impractical on the available machines, recorded with its reason if it is
used. Core-hours are still recorded per run. *Results seen when written:* gate 1 only; no atlas model had been
run. This amendment removes a limit; it changes no survivor rule and no criterion.

**A3 (22 December 2026, approved by Josh). Reading of B3 criterion 2.** "Equal to their Eqs. 24–25" is read up
to the overall sign convention of ε: the paper defines ε with the opposite sign and its Y_B formula carries the
compensating sign, so both conventions give a positive baryon asymmetry. Magnitudes must still agree to 1% (they
agree to better than 0.1%). *Results seen when written:* gate 1, gate 3, and the gate 2 runs recorded in
`gate2/REPORT.md` (interim). No atlas model had been run.

**A4 (22 December 2026, approved by Josh). Replace benchmark B1.** B1 (Mummidi and Patel, arXiv:2109.04050) failed
its criterion (η_B / 4.2e-10 = 0.01). An independent investigation (`referee/gate2_B1_investigation.md`) found the
cause in the benchmark: the paper's Table I is not self-consistent, and its numerical η_B cannot be reproduced from
its own printed equations, while our Yukawa matrix is confirmed by the paper's own analytic Eq. 45 (+6.10e-10). The
failed result stays on record in `gate2/REPORT.md`. B1 is replaced by a new three-heavy-neutrino benchmark, chosen
and transcribed by a scout **before it is run**, under the same rules as the original BENCHMARKS.md (independent
code preferred, complete printed inputs, numerical output, a fixed agreement criterion). The investigator's
independent solve of B1's printed equations (+5.3e-12 against ULYSSES's +4.4e-12) is kept as supporting, ungated
evidence for the three-state solver. *Results seen when written:* as for A3.


**A5 (22 December 2026, approved by Josh). Charged-lepton conjugation (Section 2; CONVENTIONS).** Whenever U_ℓ is
complex, U_ℓ and U_ℓ* are both in the pre-listed convention set: overall conjugation may be applied before or after
the charged-lepton rotation B. The reference order stays that of `a5_lepto.basis()`, m → (B m Bᵀ)^(*). Uniqueness
is still required, and every model is re-admitted. Check: every new element fails A5 I–IX by at least 34× the
tolerance, so gate 1 is unaffected. Source: `referee/reproducer_rulings.md` (A-conj).

**A6 (22 December 2026, approved by Josh). Output rounding in the admission tolerance (Section 2).** Add (c): half
a unit of the quoted observable's last printed digit. Tolerance = max((a) + (c), (b)). Source:
`referee/reproducer_rulings.md` (A-tol).

**A7 (22 December 2026, approved by Josh). Self-inconsistent quoted observables (Section 2).** A quoted observable
is dropped from the admission test only if the paper's own other printed numbers contradict it, by more than the
tolerance, through a model-independent relation (for example m_ββ = |Σ U_ei² m_i| from the paper's own angles,
phases and masses). Inputs are never changed. The case is labelled "paper inconsistency", and each dropped
observable is listed in the atlas. Source: `referee/reproducer_rulings.md` (A-incons).

*Results seen when A5–A7 were written:* gates 1–3, and the reproducers' admission results (rebuilt mixing
observables only). No atlas model had been run through leptogenesis, so no η_B, survivor or label of any
atlas model was known.

**A8 (22 December 2026, approved by Josh). Oscillation data: NuFIT 7.0 replaces NuFIT 6.1 (Section 3).** NuFIT 7.0
(Esteban et al., arXiv:2612.27390, released 16 December 2026, before this plan was frozen) is the current release,
and 6.1 was named by oversight. Every use of "NuFIT 6.1" in Sections 2–3 is replaced by NuFIT 7.0, with its default
tables including tabulated SK atmospheric data, and its own NO–IO offset. Everything else in Section 3 is unchanged:
JUNO's θ₁₂ stays out of the χ²; the JUNO primary (59-day) and secondary (207-day) cuts stay as written; and the fitter
records which JUNO data NuFIT 7.0 includes. *Results seen when written:* no fit, χ² or JUNO result of any atlas model
had been computed, and no leptogenesis had been run.

**A9 (22 December 2026, approved by Josh). θ₁₂ in the χ² from pre-JUNO data (Section 3).** Excluding θ₁₂ from the χ²
altogether left it unconstrained, and re-fits drifted to excluded values (sin²θ₁₂ from 0.03 to 0.93 in 13 IO rows).
That made the JUNO cut vacuous for those rows. The χ² therefore adds the NuFIT 6.0 one-dimensional Δχ² profile for
sin²θ₁₂ (with SK atmospheric data, for the row's ordering): solar plus KamLAND data, before JUNO. The other five
profiles stay NuFIT 7.0 (A8). JUNO's θ₁₂ is still kept out of the χ², and the JUNO primary and secondary cuts are
unchanged. The absolute fit cut gains a sixth observable, sin²θ₁₂ within its NuFIT 6.0 3σ range. The whole fit stage
is re-run. *Results seen when written:* the provisional NuFIT 7.0 fit stage (`models/FIT.md`, the commit before this
amendment), including its fit and JUNO pass counts. No leptogenesis had been run. This amendment removes a defect
that made the JUNO test vacuous; it was not chosen to favour any row.
