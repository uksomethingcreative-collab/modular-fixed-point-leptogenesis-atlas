# Referee B: pre-registered plan, draft v0.1

Referee stance: a sceptical JHEP referee and research-methods reviewer who will later have to judge
whether the atlas's conclusions were fairly reached. I read `docs/PLAN.md`, `docs/SCOPE.md`,
`docs/TEAM.md`, `models/GROUPS.md`, `models/CENSUS.md`, `README.md` and `papers/MANIFEST.md`, and
spot-checked 2601.09598 (Table 5) with `pdftotext`. No physics was run. `pipeline/` is empty, so
`pipeline/CONVENTIONS.md` and the scan grid, both of which the plan relies on, do not exist yet.

Classification: **FATAL** = the plan cannot deliver a defensible result as written; **SERIOUS** =
must be fixed before any computing; **MINOR** = fix when convenient.

## Summary

| # | Issue | Class |
|---|---|---|
| F1 | Survivor / success definition has unresolved freedom (treatment, gravitino category, benchmark vs fit region, near-degenerate grid points) | FATAL |
| F2 | Compute cost as written is far beyond two cores, and there is no budget or what-if-we-run-out rule | FATAL |
| S1 | Admission tolerance and the "one documented attempt" rule are not reproducible between people and can be gamed | SERIOUS |
| S2 | Group pause-and-review (Sec. 9) reopens convention fitting through the back door | SERIOUS |
| S3 | Oscillation-blind high-energy parameters: the scan grid, Yukawa rescaling and perturbativity limits are not fixed | SERIOUS |
| S4 | Flavour-regime switching at "about" 10⁹ and 10¹² GeV is a free choice and creates edges | SERIOUS |
| S5 | Fit-region definition (χ², sampler, which data, running) is underspecified and conflicts with the scope | SERIOUS |
| S6 | Blind cross-check: 20% is ill-defined, smaller than "one per group", never checks failures, and has no disagreement rule | SERIOUS |
| S7 | Validation gates partly circular and do not cover 3RHN, MSSM, zero-by-construction or de-duplication | SERIOUS |
| S8 | Section 8 "pattern" rule is undefined and easy to satisfy after the fact | SERIOUS |
| S9 | Zero-by-construction "most natural correction" is a free choice, contradicting SCOPE | SERIOUS |
| S10 | De-duplication criterion breaks on scale freedom, zero entries and RH-basis choice | SERIOUS |
| S11 | Pre-registration is not frozen; amendment rule has no approval or "what had been seen" record | SERIOUS |
| S12 | Scope / team / plan contradictions | SERIOUS |
| M1–M9 | See Section 3 | MINOR |

## 1. FATAL

### F1. The headline outcome ("survivor") depends on choices that are not made
A survivor "passes ... leptogenesis (and the gravitino bound, if supersymmetric)". Four free choices
sit inside that sentence:

1. **Which treatment counts.** Section 6 defines a primary (DME, zero initial abundance), a secondary
   (thermal initial abundance), a Boltzmann cross-check and, for SUSY, three tan β values. It says
   what "treatment-dependent" means but never says whether a treatment-dependent result is a
   survivor. Nor does it say what happens if thermal-initial and zero-initial disagree, or if tan β = 2
   and 30 disagree with 10.
2. **Benchmark vs fit region.** Success is "somewhere on the scan", reported "at the benchmark and
   checked at every sampled point". If the benchmark fails but 3 of 20 fit points pass, is the model
   a success? Unstated.
3. **Gravitino category.** 16 of the 17 in-scope papers are supersymmetric, so in practice this cut
   decides the survivor list. The categories are given as "0.1–1 PeV and above about 1–40 PeV", with
   no numerical T_RH bound per category, and the plan does not say which category the survivor count
   uses. Setting T_RH = M₁ is also a choice (thermal N₁ production needs T_RH of order M₁, but
   T_RH ≈ M₁/few is common in the literature) and must be justified or bracketed.
4. **Near-degenerate grid points.** The ratio scan over 10⁻³–10³ passes through M₂/M₁ ≈ 1, where the
   CP asymmetry grows resonantly and the hierarchical density-matrix equations are not valid. "Success
   somewhere on the scan" could then come entirely from one near-degenerate grid cell. This is the
   "tuning in a resonance" that Section 6 forbids for zero cases, admitted silently for all others.

**Fix.** Write a single decision table before computing:
- Survivor status = primary treatment at tan β = 10 (SUSY) at the **benchmark**, with ratio restricted
  to the hierarchical window (for example |log₁₀(M₂/M₁)| ≥ 0.5; points inside it reported separately
  as "quasi-degenerate, not counted").
- Labels, all reported, none changing the survivor count: "fit-dependent" (fraction of fit-region points
  passing < 1, with the fraction quoted), "treatment-dependent" (Boltzmann or thermal-initial flips
  success, or moves minimum M₁ by more than a factor 3), "tan β-dependent".
- Gravitino: give numerical T_RH upper bounds per gravitino-mass category with their source, set
  T_RH = M₁ as primary and M₁/5 as a systematic, and report survivors **per category** (a table with
  one column per category) instead of one survivor list.

### F2. Feasibility on two cores, and no budget rule
Rough cost (to be replaced by a timing measured during gate 1): a two-RHN DME solve in ULYSSES takes
of order 1–10 s per point. A log grid fine enough to quote minimum M₁ to 10% needs ~20 points per decade:
M₁ over 5 decades × one ratio over 6 decades ≈ 100 × 120 = 12 000 points, i.e. 3–30 core-hours per
grid. Multiply by benchmark + 20 fit points (21), and for SUSY models by about 5 treatment variants
(primary, thermal initial, tan β = 2, 30, Boltzmann). That gives roughly 300–3000 core-hours per model.
For about 40–60 distinct models that is 10⁴–10⁵ core-hours, which is 6 months to 6 years on two cores.
JUNO-failing models are said to be "cheap" but would cost the same. As written, the plan will be cut
part-way through, and those cuts will be made after results are seen.

**Fix (cuts to pre-register):**
- Benchmark only: coarse grid (5 points/decade in M₁, 13 ratio values on half-decades, ≈ 350 points)
  with the primary treatment. Then a 1D bracket-and-bisect in M₁ along each ratio that succeeds, to
  10% (about 8 solves per ratio). Total ≈ 400–500 solves per model.
- Fit-region points: only the 1D minimum-M₁ search at the benchmark's best ratio for each heavy ordering.
- Secondary treatments and tan β systematics: only at the minimum-M₁ point(s).
- JUNO-failing models and low-predictivity models: benchmark only.
- Record the measured time per solve after gate 1 and a total budget in core-hours, with a stated rule
  for running out. The rule should be to finish groups in the pre-registered order and report unrun
  models as "not run (budget)" in the atlas table, never omit them.
- Δ(96) (G8, 35 cases) is the bulk of the cost. Consider pre-registering a random, seeded subset if
  the budget requires it, rather than an ad hoc cut later.

## 2. SERIOUS

### S1. Admission tolerance and the "one attempt" rule
"To the precision the paper quotes, and in any case within 0.5° and 1%" can be read either as the
tighter or the looser of the two. Papers quote best-fit inputs (for example m_a, m_s, η in 2601.09598
Table 5) to 3–4 figures, and that rounding alone can move outputs by more than the last quoted digit.
An honest rebuild could then "fail", and the lead would be tempted to loosen the test case by case. Separately,
"one documented attempt to resolve conventions" does not limit how many convention combinations are
tried within that attempt. In addition, the ULYSSES conjugation sign is "fixed by reproducing the paper's δ", a
parameter fitted to the target.
**Fix.** (a) Tolerance = the larger of (i) the effect of input rounding, computed by varying each quoted
input by ± half its last digit, and (ii) half a unit in the paper's last quoted digit, but never
looser than 0.5° and 1%. (b) Pre-list a finite convention set in `CONVENTIONS.md` (Y vs Y*, Y vs Yᵀ,
L/R ordering of the mass term, N label order, conjugation sign: at most ~16 combinations) and try
**all** of them automatically. Record how many pass. If two passing combinations give different
leptogenesis results, flag the model as "convention-ambiguous" and do not count it as a survivor. Nothing outside the list
may be tried. (c) Minimum observable set: if a paper quotes fewer than the three angles and one mass
ratio (e.g. 1812.05620, 2309.15901, 1908.02770 per the census), compare against the paper's quoted χ²
or figure, and give it the region-validated flag.

### S2. Section 9 pause-and-review re-opens convention fitting
"Pause the group and review conventions" after more than a third of a group fails admission is
exactly where conventions get adjusted until the cases fit, and it conflicts with the one-attempt rule.
**Fix.** A review may change only the shared `CONVENTIONS.md`, as a dated amendment, and the change
applies to every model. All previously admitted models are re-admitted under the new file, and
cases admitted only after the change are flagged "admitted after convention amendment".

### S3. Oscillation-blind parameters are not pinned down
The grid is "recorded in the run files", which means it is chosen later. The plan does not say that
Dirac Yukawas are rescaled with M_i to keep the light-neutrino fit fixed. It sets no perturbativity
limit (at M₁ = 10¹⁴ GeV, Yukawas approach 1, and above that with tan β effects). It also ignores
models (e.g. 1812.05620 per referee B's scope note) whose RH-sector couplings are not fixed by
the oscillation fit at all.
**Fix.** Put the grid (range, points per decade, ratio values) in PLAN.md. State the rescaling rule
and a perturbativity cut (for example |Y_ij| ≤ 1, using y/sin β for SUSY), and report points beyond it as
excluded. Give a single protocol for every parameter not fixed by oscillations: scanned on a stated
range, or fixed to the paper's illustrative value and labelled. Report minimum M₁ at the 10⁹ GeV
edge as "≤ 10⁹ GeV" (censored), not as a value.

### S4. Flavour-regime switching
Switching between 1-, 2- and 3-flavour equations at "about" 10⁹ and 10¹² GeV gives the lead a free
threshold, introduces jumps in η_B(M₁) just where minimum M₁ is read off, and for the MSSM the thresholds
move by (1 + tan²β).
**Fix.** Use the full three-flavour DME (ULYSSES model name stated, e.g. `3DME`) everywhere as primary,
or fix the switching scales numerically, including the tan β scaling, and name the ULYSSES model at
each. Report any minimum M₁ within a factor 3 of a switching scale with a flag.

### S5. Fit region underspecified
"Δχ² ≤ 9 against current oscillation data" does not say which χ² (NuFIT 6.1 tables, with or without
SK atmospheric data, or Gaussian 1D projections) or whether Δχ² is relative to the model's own minimum.
It does not give the sampler, or whether JUNO is in the χ² (NuFIT 6.1 may already include JUNO's 59-day data; if
so, the "robustness check" double-counts it). It also does not say how resampled points of GUT-scale-fit
models (2103.16311, 2309.15901, 2312.09010) are run down, since Section 2 says low-energy predictions
"come from the paper's own fit". Twenty points also undersample any model with more than two
parameters. This makes "passes JUNO anywhere in its fit region" depend on luck.
**Fix.** Specify the χ² source and version, whether it includes JUNO, the Δχ² reference, and a seeded
sampler (e.g. MCMC or Latin hypercube) with a convergence target. For JUNO, use the extremes of
sin²θ₁₂ found by direct minimisation/maximisation under the Δχ² ≤ 9 constraint, not the 20 samples.
For GUT-scale fits, either run the paper's own RG procedure or restrict them to the benchmark only,
and say which.

### S6. Blind cross-check
"A random 20% (at least one per group)" is not consistent: 11 groups need at least 11 cases, which is
more than 20% of a de-duplicated atlas of ~40. The plan does not say who draws the sample, with what seed, or when.
It never checks cases recorded as "not reproducible", so a lazy failure silently removes a model.
"Same leptogenesis conclusion" has no criterion, and there is no rule for a disagreement. TEAM says
the cross-checker sees "the paper only", yet it must use `CONVENTIONS.md`, or it will disagree trivially.
If it uses the lead's leptogenesis runner, it checks only the rebuild, not the runner.
**Fix.** The cross-check covers (a) every survivor, (b) every "not reproducible" case, and (c) a
seeded random 20% of the rest, with at least one per group. The seed is committed before admission
results exist. The cross-checker gets the paper and `CONVENTIONS.md` and writes its own Yukawa and
M matrices, which are then run through the runner. Agreement means the same admission result, the same
success or failure, and minimum M₁ within a factor 1.5. Any disagreement triggers a full re-check of
that group, and the outcome is reported.

### S7. Validation gates
Gate 1 reproduces results that came from the same lead and the same code. It is a regression test,
not an independent validation, and it only means something if it runs with exactly the plan's
settings (grid, treatment, thresholds). "Within 10%" is impossible to resolve on a grid coarser than
10%. No gate exercises a 3RHN model, the MSSM DME at tan β ≠ 10, the zero-by-construction path, or the
de-duplication code.
**Fix.** State that gate 1 uses the atlas settings, and read minimum M₁ by interpolation of the
η_B = η_obs crossing. Add: (i) one published 3RHN thermal-leptogenesis benchmark reproduced from its
paper; (ii) a unit test that a Dirac matrix ∝ unitary with non-degenerate M gives ε = 0 to machine
precision; (iii) a check that the Davidson–Ibarra bound is respected at every point; (iv) a planted
duplicate (a rephased and relabelled copy of one model) that de-dup must catch. Also say when gate 3
runs: before the group's leptogenesis for the admission half, and after it for the result half.

### S8. The "pattern" rule
"A pattern is reported only if survivors from at least three different groups share it" does not
define what a pattern is, so anything found after looking qualifies (a quadrant, a band, a line).
The groups are a working allocation for reproducers, not physical classes, and they change with
de-duplication. G8 holds 35 cases, so most points may come from one paper. The sin δ–ordering
correlation is built in and would "pass" trivially. Plotting only survivors without the non-survivors
invites survivorship bias.
**Fix.** Either drop pattern claims, or pre-list a finite set of candidate statements (e.g. "all
survivors in ordering X have sin δ < 0", "all survivors have θ₂₃ in the upper octant", "survivors'
δ lies within ±30° of a stated value"). Evaluate each one, count distinct de-duplicated models and
distinct modular groups or papers (≥ 3 of each), and report all outcomes, including those that fail.
Always plot non-survivors in grey on the same axes. Exclude statements that follow from the model
construction (the sin δ–ordering link) or label them as such.

### S9. Zero by construction
"The single most natural correction the source paper itself names" leaves the choice of correction
and, more importantly, its size to the lead. SCOPE says any splitting must be "fixed in advance, not
tuned". Also note that "zero at tree level" is a misnomer, since the CP asymmetry is a one-loop
quantity.
**Fix.** Report "zero at leading order" as the atlas result. Run a correction only if the paper
gives both its mechanism and its size (or a formula with all inputs fixed by the paper's fit), and
list it in a separate, uncounted row. Otherwise, run none.

### S10. De-duplication
"Agree to 1% in every entry at their admitted points" fails in three ways. (i) The overall RH scale and
the matching Yukawa scale are free (and scanned), so two copies of the same model fitted at different
points or scales will not match. (ii) A 1% relative tolerance is undefined on zero or tiny entries. (iii)
It does not fix the RH basis (mass-diagonal, real positive) before comparing. G1 alone has about 10 cases, so
this choice changes the atlas row count and the pattern counts.
**Fix.** Compare in the RH mass-diagonal basis with real positive masses, after normalising out the
overall Yukawa and M scales. Compare invariants (e.g. the eigenvalues of Y†Y, M ratios, and the Jarlskog-like
invariants Im Tr[...] used in leptogenesis), with an absolute tolerance of 1% of the largest entry.
Same-texture cases that differ only in fit point are one model with several reported fits.

### S11. Freezing and amendments
The plan is in git and pushed, which is good, but nothing defines which commit is the frozen
pre-registration. `CONVENTIONS.md` and the grid, both part of the protocol, are not written or
refereed. The amendment rule allows changes at any time with no approval and no record of what
results had been seen.
**Fix.** After this review, tag the refereed commit (e.g. `prereg-v1`), together with `CONVENTIONS.md`
and the grid file, before any leptogenesis or fit-region run, and optionally archive it on Zenodo.
Each amendment must state which results the lead had seen, be approved by Josh after a referee
reads it, and apply to all models. Both pre- and post-amendment results stay in the atlas table.

### S12. Contradictions between documents
- SCOPE: low-predictivity models are "benchmark only". PLAN §5 samples the fit region for "models
  with a best fit".
- SCOPE: zero-by-construction splitting "fixed in advance". PLAN §6: "most natural correction"
  (S9).
- TEAM: "Reproducer (one per paper)", seeing "its one paper". GROUPS: one reproducer per group (G1 spans 7
  papers, G8 one paper with 35 cases). Seeing many papers lets conventions carry over between them.
- TEAM rule 2 sets tolerance at "the paper's quoted precision" only. PLAN adds 0.5° and 1% (S1).
- TEAM: the cross-checker sees "the paper only", yet it needs `CONVENTIONS.md` (S6).
- TEAM: the plan referee sees the conventions file, which does not exist yet.
- PLAN §2 lets region-validated models use ranges, but says nothing on what benchmark leptogenesis uses
  for them (2212.10666 is degenerate, so it is zero anyway; say so).
- README says PLAN.md is "not written yet".
**Fix.** Make PLAN.md authoritative and list these resolutions in it. Change TEAM to "one reproducer
per group, sees only that group's papers plus `CONVENTIONS.md`". Update the README.

## 3. MINOR

- **M1.** The η_B threshold of 6.1×10⁻¹⁰ needs a cited source (Planck 2018 + BBN, (6.12 ± 0.04)×10⁻¹⁰).
  Because DME theory uncertainty is tens of percent, add a pre-defined "marginal" band
  (η_max between η_obs/2 and η_obs), reported but not counted.
- **M2.** The JUNO 207-day value is described as "preliminary". Cite the exact source (talk or slide
  and date) in the plan and freeze the number. If a published value appears mid-project, handle it
  only by amendment.
- **M3.** JUNO comparison scale: for SUSY GUT-scale fits, state that sin²θ₁₂ is compared at low
  energy after the paper's running.
- **M4.** "No CP-conjugate flipping": state that the CP-conjugate fit counts only if the paper lists
  it as a separate case (a fixed point τ and its conjugate −τ* are different models).
- **M5.** Gate 2 says "as in the A5 note". Write the target numbers into the plan.
- **M6.** Group order: G8 last means it is the first to be cut if the budget runs out (see F2). Say
  so explicitly, or interleave a seeded G8 subset early.
- **M7.** "Leptogenesis uses the high-scale Yukawa matrices the paper provides": GUT-scale Yukawas
  used at M₁ ≈ 10¹⁰–10¹² GeV miss RG running. Record this as a known systematic.
- **M8.** Section 8's "required ordering is tied to the sign of sin δ" holds for LMS-type 2RHN
  models. It is not general for 3RHN models; reword.
- **M9.** TEAM rule 5 (same underlying model) is honest. Add that at least the survivor list and
  the decision table go to a human expert before release, and that the red team gets the frozen plan
  so it can check adherence.
