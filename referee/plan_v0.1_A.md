# Referee report A on docs/PLAN.md (draft v0.1)

Referee: independent plan referee (AI agent), 22 December 2026. Read: docs/PLAN.md, docs/SCOPE.md,
docs/TEAM.md, models/GROUPS.md, models/CENSUS.md, the A5 note (/home/claude/a5new/docs/note.md, Sections
1–5, 9, 10), and targeted passages of the source PDFs (cited below). Nothing was computed.

Severity: **FATAL** = would invalidate results; **SERIOUS** = must fix before computing; **MINOR** = fix
or clarify, but not blocking.

---

## FATAL

### F1. "Flavour regime matched" switching is wrong for this tool and for these models (PLAN §6)

The plan says the primary treatment is density-matrix equations "matched to the flavour regime
(three-flavour below about 10⁹ GeV, two-flavour from 10⁹ to 10¹² GeV, unflavoured above)". This is a
Boltzmann-era recipe and it breaks the atlas in three ways:

1. ULYSSES 2DME/3DME are already the full three-flavour density-matrix equations with τ and μ
   decoherence switched on by their thermal widths (A5 note §9.9). There is no regime to "match"; a
   switch can only throw information away.
2. Running unflavoured above 10¹² GeV is qualitatively wrong for 2RHN models in which N₂ makes the
   asymmetry in a lepton direction that N₁ does not fully wash out. The A5 note (§9.9) found exactly
   this for cases I, III, IV: "2BE1F cannot see this". Those are the cases whose ordering verdict
   depends on the M₁ ≳ 10¹¹–10¹² GeV region.
3. For 1812.05620 the SCOPE ruling is that the unflavoured asymmetry vanishes by symmetry (μ–τ reflection,
   paper §F) and the model must be run flavoured. The paper's own expectation is M₁ ∼ 10¹⁰, M₂ ∼ 10¹³
   GeV. Any part of its scan above 10¹² GeV would return zero under the plan's rule, by fiat.

A sharp switch also creates artificial discontinuities exactly at 10⁹ and 10¹² GeV, where minimum-M₁
values cluster. In the MSSM the thresholds move by (1 + tan²β), which the plan does not state.

**Fix.** Primary = ULYSSES full density-matrix equations (2DME for 2RHN, 3DME for 3RHN) at every mass,
no switching, with decoherence rates scaled by (1 + tan²β) in the MSSM, as in A5 §5.1. Boltzmann
variants (1BE1F/2BE2F/2BE3F) are cross-checks used only inside their own validity range. Record the
decoherence-width ×0.3/×3 variation (A5 §9.9) as a systematic at each minimum-M₁ point.

### F2. "Success somewhere on the scan" plus a ratio grid through 1 manufactures false positives (PLAN §5, §6)

The free ratios are scanned over 10⁻³–10³ on a logarithmic grid, which contains or crowds around
x = M_j/M_i = 1. The non-resonant CP asymmetry grows like 1/(1 − x) there, and ULYSSES's non-resonant
equations are unreliable for |x − 1| ≲ 0.1 (A5 note §10). Because success is "η_B ≥ 6.1×10⁻¹⁰
somewhere on the scan", almost any model with non-zero CP invariants will "succeed" at a grid point next
to x = 1. The criterion would then measure the grid, not the model.

**Fix.** (a) Exclude |x − 1| < 0.1 (or 0.2) from the non-resonant scan, pre-registered. (b) Near-degenerate
or resonant success is reported in a separate column, and counts as a survivor only if the model itself
predicts the degeneracy. (c) Success requires a window: the condition must hold on at least two adjacent
grid points in each scanned direction, with the right sign, and with no sign flip under the systematics
(decoherence widths, initial abundance). Isolated points and points next to a sign change are "fragile"
(the A5 note already used this word) and do not count.

---

## SERIOUS

### S1. Zero by construction is much larger than the plan assumes, and should be settled before computing

The Dirac matrix is proportional to a permutation in G2 and G4, not only in "some versions" of G2:
- 2107.04042: M_D = y_D v_u P₂₃ (Eq. near line "MD = yD vu P23").
- 2401.17810: M_D ∝ P₂₃, and the paper derives M₂/M₁ = m₃/m₂, M₃/M₁ = m₃/m₁ (NO) from it.
- 2511.16348: M_D = y_D P₂₃ v_u (and Model C's M_ν = −m₀² U_ℓ† P₂₃ M_R⁻¹ P₂₃).
- 1908.02770 (TM1, 3RHN) has the same P₂₃ structure (CENSUS).

Then Y†Y ∝ 𝟙 in any heavy basis, and every flavoured CP asymmetry ε_αi ∝ Im[Y*_αi Y_αj (Y†Y)_ij or ji]
vanishes, not only the total. About 7–8 cases (G2 and G4, most of the 3RHN models) are therefore zero
at tree level in every flavour treatment. The plan's zero rule covers this in words, but the
groups file does not flag G4, and the plan would scan them anyway.

Further gaps in the rule:
- "Exactly degenerate heavy neutrinos" must say whether a degenerate pair among three counts (that pair
  contributes zero; the third does not).
- When the total asymmetry vanishes but flavoured ones do not (1812.05620), the rule must say plainly that
  this is not "zero by construction".
- "The single most natural correction the source paper names": none of the G2/G4 papers names one, so in
  practice this clause does nothing. Meanwhile there is a parameter-free, physical correction that a
  referee will ask about: renormalisation-group running from the scale where the modular structure holds
  down to M_i. Charged-lepton Yukawas spoil Y†Y ∝ 𝟙, and for degenerate spectra the running also splits
  the masses ("radiative leptogenesis", e.g. González Felipe, Joaquim, Nobre; Branco et al.). For
  supersymmetric models at fixed points this is the natural low-scale route that avoids the gravitino.

**Fix.** (1) Add an analytic pre-screen step before any ULYSSES run: compute Y†Y in the heavy mass basis,
all ε_αi, and the CP invariants Im[(Y†Y)²_ij] and Im[Y*_αi Y_αj (Y†Y)_ij]. If all vanish to 10⁻¹², the
model is "zero at tree level" and no scan is run. (2) State the partial-degeneracy and Σε = 0 cases
explicitly. (3) Pre-register one correction for every zero case, whether or not the paper names it:
one-loop RG running (MSSM if SUSY, with the paper's tan β) from the paper's stated high scale (or
2×10¹⁶ GeV) to M₁, then the resonant/near-degenerate solver if the induced splitting is small. Report
it as a separate column ("radiative"), never as an ordinary success.

### S2. Fit region is a confidence region, not a goodness-of-fit test (PLAN §4, §5)

"Δχ² ≤ 9 against current oscillation data" around the model's own best fit says which parameter values
the data allow given the model. It does not say whether the model fits at all: a model with
χ²_min = 40 still has a fit region. Only θ₁₂ (JUNO) is a pass/fail cut. Models fitted to NuFIT 3–5 data
(2018–2022 papers) may now fail θ₂₃, θ₁₃ or the mass ordering at more than 3σ, and the plan would let
them through.

Ambiguities: Δχ² relative to what minimum? Which observables, which ordering's NuFIT table? Is JUNO's
θ₁₂ inside the χ² that defines the region? If it is, the JUNO cut "anywhere in the fit region" is
circular. If NuFIT 6.1 already includes JUNO's 59-day result, using JUNO again double-counts it. Check
which data NuFIT 6.1 includes.

**Fix.** (a) Add an absolute cut: the model's own χ²_min against current data, without JUNO θ₁₂, below
a pre-registered threshold (for example each observable within 3σ, or the p-value for the model's
degrees of freedom). (b) Define the region as Δχ² ≤ 9 relative to the model's own minimum, with
observables and data versions listed. (c) Keep JUNO out of the χ² that defines the region, or state
that NuFIT 6.1 already contains it and use the version without it. (d) Models with more than three free
parameters need more than 20 points, for example 10 × (number of parameters).

### S3. JUNO cut: preliminary versus published, and how binding it is (PLAN §4)

A pre-registered primary cut on a conference-slide value (207-day, July 2026) is what a journal referee
will query first. Also note how little a 3σ cut removes: TM1 (0.318) sits at 2.2σ from the preliminary
value and passes; S4′ C/D (0.333) sit at 4.6σ (preliminary) versus 2.7σ (published), so their status
depends on which number is primary. The "anywhere in the fit region" clause adds a second allowance on
top of the 3σ.

**Fix.** Make the published 59-day result the primary cut, or keep the preliminary one but pre-register
an update rule: when the 207-day paper appears, it replaces the slide value and every flagged model is
re-classified. Report every model's pull in σ against both values as a continuous column, so the
binary cut is not the only thing a reader sees. For models with a sharp θ₁₂ sum rule, the pull at the
benchmark and the extreme over the region should both be shown.

### S4. Supersymmetric treatment and the gravitino rule are not defined well enough to classify (PLAN §6)

- All in-scope models except 2111.05674 are supersymmetric (holomorphic). The plan does not say which
  result is primary for them. The SM numbers describe a non-supersymmetric counterpart that does not
  exist in scope (CENSUS item 7: no non-holomorphic exact-fixed-point type-I seesaw was found).
  **Fix:** MSSM is primary for SUSY models; SM results reported as a labelled reference column.
- **"T_RH = M₁" is not sound.** With zero initial abundance the solver starts at z ≪ 1, which assumes
  T_RH ≫ M₁, while the gravitino bound is then applied at T_RH = M₁. These do not match. In strong
  washout T_RH can sit below M₁ (A5 §5.2: lowest T_RH ≈ 1.1×10¹⁰ GeV at M₁ ≈ 5×10¹⁰ GeV for case
  VIII), and in weak washout it must sit well above. **Fix:** compute T_RH,min directly, as A5 §5.2
  did (start the evolution at z_RH = M₁/T_RH with no heavy neutrinos and no asymmetry, minimise over M₁),
  and apply the gravitino bound to T_RH,min. State instant reheating as an assumption (T_max > T_RH in
  non-instant reheating makes it optimistic).
- **Gravitino categories have no pass rule.** The A5 "≳ 1–40 PeV" split-SUSY category removes the bound
  for any T_RH, so under that category every SUSY survivor passes and the gravitino column means nothing.
  The 0.1–1 PeV category depends on the LSP type and mass and on a production coefficient c = 2.3–4.5
  (A5 §5.2), and the cut-off was estimated only to a factor of about 2. The light-gravitino case
  (stable gravitino LSP, gauge mediation) is missing. **Fix:** report a per-category verdict (light
  stable; 0.1–10 TeV unstable, T_RH ≲ 10⁶ GeV; 0.1–1 PeV with higgsino LSP; ≳ PeV split), and
  pre-register which category defines "survivor" (suggest: survives the 0.1–1 PeV category with a
  higgsino LSP above the LEP floor; split-SUSY survival reported but not counted).
- **tan β.** tan β = 10 as primary does not match the scenario that rescues these models (mini-split
  with 125 GeV Higgs needs small tan β; A5 reran at tan β = 2). For GUT-scale fits the paper's own tan β
  must be used, or the leptogenesis and the low-energy fit are inconsistent: 2103.16311 uses tan β = 10,
  M_SUSY = 10 TeV; 2103.02633 and 2309.15901 use tan β = 5; 1812.05620 uses 5. **Fix:** use the paper's
  tan β where it states one, otherwise tan β = 10, with 2 and 30 as systematics. Record which.
- **Washout systematic.** The A5 MSSM solver is home-built, without scatterings or spectators, and the
  sneutrino-washout factor moves η_B by ×0.37–1.75 (A5 §5.1). **Fix:** carry this as a pre-registered
  systematic: a SUSY verdict counts only if it holds at both washout factors 4/3 and 4.

### S5. Heavy-mass scan ranges and the 3RHN/N₃ treatment are incomplete (PLAN §5)

- **Upper end.** M₁ up to 10¹⁴ GeV with ratios up to 10³ puts M₂ at 10¹⁷ GeV, above any GUT or
  compactification cutoff, and Yukawas approach non-perturbative values (|y|² ≈ m̃ M / v² is about 10²
  at M = 10¹⁷ GeV, m̃ = 0.05 eV). **Fix:** require all M_i ≤ the paper's high scale (default 2×10¹⁶ GeV)
  and |Y_αi| ≤ 1 (or ≤ √(4π)); grid points violating either are excluded, not counted.
- **Lower end.** A5 MSSM minima reached 7.7×10⁹ GeV; flavour and N₂ effects can push minima towards
  10⁹ or below. A minimum found at the 10⁹ edge is a censored value. **Fix:** start at 10⁸ GeV (cheap)
  and flag any minimum within one grid step of an edge.
- **Grid.** "Fixed logarithmic grid recorded in the run files" leaves the resolution to after the
  computing. A5 found windows as narrow as x ≈ 0.7–0.8 (case IX). **Fix:** pre-register the resolution
  (for example ≥ 8 points per decade in x, ≥ 4 in M₁) and a refinement rule near sign changes; use
  η_B ∝ M₁ at fixed x to solve for minimum M₁ rather than read it off the grid.
- **Definition of the ratio and ordering.** "M₁ and each independent ratio" with M₁ as the lightest makes
  ratios < 1 meaningless; the A5 parametrisation was (M_atm, x = M_sol/M_atm). **Fix:** scan named
  states (M_atm, M_sol, …) and report the ordering as a permutation of named states; M₁ is just the
  lightest.
- **3RHN models.** The plan never says how N₂ and N₃ enter. **Fix:** 3RHN models use 3DME with all three
  states decaying (A5 checked 3DME = 2DME when N₃ decouples). N₃'s production and washout are included;
  if M₃/M₂ < 1.1 the resonant rule of F2 applies. For 2RHN models, state that N₃ is absent (not just
  heavy) and that m_lightest = 0. Where the model's M_R is not diagonal (1910.03460 3RHN, 2111.05674),
  specify a Takagi factorisation to real positive masses with the phases moved into Y.
- **"Fixed ratios" need checking per paper.** Where a weighton enters the RH masses (2103.16311 Eq. 39,
  M_atm ∝ M₁′φ̃³ versus M_sol ∝ M₁) the ratio is set by φ̃ and free couplings, so a natural range exists.
  The reproducer should record whether each ratio is fixed, natural-range or free.

### S6. GUT-scale fits: "the high-scale Yukawa matrices the paper itself provides" (PLAN §2)

The papers provide dimensionless directions and effective masses (m_a, m_s), not Yukawas: Yukawas exist
only after M_i are chosen. Leptogenesis happens at M_i, not at Λ_GUT. A5 §9.8 found that running alone
changes η_B by −12% to +25%, and in SUSY with large tan β more. The fit region for these papers
(2103.16311, 2309.15901, 2312.09010, 2103.02633) also needs each sampled point run down, which the plan
does not say. The heavy masses are thresholds in that running, so scanning M_i freely shifts the
low-energy fit slightly.

**Fix.** For GUT-scale fits: take the paper's parameters at the paper's scale, build Y for each (M_i),
run Y (MSSM, paper's tan β, paper's M_SUSY) to M_i, then run leptogenesis. For the fit region, either
rerun each point to low energy with the same RGEs or, if that is not feasible, state that the region is
the paper's own and the absolute cut (S2) is applied with the paper's own running. 2312.09010's non-
diagonal (lower-triangular) charged-lepton mixing must be applied before writing Y in the charged-lepton
mass basis.

### S7. De-duplication criterion: right idea, wrong object and wrong tolerance (PLAN §3)

The plan is right that the same light texture is not enough. A different decomposition of m_ν into
heavy-state contributions, different charged-lepton corrections or a different M_R all change ε_αi and
K_αi. But:
- At an admitted point the Yukawas are not fixed: for 2RHN models with free masses only m̃_i = |y_i|²v²/M_i,
  the unit columns ŷ_i and their relative phases are. Comparing "Dirac Yukawa and M_R at the admitted
  point" is undefined until masses are chosen.
- A 1% entry-wise relative criterion fails on zero or tiny entries, and phases of small entries are noise.
- Comparing best-fit points makes the CSD(1+√6) fits of 2103.16311, 2211.00654, 2304.05958, 2309.15901
  and 2601.09598 "different models" because their fitted (m_a, r, η) differ by more than 1% (and some are
  GUT-scale). G1 would then fill about 10 rows with one model, waste compute and weight any "pattern".
- Lepton rephasing must act on doublets and charged leptons together; CP conjugates and μ–τ mirrors must
  stay distinct (they predict different δ, octant), which the plan should say.

**Fix.** Two levels. (1) **Same model:** there is a map of parameters under which the parametrised
(Y_D(p), M_R(p)) agree up to lepton-doublet rephasing, heavy-state phases and relabelling. Test it on the
structure (normalised columns ŷ_i, which heavy masses are free, which are fixed). (2) **Same fit:**
compare basis-invariant quantities: m̃_i, |ŷ_αi|², the CP invariants Im[ŷ*_αi ŷ_αj (ŷ†ŷ)_ij] and the
light-sector predictions, to 1% relative or 10⁻³ of the largest entry, whichever is larger. One row per
model, each published fit listed under it as a fit; the model's fit region is the union. Run leptogenesis
once per model (at each fit's benchmark only as a check).

### S8. The survivor map can mislead through the CP-conjugate selection (PLAN §8)

The plan correctly notes that the ordering is tied to sin δ. But papers usually publish only one of a
CP-conjugate pair (often the conjugate fixed point τ → −τ̄ is equally valid), and they pick the one in
the half-plane the data prefer (sin δ < 0 for NO). The survivors will then cluster by ordering because
of what authors chose to publish and the current preference of T2K/NOvA, not because of physics. A
"pattern" across three groups could arise this way, and the groups themselves are not independent
(G1, G5 and G6 share CSD textures; G8 has 35 cases from one paper).

Also: "pattern" is not defined; plotting survivors only (no failures) hides what the cuts did; the
benchmark point alone hides the fit-region spread.

**Fix.** (a) For every admitted model, add its CP-conjugate image as an explicit row whenever its δ is
inside current 3σ, flagged "conjugate, not published". (b) Define "pattern" in advance (for example: all
survivors in a group share an ordering within one sign of sin δ) and count by model (after S7), not by
case. (c) Show all admitted models on the map, survivors highlighted, failures greyed by reason, each
with its fit-region extent in (δ, sin²θ₂₃). (d) Add a sentence that survival is conditional on the
treatment choices listed in Section 6.

### S9. Validation gates do not cover what is new (PLAN §7)

- Gate 1 uses the A5 settings (2DME at all masses; M_atm = 10^9.5–10^13.75). If the new primary
  treatment differs (e.g. after F1 is fixed it should match A5; if not, the gate cannot pass). **Fix:**
  state that gate 1 runs with A5 settings and is a regression test; it is not independent (same code
  lineage).
- No gate tests 3DME with three decaying states, a non-diagonal M_R (Takagi step), the MSSM solver
  against an external result, or the analytic zero pre-screen. **Fix:** add (i) a published 3RHN flavoured
  benchmark, for example a ULYSSES example or a published three-RHN result, reproduced in sign and
  magnitude; (ii) a test that a P₂₃ Dirac matrix gives all ε_αi = 0 to machine precision and that a
  random unitary-rotated version also does; (iii) an MSSM benchmark against a published flavoured MSSM
  calculation (e.g. Antusch–King–Riotto type), even if only to 30%.

### S10. ΔL = 1 scatterings are not mentioned (PLAN §6)

A5 §9.9 found scatterings change η_B by 0.2–0.8× and flip the sign for case I when applied at T > M₁.
That is the largest known systematic for N₂-dominated, high-scale solutions. The plan says nothing about
it. **Fix:** pre-register 3DMEsct (scatterings at T ≤ M₁) as a systematic at every minimum-M₁ point; a
result whose sign flips with the full prescription is labelled "treatment-dependent" (not silently kept).

---

## MINOR

- **M1. Status logic.** The plan names primary, thermal start and a Boltzmann check, but gives no table
  of how their combinations map to labels (robust / treatment-dependent / thermal-only / fragile / zero).
  The A5 note used "robust = all three agree". Write that decision table into §6.
- **M2. Boltzmann check location.** "At every model's minimum-M₁ point" will usually be in the 10¹¹–10¹²
  GeV transition region where 2BE2F is known to fail (A5 §9.9). Then "treatment-dependent" is largely a
  statement about 2BE2F. Specify the variant by mass (1BE1F above, 2BE2F middle, 2BE3F low) and note the
  expected disagreement in the transition region.
- **M3. Sign of sin δ inside the fit region.** If a model's region spans both signs of sin δ (A5 cases II
  and IX), the ordering is "undetermined by data". Say so in §6.
- **M4. Admission tolerance.** "To the precision the paper quotes, and in any case within 0.5° …" is
  ambiguous (tighter or looser?). Say "the larger of the paper's last quoted digit and 0.5°/1%".
- **M5. Papers without a best fit or with missing observables.** 1908.02770 has no numerical best fit
  (CENSUS) but is not in the region-validated tier; 2309.15901 does not re-quote sin²θ₁₂; 1812.05620 does
  not quote θ₁₂. Give a rule: reproduce what is quoted; the reproducer then performs a fresh fit to
  current data, which becomes the benchmark, flagged.
- **M6. 2212.10666 (G10).** The paper takes the PMNS matrix real (its p. near line 856: real PMNS, CP
  phases left for later). With real couplings all CP asymmetries vanish whatever the degeneracy. Record
  it as zero at tree level for two independent reasons; its δ = 0 or π must also pass S2's absolute cut.
- **M7. 2111.05674 (G11).** One heavy Majorana fermion is dark matter. Extra decay channels and
  scatterings involving the dark sector are not in ULYSSES. Label the result "indicative" in addition to
  benchmark-only.
- **M8. Cosmology.** No Σm_ν treatment. 2103.02633 and 1908.02770 predict quasi-degenerate light masses
  and a large Σm_ν (2103.02633 says so in its conclusion); IO cases in Δ(96) give Σm_ν ≳ 0.1 eV. Record
  Σm_ν against DESI DR2 as a column; pre-register whether it is a cut (suggest: column, not a cut, as A5
  did).
- **M9. Compute order.** Do the analytic pre-screen (S1) for all models first; it takes seconds and
  removes G2, G4, G10 from the scan. Then G8 (35 cases) after de-duplication (S7), not before; the order
  in §9 is otherwise fine.
- **M10. Fit-region leptogenesis check.** Say at which (M_i) each sampled point is evaluated: the
  benchmark heavy masses where the benchmark succeeded, as in A5 §9.4. Don't rescan the full grid per point.
- **M11. η_B target.** Quote the Planck value used (6.12 ± 0.04 ×10⁻¹⁰) and that ≥ 6.1×10⁻¹⁰ assumes M₁
  can be lowered to avoid overproduction; check that lowering M₁ does not cross a sign change.
- **M12. NuFIT 6.1.** Confirm the version exists and which JUNO data it already includes (see S2).
- **M13. Conventions file.** pipeline/CONVENTIONS.md does not exist yet. It must exist and be refereed
  before reproducers start (plan says "written before"; make it a gate).

---

## What the plan gets right (do not change)

- Pre-registration with dated amendments and dual reporting of affected results.
- Rebuilding from the PDF, a strict admission test, and "not reproducible" logged rather than patched.
- Keeping cases with the same light texture separate unless the high-energy matrices agree (the idea).
- Vanishing initial abundance as primary, thermal as secondary.
- Tying each ordering to the predicted sign of sin δ and refusing CP-conjugate flipping.
- "Zero at tree level" reported honestly, with no tuned splitting.
- JUNO failures still run and reported.
- Descriptive-only map, no probabilities, plotted per ordering.
- Validation gates before new runs, the blind 20% cross-check, red team at the end.
- Pausing a group when more than a third of its cases fail admission.
