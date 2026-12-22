# Referee report, round 2: docs/PLAN.md v0.2

Referee: independent second-round referee (AI agent), 22 December 2026. Read, in order:
`referee/plan_v0.1_A.md`, `referee/plan_v0.1_B.md`, `docs/PLAN.md` (v0.2), `docs/SCOPE.md`, `docs/TEAM.md`,
`models/GROUPS.md`, plus `models/CENSUS.md`, `README.md` and the A5 note (`/home/claude/a5new/docs/note.md`,
Sections 2, 3, 5, 5.1, 5.2, 9, 10). A text search of five zero-candidate PDFs (1908.02770, 2103.02633, 2107.04042, 2401.17810,
2511.16348) checked whether they state a high scale or tan β. Nothing was computed.

Severity: **FATAL** = would invalidate results; **SERIOUS** = must fix before computing; **MINOR** = fix or
clarify, not blocking.

**Verdict: NOT READY TO FREEZE.** v0.2 is a large improvement. Both round-1 FATAL items are fixed in
substance and there are no new FATAL problems. But ten SERIOUS items remain (Section 3). They are text changes,
not redesigns. Most could be settled in one more short revision, which the lead can check against this list.

---

## 1. Round-1 FATAL and SERIOUS items

### Referee A

| # | Issue | Status | What is missing in v0.2 |
|---|---|---|---|
| F1 | Flavour-regime switching | **RESOLVED** (primary) | The ×0.3/×3 decoherence-width systematic (A5 §9.9) was dropped without comment. The Boltzmann check is "only where valid", but validity is not defined (MINOR m6). |
| F2 | "Success somewhere" and the x = 1 grid | **RESOLVED** in substance | The \|x−1\| < 0.1 exclusion, the separate resonant label and the adjacency rule are in. "No sign flip under systematics" became a label, which is acceptable. The adjacency rule itself is ill-defined (N6). |
| S1 | Zero by construction | **PARTLY** | Pre-screen added and G4 flagged. But (a) the pre-screen criterion contains a physics error (N1); (b) partial degeneracy and the "Σε = 0 but flavoured ≠ 0" case (1812.05620) are not stated; (c) the radiative correction is underspecified and mostly vacuous (N3). |
| S2 | Confidence region vs goodness of fit | **PARTLY** | Absolute cut, own-minimum Δχ² and JUNO kept out of the χ² are all in. The dof counting, whose best fit, the χ² form and the IO offset are undefined (N4). There is no rule for what to do if NuFIT 6.1 contains JUNO. |
| S3 | JUNO preliminary vs published | **RESOLVED** | Only the pass-rule wording needs fixing (m1). |
| S4 | SUSY treatment and gravitino | **PARTLY** | MSSM primary, computed T_RH,min and the paper's tan β are in. The gravitino categories have no pass rules (N7). The MSSM solver does not exist for 3RHN, and the SUSY labels are undefined (N2). The tan β systematic choice is weak (m3). Instant reheating is not stated as an assumption. |
| S5 | Scan ranges, 3RHN, N₃ | **PARTLY** | The lower edge, censoring, named states, 3DME with N₃, Takagi and |Y| ≤ 1 are in. Missing: the cap applies only to M₁, not to every M_i ≤ the paper's scale (m4). There is no rule for fixed-ratio or natural-range ratios (N6). There is no refinement near sign changes. |
| S6 | GUT-scale fits | **PARTLY** | Y is run to each M_i. How the absolute χ² and the fit region are evaluated for GUT-scale models (running per trial point) is not said. The MSSM RGE code with RHN thresholds does not exist yet (N3, N4). |
| S7 | De-duplication | **PARTLY** | Two levels and a planted duplicate are in. But the "same fit" invariants depend on the freely scanned heavy masses, and it is not said whether separate fits of one structure are separate counting units (N9). |
| S8 | CP-conjugate selection and patterns | **PARTLY** | Conjugates are plotted, patterns are pre-listed, and failures are shown. The conjugate's ordering is stated incorrectly, P1 is construction-linked, the fit-region extent is not plotted, and the "conditional on treatment" sentence is absent (m9, m10). |
| S9 | Validation gates | **PARTLY** | The 3RHN, MSSM, Takagi and duplicate tests are in. The zero-asymmetry unit test is wrong as written (N1). There is no regression of A5's MSSM results, although MSSM is primary for 16/17 papers. There is no gate for the RGE code or the 3-state MSSM solver (N2, N3). |
| S10 | ΔL = 1 scatterings | **PARTLY** | It is in as a label, but which prescription (full, or T ≤ M₁ only) is not said. It is unavailable for the MSSM primary (N2). |

### Referee B

| # | Issue | Status | What is missing in v0.2 |
|---|---|---|---|
| F1 | Survivor definition has free choices | **PARTLY** | The decision table, benchmark-decides rule, per-category counts and quasi-degenerate exclusion are in. The gravitino categories have no numerical pass rule (N7). The label rule is ill-defined at the minimum-M₁ point (N5). |
| F2 | Compute budget | **PARTLY** | It has a 300 core-hour cap, measurement in gate 1 and a "not run (budget)" listing. There is no pre-registered order of cuts. The 3RHN two-ratio grid is not costed. "Lean mode" uses the same coarse grid, so it is barely lean (N8). |
| S1 | Admission tolerance, convention set | **PARTLY** | Tolerance and an automatic finite set are in. Y ↔ Yᵀ is not in the set. There is no minimum-observable rule for papers that quote few observables (1812.05620, 1908.02770, 2309.15901), and no tolerance for region-validated models (m7). |
| S2 | Pause-and-review | **RESOLVED** | Optional: flag "admitted after convention change". |
| S3 | Oscillation-blind parameters | **PARTLY** | Grid, perturbativity and censoring are in. The Yukawa-rescaling rule is not written. There is no protocol for parameters not fixed by oscillations (1812.05620 RH sector) (m5). |
| S4 | Flavour switching | **RESOLVED** | |
| S5 | Fit region underspecified | **PARTLY** | The χ² form, the GUT-scale running of trial points and the points used for the fit-dependent label are missing (N4, N10). |
| S6 | Blind cross-check | **RESOLVED** (minor) | Which runner the cross-checker uses, and how "disputed" is resolved, are not said (m12). |
| S7 | Validation gates | **PARTLY** | As A-S9. The zero test is wrong (N1). There is no MSSM regression. |
| S8 | Pattern rule | **PARTLY** | Pre-listed and all reported. P1 is the built-in sin δ–ordering link, which B asked to exclude or label. Orderings are not comparable across structures (m10). |
| S9 | Zero-by-construction correction | **RESOLVED** in principle | A's radiative route was chosen; it has implementation gaps (N3). |
| S10 | De-duplication | **PARTLY** | As A-S7 (N9). |
| S11 | Freezing, amendments | **PARTLY** | The tag, sign-off and "results seen" record are in. `CONVENTIONS.md`, `BENCHMARKS.md` and the cross-check seed are not required to exist and be refereed inside the `prereg-v1` tag (m13). |
| S12 | Document contradictions | **PARTLY** | PLAN is now authoritative, and TEAM and SCOPE are updated. The README still says "PLAN.md (not written yet)". GROUPS.md still cites "PLAN Section 3" and the old de-duplication criterion (m14). |

---

## 2. Answers to the specific checks

**Radiative correction (§5).** It is not well defined and not computable with the planned tools as written. See N3.
ULYSSES does no RG running. The A5 code has one-loop SM + 2RHN Yukawa running (note §9.8, checked against
PyR@TE). It has no MSSM RGEs for Y_ν and M_R with 3 RHN thresholds. "If the paper's scale is not stated, the correction is not run" empties
the column for most zero cases. The text search found no stated high scale or tan β in 1908.02770, 2107.04042 or
2401.17810. 2103.02633 states a GUT-scale fit with tan β = 5. For 2212.10666 the couplings are real, so radiative
running cannot create CP violation.

**Absolute χ² and dof.** Not well defined (N4). The data with θ₁₂ removed are 5 observables (sin²θ₁₃, sin²θ₂₃, δ,
Δm²₂₁, Δm²₃₁). LMS-type models with (m_a, r, η) have dof = 2, but 4-parameter fits have dof = 1. Models with ≥ 5 free parameters
(2111.05674, possibly 1812.05620 depending on counting) have dof ≤ 0 and no quantile.

**300 core-hours vs the lean scan.** This is a rough order of magnitude, to be replaced by gate-1 timing. Take M₁ from 10⁸ to 2×10¹⁶ at 0.25 dex
(≈ 34 points, fewer after |Y| ≤ 1). x from 10⁻³ to 10³ at 0.25 dex gives 24 points after the exclusion. A 2RHN coarse grid is then ≈ 800 solves, and bisection (≈ 3 per x) adds ≈ 70. Systematics
(≈ 6 variants × re-bisection) add ≈ 50, and the SUSY T_RH,min search ≈ 100. That is ≈ 1000 solves per 2RHN model. At 2–10 s per
solve this is 0.6–3 core-hours, so ≈ 65 2RHN rows cost ≈ 40–200 core-hours: feasible. A 3RHN model with two free
ratios needs ≈ 34 × 24 × 24 ≈ 2×10⁴ coarse solves, which is 10–60 core-hours each with 3DME. Convention-ambiguous models multiply
the cost. GUT-scale models add an RG integration per grid point. So 300 is plausible only if few non-zero 3RHN models with two
free ratios remain, and solves take ≲ 5 s. There is no pre-registered rule for what to cut if they don't (N8).

**Gravitino categories.** Not well defined as pass/fail (N7).

**Two adjacent grid points.** Ambiguous for fixed-ratio models, 3RHN models, across the excluded window and for
"no sign change" (N6).

**Can ULYSSES 2DME/3DME do the MSSM with (1 + tan²β) decoherence scaling?** No. ULYSSES 3.0.2 has no MSSM
mode. The A5 MSSM work has two parts (note §5 and §5.1):
- a patch on ULYSSES 2BE2F/2BE3F only, Boltzmann (`run()` refuses other solvers in SUSY mode);
- a separate, home-built two-heavy-state density-matrix solver (`susy_dme/mssm_dme.py`, from the independent §9.7
  solver). It has decays and inverse decays only, no scatterings and no spectators, and (1 + tan²β)-scaled widths.

So the SUSY primary exists only for 2RHN models, and it is not ULYSSES, which is what §6 "Code" says. No 3-state MSSM density-matrix solver exists.
3DMEsct scatterings are SM-only. The MSSM Boltzmann cross-check exists only through the 2BE2F/2BE3F patch (N2). The
(1 + tan²β) scaling itself is physically right (y_τ² ∝ 1 + tan²β at fixed m_τ).

---

## 3. New or remaining problems in v0.2

### SERIOUS

**N1. Physics error in the pre-screen (§5) and gate 3.** §5 lists "Y†Y … real" as a condition under which
"every flavoured CP asymmetry vanishes identically". That is false. With Y†Y real, the unflavoured ε_i ∝
Im[(Y†Y)²_ij] vanishes. But the flavoured ε_αi ∝ Im[Y*_αi Y_αj (Y†Y)_ij] and the L-conserving term
Im[Y*_αi Y_αj (Y†Y)_ji] do not vanish when Y itself is complex. This is the standard "leptogenesis from PMNS
phases" case, and the SCOPE ruling for 1812.05620 depends on it. As written, the rule could label such a model "zero at
tree level" and never run it. Gate 3's "a model with Y†Y real gives zero asymmetry" would either fail with flavoured
DME or test the wrong thing.
*Fix.* Zero at tree level means that all ε_αi (both terms, every i, every α) vanish in the heavy mass basis, to 10⁻¹²
relative to the Davidson–Ibarra scale. List the sufficient conditions correctly: Y ∝ unitary (so Y†Y ∝ 𝟙);
exact degeneracy of all states, or of a pair, in which case only that pair's mutual contribution vanishes; all couplings real. "Y†Y real" gives
"unflavoured zero, run flavoured". Gate 3 then has two tests: Y = y·(random unitary) gives every ε_αi = 0, and Y†Y
real with complex Y gives Σ_α ε_αi = 0 but ε_αi ≠ 0.

**N2. The SUSY primary solver is mis-stated and incomplete.** See Section 2. 16/17 papers are SUSY.
*Fix.*
- (a) §6 should name the MSSM solver as the A5 home-built density-matrix solver, not ULYSSES.
- (b) Before freezing, either extend it to three heavy states, or rule that SUSY 3RHN models with non-zero tree-level CP are run in the SM
  3DME with a labelled "SM proxy" verdict.
- (c) Add gate items:
  - the 3-state MSSM solver with SUSY off must equal ULYSSES 3DME (10⁻⁶);
  - with N₃ decoupled it must equal the 2-state MSSM solver;
  - an A5 MSSM regression: Table 3b minimum M₁ and the §5.2 T_RH,min table to 0.1 dex.
- (d) Define the SUSY labels:
  - scatterings: "not available in MSSM", or the SM 3DMEsct/3DME ratio (T ≤ M₁ prescription) applied as a factor, stated as such;
  - Boltzmann check: the patched 2BE2F/2BE3F for 2RHN only.

**N3. The radiative correction is not specified enough to compute.**
*Fix.* Pre-register:
- (a) the RGEs: one loop, SM or MSSM, for Y_ν, M_R and Y_e, with each N_i integrated out at its own mass, as in A5 §9.8, and MSSM with the paper's M_SUSY. Add a gate that checks them against PyR@TE (the SM part is already done).
- (b) Where the heavy basis is fixed: at the scale of each decay, after running. For exactly degenerate states, diagonalise after running.
- (c) The solver. Induced splittings are ~ y_τ²(1+tan²β)/(16π²)·ln(Λ/M) ≈ 10⁻⁵–10⁻³, deep inside the excluded |x−1| < 0.1 window. So the radiative column needs a resonant solver (ULYSSES 2RES/3RES or equivalent; say which). It also needs a stated regulator for the resonant self-energy, because the regulator choice is itself contested.
- (d) Λ when unstated. Either use 2×10¹⁶ GeV (A's suggestion) or keep "not run", but then the column must read "undefined (no scale)", not be blank, and SCOPE's promise should be reworded.
- (e) Record 2212.10666 as zero for two independent reasons: degenerate and real couplings.

Following the "referee early" principle, first estimate ε_rad analytically against the Davidson–Ibarra bound. Run
numerically only where the estimate is within ×10 of what η_B needs.

**N4. The absolute fit cut is not operational.**
*Fix.*
- (a) Count k = continuous parameters varied in the atlas's own fit, overall mass scale included. dof = 5 − k.
- (b) If dof ≤ 0, the cut becomes "every observable within its NuFIT 3σ range", and the model gets the low-predictivity flag.
- (c) The atlas re-minimises each model against NuFIT 6.1 without θ₁₂. State that the leptogenesis benchmark remains the paper's admitted point, unless that point has Δχ² > 9 from the new minimum. Then the new minimum is used and flagged.
- (d) χ² form: NuFIT 1D Δχ² tables for θ₁₃ and the Δm², the 2D (θ₂₃, δ) table, and the ordering-dependent tables with the IO–NO offset included. Say "with SK atmospheric" or "without".
- (e) GUT-scale models: every trial point is run down with the A5 RGEs (MSSM version per N3), or the model is benchmark-only with its paper's χ². Say which.
- (f) If NuFIT 6.1 includes JUNO's Δm²₂₁ that is fine. θ₁₂ is excluded anyway. Record it.

**N5. The label rule fails at the minimum-M₁ point.** "Systematics are run only at each model's minimum-M₁ point"
and "the verdict differs". At the minimum, η_B = η_obs by construction, so any variant that lowers η_B
"changes the verdict", and nearly every model gets every label.
*Fix.* For each variant, re-bisect M₁ at the same named ordering and x (≈ 8 solves). The label applies if the sign
flips, no solution exists below the scan cap and perturbativity limit, or the minimum M₁ moves by more than a factor 3
(0.5 dex).

**N6. The success rule "two adjacent grid points in x" is ambiguous.**
*Fix.* State:
- (a) Both points lie on the same side of x = 1, so the two grid points either side of the excluded window are not adjacent.
- (b) Each point succeeds at its own bisected minimum M₁ ≤ cap, with the correct sign, and the M₁ bracket contains no sign change.
- (c) 3RHN with two free ratios: success at a grid point plus at least one succeeding neighbour along each free ratio axis.
- (d) Fixed ratios (2401.17810, M₂/M₁ = m₃/m₂ etc.) have no x to scan. Success at the model's value, re-checked at ±0.1 dex as a fragility test. Natural-range ratios (2103.16311 weighton) are scanned only over the stated natural range. The reproducer records "fixed / natural-range / free" for each ratio.
- (e) Windows narrower than 0.25 dex (A5 case IX) fail by design. Say so.

**N7. The gravitino categories have no pass rule, and two of the three may coincide.** In A5 §5.2 the bound disappears
for a higgsino LSP at m₃/₂ ≳ 0.5–2 PeV and for a wino at ≳ 5–40 PeV. So for a higgsino, "1–40 PeV" and "≳ 40 PeV"
both mean "no bound". The edges are A5's factor-2 estimates, not physics boundaries.
*Fix.* A table, frozen with the plan:

| Category | Pass rule |
|---|---|
| 0.1–10 TeV unstable | T_RH,min ≤ 10⁶ GeV (expected: none pass, but recorded) |
| Light stable gravitino LSP (optional) | Stated bound, or "not assessed" |
| 0.1–1 PeV, higgsino LSP | Ω_LSP h² ≤ 0.12 at T_RH,min for a higgsino at the LEP floor of 100 GeV, with c = 3.2 primary and 2.3/4.5 as a label |
| ≳ 1 PeV (heavy, split) | No T_RH bound. Labelled "unconstrained by the gravitino" |

Merge 1–40 and ≳ 40 PeV unless a wino-LSP column is wanted. State instant reheating, and that T_max > T_RH makes the bound
optimistic. For the PeV categories, a 125 GeV Higgs needs small tan β (A5 used tan β = 2), so evaluate those
categories at tan β = 2 as well, or flag the mismatch with the paper's tan β.

**N8. There is no pre-registered rule for what to cut when over budget.** G8 (35 cases, about half the atlas and its newest paper) is last, so it is
the first casualty. The cost is measured in gate 1, but how to respond is left to an amendment written then.
*Fix.* Pre-register the cut order now:
1. Lean models use x at 0.5 dex and M₁ only up to the analytic perturbativity limit.
2. 3RHN two-ratio grids use 0.5 dex.
3. A seeded random G8 subset (seed fixed at freezing), interleaved after G7.
4. "Not run (budget)" for the rest.

Also make "lean mode" actually cheaper than the full scan, and budget per group.

**N9. The de-duplication invariants depend on scanned quantities.** For 2RHN models with free heavy masses, the
singular values of Y and the invariants Im[(Y†Y)²_ij] scale with √M_i and M_i. "At their best fits" they are
undefined until masses are chosen. The 1% relative tolerance is also undefined for invariants near zero.
*Fix.* Compare the scale-free quantities that A suggested:
- the light-side m̃_i;
- the unit columns |ŷ_αi|²;
- the flavoured invariants Im[ŷ*_αi ŷ_αj (ŷ†ŷ)_ij];
- the fixed mass ratios;
- the light observables.

Use the tolerance "1% relative or 10⁻³ of the largest, whichever is larger". State that the counting unit for survivors and patterns is the **structure**. Separate fits of one structure are listed, but they count once, and a structure survives if any admitted fit survives, with that noted.

**N10. The fit-dependent label has no defined points.** Sampling was removed, but the label is "checked with a 1D
search in M₁" at unnamed fit-region points.
*Fix.* Use the 2 × (number of predictions) extremal points from the optimiser: the minimum and maximum of δ, sin²θ₂₃, sin²θ₁₂ and m_ββ
under Δχ² ≤ 9, plus a seeded sample of 10 × k points.

### MINOR

- **m1.** JUNO pass rule: "the minimum or maximum … lies within 3σ" fails when the predicted interval straddles the
  band. Use "the interval [min, max] over the fit region overlaps the 3σ band", which equals a minimum pull ≤ 3.
- **m2.** Confirm that NuFIT 6.1 exists and which data it uses. Cite the η_B target (Planck 2018, 6.12 ± 0.04 ×10⁻¹⁰).
- **m3.** tan β systematic "5 or 30": where the paper's tan β is 5 (2103.02633, 2309.15901, 1812.05620) one variant is
  no variation. Use 2 and 30.
- **m4.** Cap every M_i (not only M₁) at the paper's high scale (default 2×10¹⁶ GeV). Running "from the paper's
  scale down to M_i" is undefined above it. For SUSY, evaluate perturbativity with v_u = v sin β.
- **m5.** Write the rescaling rule: Y_i = √(m̃_i M_i)/v_(u) × ŷ_i with the light fit held fixed. Give a protocol for RH-sector
  parameters not fixed by oscillations (1812.05620): scanned on a stated range, or the paper's value, labelled.
- **m6.** Restore the decoherence ×0.3/×3 systematic, or say why it was dropped. Define "Boltzmann where valid" by
  mass, with the (1 + tan²β) shift, and note that it is expected to fail in the transition region.
- **m7.** Convention set: add Y ↔ Yᵀ, or the mass-term ordering, where the paper's notation leaves it open. Give a minimum-observable rule
  for 1812.05620, 1908.02770 and 2309.15901, and a numerical tolerance for region-validated reproduction.
- **m8.** Bisection: bracket = the last failing and first succeeding coarse M₁. Refine x near any sign change.
- **m9.** Map: the CP conjugate's viable ordering is not automatically "the opposite". It is wherever the original has the
  wrong sign with |η_B| ≥ η_obs (η_B → −η_B), which needs no extra computing. Conjugates are not survivors. Plot the fit-region extent.
  Add the sentence that survival is conditional on the §6 treatment.
- **m10.** P1 restates the sin δ–ordering link built into 2RHN models (note §2). Label it as construction-linked. Named
  orderings (atm/sol) are comparable only between structures with the same named states, so restrict P1 to those.
- **m11.** Add a Σm_ν column (DESI DR2, not a cut). Label 2111.05674 "indicative" (dark-sector channels are not in ULYSSES).
  Define the low-predictivity threshold numerically (for example k ≥ number of observables).
- **m12.** Cross-check: the cross-checker's matrices go through the lead's runner, which should be stated. "Disputed" is resolved by a two-of-three majority
  plus a written reason. Record the MSSM benchmark in `BENCHMARKS.md` before running, as for the 3RHN one.
- **m13.** The `prereg-v1` tag must include `pipeline/CONVENTIONS.md`, `pipeline/BENCHMARKS.md` and the cross-check seed.
  Per TEAM, the plan referee should see `CONVENTIONS.md` before freezing.
- **m14.** README: change "PLAN.md (not written yet)". GROUPS.md: "PLAN Section 3" → Section 4, and drop the old
  de-duplication sentence or mark it superseded.

---

## 4. Verdict

**NOT READY TO FREEZE.** Before tagging `prereg-v1`, these must change: N1 (zero criterion and unit test), N2 (SUSY
solver and 3RHN route, SUSY labels, MSSM regression gate), N3 (radiative specification), N4 (χ² dof, best fit,
χ² form), N5 (label rule), N6 (success rule), N7 (gravitino pass table), N8 (budget cut order), N9 (de-duplication
invariants and counting unit) and N10 (fit-region points). None needs new physics or computing. After they are fixed,
the remaining MINOR items can be handled at freezing without another full referee round. A short check of N1–N10 by
one referee is enough.
