# Freeze-package check: PLAN v0.4, CONVENTIONS, BENCHMARKS, seeds

Referee: independent final referee (AI agent), 22 December 2026. I read `docs/PLAN.md` (v0.4),
`pipeline/CONVENTIONS.md`, `pipeline/BENCHMARKS.md`, `referee/plan_v0.3_round3.md`, `docs/SCOPE.md`, `docs/TEAM.md`,
`models/GROUPS.md`, `README.md`, the A5 code (`/home/claude/a5new/code/a5_lepto.py`, `a5_cases.py`), the A5 note
(Sections 2, 5, 9), the text of both benchmark PDFs (`pdftotext`), and the ULYSSES 3.0.2 source for `etab3DME.py` and
`ulsbase.py` (read only). No physics was computed. The only computation was a 3×3 random-matrix check of the Takagi
formula (item F2) and arithmetic on numbers printed in the papers.

The owner's two decisions (SM proxy for SUSY 3RHN models; no radiative or resonant correction in v1) are taken as given.

Severity: **FATAL** = would invalidate results; **SERIOUS** = must change before the tag; **MINOR** = fix at freezing,
not blocking (items marked "pre-tag" touch a frozen file or a seed, so should go in before the tag).

**Verdict: NOT READY TO FREEZE, but close.** No FATAL issue. Four SERIOUS items, all text changes of a few lines
(F1–F4 below). Two are errors in `CONVENTIONS.md` itself (the sign rule and the Takagi formula). Once fixed, the lead
can check the diff against this list and freeze. No further full referee round is needed.

---

## 1. Round-3 items in v0.4

| Item | Status | Note |
|---|---|---|
| S1 benchmark defined | **Done** (§2) | Paper's point unless Δχ² > 9 from our minimum; paper-fit models use the paper's point; "benchmark's ordering and ratio" defined. |
| S2 consequences of the two decisions | **Done, one gap** (§1) | Never survivors, not failures, out of denominators, SUSY survivor set 2RHN only, counts 3+4+2+1+1 = 11 (matches round 3). Missing from round-3 S2(a): which vev normalises Y for SM-proxy runs (v, not v_u) and that tan β / washout labels are "n/a" for proxy rows. MINOR (proxies are never survivors). |
| S3 rescaling rule, free/fixed/natural-range | **Done** (§4) | Ŷ = v Y M^(−1/2) with v = v_u for SUSY; comparison after classification. §6 scan range should cross-refer to §4 for natural-range ratios (MINOR). |
| S4 grid-point success | **Done** (§6) | Taken essentially verbatim, including "windows narrower than one grid step fail by design". |
| m-a full ε_αβ, threshold, degenerate pair, evaluation points | **Done** (§5) | |
| m-f drop "resonant only" | **Done** (§7) | |
| m-h gravitino | **Done, one gap** (§6) | 1.37×10¹⁰ to three figures, c = 2.3/4.5 labels, tan β = 2 label, 1–2 PeV ambiguous, light gravitino excluded with reason, instant reheating stated. Missing: "T_RH,min is minimised over M₁, ratio and ordering" (MINOR). |
| m-j JUNO interval overlap | **Done** (§3) | |

Other round-3 minors: m-b, m-c, m-d, m-e, m-g, m-i, m-k done; m-l (m7 Y↔Yᵀ, m11) done; m13 done (files and seeds exist).
**Not done:** m-l/m14 (README still says "PLAN.md (not written yet)"; GROUPS.md still cites "PLAN Section 3" and the
superseded "Dirac Yukawa and M_R agree up to rephasing" criterion); m-m (6.1 vs 6.12×10⁻¹⁰ still two values);
round-3 §2 budget note (a phase-3 cut must read "succeeds; gravitino category not assessed (budget)"); the m7
minimum-observable rule for 1812.05620/1908.02770/2309.15901; "Boltzmann where valid" for SM rows (A5 used "below
~10¹² GeV"). All MINOR.

---

## 2. CONVENTIONS.md against `a5_lepto.py`

What matches: v = 174 GeV and m_D = vY; v_u = v sin β (A5 note §5.2); the Jarlskog expression
J = Im(U_μ3 U_e2 U*_μ2 U*_e3) is exactly the code's; angles in the first quadrant and δ mod 360°; B = P U_ℓ† over
six permutations; conjugation as a search element; heavy-state naming and M₁ = lightest.

### F1 (SERIOUS). The conjugation / sign rule is stated two incompatible ways, and the PMNS convention is not stated.

- `a5_lepto.py` computes the PMNS matrix as the eigenvectors of m m† (`angles()`, commented "ULYSSES convention
  m = U d Uᵀ"). `basis()` then **searches** over conjugation and permutation so that δ computed *in that convention*
  equals the paper's δ, and `h_matrix()` passes the result to ULYSSES with **no further conjugation**. "The conjugated
  Yukawa" in the A5 note is simply the outcome of that search for the 2601.09598 cases (which write m = U* d U†).
- CONVENTIONS says both (a) "Matching the paper": conjugation is a convention-set element chosen to reproduce the
  paper's δ, and (b) "ULYSSES and the sign": "the Yukawa matrix passed to ULYSSES is therefore conjugated", as a
  blanket rule. It never says whether U or U* is the PMNS matrix when "diagonalising m m†".
- Read literally, (a) then (b) conjugates twice and flips η_B for every model. Read with the PDG convention
  m = U* d U†, (b) happens to be right for papers written that way but wrong for papers written m = U d Uᵀ.
  BENCHMARKS B3 already contradicts (b): 1808.01005 is passed **unconjugated**. The sign of η_B decides every
  ordering verdict, and the blind cross-checker sees only CONVENTIONS and the paper.

*Fix:* in "Mixing parameters": "U_PMNS is defined by m_ν = U diag(m_i) Uᵀ (the ULYSSES convention), i.e. m_ν m_ν† =
U diag(m_i²) U†, as in `a5_lepto.angles()`." In "ULYSSES and the sign": replace the two sentences by "The conjugation
element is the one selected at admission (δ in the convention above equals the paper's δ). The resulting Y is
passed to ULYSSES as it is, with no further conjugation. For 2601.09598 this selects conjugation (A5); for 1808.01005
it does not (B3)."

### F2 (SERIOUS). The Takagi rule is wrong as written.

CONVENTIONS: M_R = V* diag(M_i) V†, and Y → Y V*. With its own seesaw formula m_ν = v² Y M⁻¹ Yᵀ, M_R⁻¹ =
V D⁻¹ Vᵀ, so the mass-basis Yukawa is **Y V**, not Y V*. (Checked numerically on a random complex symmetric M_R:
Y V reproduces m_ν, Y V* does not.) Y V* is correct only if the paper's seesaw uses M_R*, which depends on the
paper's Lagrangian. The A5 code never diagonalised a non-diagonal M_R, so gate 1 cannot catch this; it affects B1
and every model with non-diagonal M_R (e.g. 1812.05620, 2212.10666, likely parts of G2/G4/G8).

*Fix:* "Write the paper's own seesaw formula as m_ν = v² Y M⁻¹ Yᵀ (M is M_R or M_R*, whichever the paper's formula
contains). Takagi-factorise M = W diag(M_i) Wᵀ with W unitary; then Y_mass = Y W*. Check: m_ν rebuilt from
(Y_mass, diag(M_i)) equals the paper's m_ν." Make that check part of the gate-3 Takagi unit test.

### MINOR (pre-tag, CONVENTIONS)
- **Sign of m_ν.** CONVENTIONS uses +v² Y M⁻¹ Yᵀ; ULYSSES and A5 use −v² h M⁻¹ hᵀ with h = i·Y (`h_matrix`). Any ±i
  per column leaves every CP invariant unchanged, so this is harmless, but say "Y passed to ULYSSES = iY, as in A5".
- **Basis action.** State that B acts as Y → B Y and m_ν → B m_ν Bᵀ (as in the code).
- **Inverted ordering.** `angles()` takes eigenvalues in ascending order, which mislabels states for IO (14 G8 "I"
  cases). Add: "mass states labelled as in PDG (m₂ > m₁, Δm²₂₁ the small splitting; for IO the ascending order is
  m₃, m₁, m₂)".
- **SM-proxy normalisation:** Y = Ŷ diag(M)^(1/2)/v (not v_u) for SM-proxy runs, recorded.
- **2RHN in ULYSSES:** A5 ran 2RHN models with the third column zero and M₃ = 10^18.5 GeV; state it.
- **One target value** (m-m): 6.1×10⁻¹⁰ vs 6.12×10⁻¹⁰.

### F4 (SERIOUS). Gate 1's reference values are not pinned.

PLAN gate 1 asks for "the published orderings and minimum M₁ to within 0.1 in log₁₀". The published A5 values are
approximate ranges ("≈ 1–2×10¹²", "≈ 4–5×10¹⁰ (2×10¹⁰ only at x = 0.1)"). They are also "robust" values, requiring
success in 2DME-zero, 2DME-thermal and 2BE2F, not the atlas primary. 0.1 dex against a range spanning 0.3 dex is not
a defined test. A gate that cannot fail cleanly does not show that the atlas pipeline equals the A5 pipeline.
*Fix:* name the reference files and the A5 commit in PLAN §8 or BENCHMARKS: `data/a5_scan_2DME.json`,
`a5_scan_2BE2F.json`, `a5_extra_scan_*.json`, `preflight/robust_windows.json`, `susy_dme/scan_*.json` and `trh_*.json`. Gate on
(i) η_B at the A5 grid points within 1% (same code and inputs), and (ii) orderings and minimum M₁ / T_RH,min derived by
the atlas bisection from those runs within 0.1 dex of the values derived the same way from the A5 JSON.

---

## 3. BENCHMARKS.md

### B1, 2109.04050 (3RHN, SM, full DME): **sound; keep gated.**
- Inputs are complete (Eq. B1 + Eq. 6; v_u does not enter K or ε). The masses (4.4×10⁹ to 8.9×10¹¹ GeV, ratio 203) lie
  inside the atlas scan. The paper's damping constants (Eq. 27, 8×10⁻³ y² T: 1.7×10⁻¹⁰ and 4.7×10⁻⁸ M_P/M₁) match
  ULYSSES `etab3DME.py` (1.7×10⁻¹⁰ and 4.85×10⁻⁸, about 3% apart). ULYSSES supports a thermal start (`initial_abundance`).
  g* is unstated, but its effect is about 2% at most. The η_B normalisations differ but are equivalent (paper N^eq = 1 with
  0.96×10⁻²; ULYSSES N^eq = 3/4 with 0.013, so 1.6% apart). Compare η_B, never N_B−L (add one line).
- The near-CP-conserving δ is **not** a problem for choosing the convention: 354.6° and 5.4° are 10.8° apart, against a
  0.5° tolerance, and α₃₁ (123.7° vs 236.3°) separates them too. BENCHMARKS' phrase "the angles … single out one
  convention" is wrong, because the angles are conjugation-invariant; α₂₁ and α₃₁ are what do it. What B1 does *not* test is
  the "sign of η_B tied to δ" logic. The paper notes that leptogenesis works even with δ = 0, so the sign comes from
  high-energy phases. B1 tests the full-matrix CP sign instead, which is a different and useful test.
- **MINOR, pre-tag:** (i) U_e versus U_e* (Y_e is complex symmetric) is not in the CONVENTIONS convention set, yet
  BENCHMARKS says CONVENTIONS fixes it. List the four B1 combinations (U_e/U_e* × conjugation) explicitly, choose by δ,
  α₂₁ and α₃₁, and record them. (ii) Pre-register: if two combinations pass the transcription checks with opposite η_B
  signs, the B1 sign is reported, not gated (the sign is already gated by gate 1 and B3), and the magnitude criterion
  still applies. (iii) M₁ = 4.4×10⁹ GeV is near the μ threshold. Report η_B with decoherence ×0.3 and ×3 as a diagnostic,
  not gated.
- The 0.67–1.5 window is fair.

### B2, 1906.11414 (MSSM, 2RHN): **inputs sound, but the gate criterion must change (F3).**
- **M₂ fixed by the scout:** justified. With b² = m_s M₂/v_u², ε₁α ∝ (M₁/M₂) b² = M₁ m_s/v_u² does not depend on M₂ in
  the hierarchical limit (paper Eqs. 44–47). At M₂ = 10³ M₁, b ≈ 0.067 (perturbative), and the L-conserving term is
  O(10⁻⁶) relative. The 10² vs 10³ check (5%) is the right guard. Arithmetic check: K_τ = 22.366/(0.9615 × 1.58) = 14.72,
  and ε₁μ = −(45/32π) M₁m_s/v_u² ≈ −2.0×10⁻⁶ at the benchmark. The transcription numbers are consistent.
- **Known offsets against our solver**, all in the same direction or uncertain: the A-matrix (diagonal entries 0.65–0.71
  reduce washout, which raises the paper's Y_B); ΔL = 1 scatterings; m*_MSSM = 1.58×10⁻³ sin²β (paper) vs 1.46×10⁻³ sin²β
  (A5 solver, 8% larger K). Together these can bring ours/paper close to the 0.5 edge. Add to that the B3-type factor
  of about 3 from the same group and notation, and an absolute failure says little about our solver. The MSSM text also
  says only "we find" (the SM result, Eq. 39, is explicitly "numerically solving"). Soften "numerically solved" for the MSSM.
- **F3 (SERIOUS).** The current fallback ("if SM is off by the same factor … the gate is judged by the PLAN amendment
  process") is a post-hoc judgement, which pre-registration exists to avoid. *Fix:* pre-register a ratio criterion now.
  The paper's own SM and MSSM results (same equations, scatterings and A-matrix structure; A^SM and A^MSSM diagonals
  0.71/0.66 vs 0.71/0.65) give η_MSSM/η_SM at equal M₁ = 1.176×10¹¹/3.992×10¹⁰ = 2.95, since Y_B ∝ M₁ in both. Gate B2
  on: sign correct, **and** our (A5 MSSM solver)/(ULYSSES 2DME) ratio at a common M₁ within 0.2 in log₁₀ of 2.95. Report
  the absolute 0.5–2 comparison and the washout-factor band beside it, not gated. The ratio cancels any common
  normalisation of the paper and most of the A-matrix and scattering effects. It isolates exactly what the MSSM solver
  adds (g*, sneutrinos, v_u, the (1 + tan²β) scaling, the washout factor). ULYSSES's SM absolute normalisation is
  validated separately by gate 1, B1 and B3, so **the gate stays meaningful**. (Alternatively, keep the absolute
  criterion and make this ratio rule the pre-registered fallback. Either is acceptable; "judged by amendment" is not.)
- Add a note: the K_τ = 14.722 transcription check uses the paper's m* (1.58×10⁻³). Our solver's internal K will be about 8%
  higher, and that is not a transcription failure.

### B3 (1808.01005): unchanged from A5, sound. Its "unconjugated" line is the evidence for F1.

---

## 4. Consistency across the package

- **CONVENTIONS vs BENCHMARKS:** conjugation (F1); B1's U_e/U_e* choice is outside the CONVENTIONS set (above).
- **PLAN gate 4 vs TEAM:** the cross-checker is "given only the paper and CONVENTIONS.md". But agreement is judged on
  the admission outcome, CP status, ordering and minimum M₁, which need PLAN §§2, 5, 6 (CONVENTIONS itself points there).
  Say "the paper, CONVENTIONS.md and PLAN §§2, 5, 6 (rules, no results)". Also place gate 4 in the §10 phase order
  (it can only run after phase 3). MINOR.
- **SCOPE vs PLAN, low predictivity:** SCOPE says such models are "not counted as a test of the framework". PLAN §7 does not
  exclude them from survivors, and lean mode stops them after phase 2, so SUSY low-predictivity models never get
  T_RH,min and can never be mini-split survivors. State both in §7. MINOR.
- **Seeds (pre-tag):** the gate-4 seed does not fix a sample until the population and the draw are defined. Add:
  "population = non-survivor, reproducible cases in CENSUS.md order; n = ⌈0.2N⌉; `rng.choice(N, n, replace=False)`". The
  LHS seed uses "the model's row number", which does not exist until after de-duplication and could change by amendment.
  Use the case's index in CENSUS.md instead. MINOR, pre-tag.
- README and GROUPS stale (m14). The PLAN §1 question still reads "for supersymmetric models, each gravitino
  category"; append "(two-heavy-neutrino models only in v1)". MINOR.
- Gate-2 wording in PLAN §8 matches BENCHMARKS (B1, B2, B3). §6 scan and mass ranges are consistent with both benchmarks.

---

## 5. Verdict

**NOT READY TO FREEZE.** Fix before tagging:
1. **F1** CONVENTIONS: define U_PMNS by m = U d Uᵀ (as `a5_lepto.angles`). Conjugation is the admission choice only, with
   no second conjugation.
2. **F2** CONVENTIONS: correct the Takagi rule (Y_mass = Y W* for M = W D Wᵀ in the paper's own seesaw formula), with the
   m_ν rebuild check.
3. **F3** BENCHMARKS B2: replace "judged by amendment" with the pre-registered MSSM/SM ratio criterion (2.95, ±0.2 dex),
   as the gate or as the fixed fallback.
4. **F4** PLAN gate 1: pin the reference values to named A5 output files and the commit, with the criterion defined against them.

Also before the tag (MINOR): the seed population and draw; LHS index by CENSUS order; B1's U_e/U_e* set and sign
handling; IO state labelling; the iY note; SM-proxy vev. The remaining MINOR items may enter the tag as stated
limitations. B1 and B3 are sound gates as written. B2 is a sound gate once F3 is made.
