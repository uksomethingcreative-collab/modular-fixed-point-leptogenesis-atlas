# Referee report, round 3: docs/PLAN.md v0.3

Referee: independent third-round referee (AI agent), 22 December 2026. I read `referee/plan_v0.2_round2.md`, then
`docs/PLAN.md` (v0.3). I also read `docs/SCOPE.md`, `models/GROUPS.md`, `models/CENSUS.md`, `README.md`, `pipeline/`
(empty) and the A5 note (`/home/claude/a5new/docs/note.md`, Sections 5, 5.1 and 5.2). No physics was computed. The
only arithmetic is a consistency check of the gravitino threshold against the A5 note's own Section 5.2 tables.

Severity: **FATAL** = would invalidate results; **SERIOUS** = must fix before freezing; **MINOR** = fix at freezing,
not blocking.

The owner's two decisions are taken as given: (1) SUSY 3RHN models are run in the SM as a labelled "SM proxy" with
no gravitino verdict; (2) no radiative or resonant correction for models that are zero at tree level. I check only
that they are implemented soundly and that their consequences are stated.

**Verdict: NOT READY TO FREEZE, but close.** There is no FATAL issue. Four SERIOUS items remain (S1–S4). Each is a
one-paragraph text fix, and none needs new physics or a redesign. Once they are fixed, the lead can check the diff
against this list and freeze. Another full referee round is not needed.

---

## 1. Status of N1–N10

| # | Status | What is missing |
|---|---|---|
| N1 zero criterion | **PARTLY** | The physics error is fixed: "Y†Y real" now gives "flavoured only", and gate 3 has both tests. Three gaps remain. (i) "The heavy states are exactly degenerate" does not separate full degeneracy from a degenerate *pair* among three states. With a pair, only the pair's mutual terms vanish, and the third state can still have ε ≠ 0. (ii) In a degenerate subspace the heavy basis is arbitrary, so the invariants must not be evaluated there. Degeneracy has to be tested first. (iii) There is no numerical zero threshold (round 2 suggested 10⁻¹² relative to the Davidson–Ibarra scale). See also m-a below on the off-diagonal ε_αβ. |
| N2 SUSY solver | **PARTLY** | (a) Fixed: §6 now names `susy_dme/mssm_dme.py`. (b) Settled by the owner's decision (SM proxy). (c) The A5 MSSM regression is in gate 1, and the 3-state gates are correctly dropped. (d) The SUSY labels are defined: Boltzmann uses the patched 2BE2F/2BE3F (2 states only), and scatterings are "not available". **Missing:** the consequences of the SM proxy for survivor status, counts and claims (S2). |
| N3 radiative | **RESOLVED by decision** | §5 says no correction and that "such a model would need one". Missing: the consequences (S2), item (e) (record 2212.10666 as zero for two reasons, degeneracy and real couplings), and the §7 "resonant only" label, which still needs an unspecified resonant solver (m-f). |
| N4 fit cut | **PARTLY** | The cut is now dof-free (sound; see §2). The χ² form is given and the JUNO-in-NuFIT check is recorded. **Missing:** the run point "benchmark" is never defined (S1). The IO offset must be added once, not five times (m-c). "With or without SK atmospheric" is not stated. For "paper-fit" models it is not said which numbers the fit and JUNO cuts use (m-d). The 2D (θ₂₃, δ) table was replaced by a sum of 1D profiles, which is acceptable if stated as an approximation. |
| N5 label rule | **PARTLY** | The "near threshold does not count" fix is right. But the rule and the run spec do not match. The verdict changes if "success disappears over the whole scanned range" or "the working ordering changes", but the systematics are run only "along M₁ at the benchmark's ordering and ratio", so neither condition can be observed. Also, a shift of 0.3 dex cannot be resolved on a 0.25-dex coarse grid without re-bisection (m-e). |
| N6 success rule | **PARTLY** | Sub-items (a) (window) and part of (c)/(d) (neighbour along "any scanned direction", M₁ when no ratio is free) are in. **Ambiguous:** what "success at a grid point" means in the (M₁, ratio) grid (S4). Not adopted: no sign change within the M₁ bracket, the fixed/natural-range/free record, the ±0.1 dex fragility check, and the "windows < 0.25 dex fail by design" sentence (m-g). |
| N7 gravitino | **PARTLY** | The pass rule and the threshold are right (§2). Missing: why the 0.1–10 TeV category was dropped, the tan β = 2 evaluation or mismatch flag, the gap between the category edges, and the numerical label thresholds (m-h). |
| N8 budget order | **PARTLY** | Breadth-first phases and a group order are a good replacement. But "later phases are cut, never earlier ones" does not say what happens if phase 2 itself overruns. G8 is still last and would silently become "not run". There is no seeded subset and no 0.5-dex fallback (m-i). |
| N9 de-duplication | **PARTLY** | Using Ŷ is the right idea, and the counting unit (rows, structures and papers all reported) is acceptable. But the claim that the light fit fixes Ŷ independently of the scan is not true in general (S3). The invariant list leaves out the L-conserving invariant and has no absolute tolerance for texture zeros (m-b). |
| N10 fit-region points | **RESOLVED** | The 20 points are defined. Minor: say over what domain the 16 Latin-hypercube points are drawn and how points outside Δχ² ≤ 9 are handled (for example: LHS in the bounding box of the region, keep the first 16 inside it, seeded). |

---

## 2. Checks of the specific new rules

**CP pre-screen (§5).** The invariants are correct. In the heavy-mass basis the diagonal flavoured asymmetry ε_αi has
exactly two structures, Im[Y*_αi Y_αj (Y†Y)_ij] (L-violating) and Im[Y*_αi Y_αj (Y†Y)_ji] (L-conserving). Both are
listed, and the same two structures appear in the MSSM with different loop functions. Under the plan's sufficient
conditions (Y†Y ∝ 1, full exact degeneracy) every source term vanishes, including the off-diagonal ones. So G2/G4 (Dirac ∝ permutation)
are correctly zero: Y†Y ∝ 1 is invariant under any unitary rotation of the heavy or charged-lepton basis.

The test is not fully sufficient for the stated primary treatment, which is density-matrix equations. The DME source is the full matrix ε^(i)_αβ, and its
off-diagonal entries are not fixed by the diagonal invariants. A model whose diagonal invariants vanish *by accident*
(not through Y†Y ∝ 1) could still source an asymmetry through flavour coherence. This is rare, and the fix is cheap (m-a).
The degenerate-pair and threshold gaps are under N1.

**Ŷ = Y·diag(M)^(−1/2) de-duplication (§4).** The seesaw gives m_ν = −v_u² Ŷ Ŷᵀ. So the light fit fixes Ŷ Ŷᵀ, not
Ŷ. Ŷ is fixed only up to a complex orthogonal matrix (Casas–Ibarra). Ŷ is independent of the scanned masses only
when each scanned heavy mass can be absorbed by a coupling of the model that multiplies just that heavy state's
column in the mass basis. That is the "rescaling rule" Y_i = √(m̃_i M_i)… of round-2 m5, which v0.3 does not write down. It holds:
- for LS/CSD-type 2RHN models with diagonal M_R and one coupling per column (A5, G1, G7, most of G8, the
  1910.03460 cases with τ_dec);
- for any model where only the overall heavy scale is scanned (Y and M scale together).

It fails when M_R is non-diagonal and the scanned ratio changes the Takagi rotation, when one coupling feeds two columns,
when a weighton ties M_R to other entries (2103.16311), and when RH-sector parameters are not fixed by oscillations
(1812.05620). There, scanning "Ŷ fixed, M free" builds matrices the model cannot produce (S3). The invariants are
correctly scale-free: Im[Y*Y(Y†Y)_ij] = M_i M_j · Im[Ŷ*Ŷ(Ŷ†Ŷ)_ij]. For SUSY, define Ŷ with v_u included (v_u Y M^(−1/2)) so it does not depend on tan β.

**Dof-free fit cut (§3).** Sound and operational: every one of the five observables must lie within its NuFIT 6.1 3σ range
(ordering-specific) at the model's own best fit. It is deliberately lenient. A model with all five pulls near 3σ
passes with χ² ≈ 40. State this, keep the χ² column, and define the "low-predictivity" flag numerically, since §10
uses it and it is never defined (m-c).

**Mini-split threshold 1.4×10¹⁰ GeV.** Consistent with A5 §5.2. Scaling each case's lowest T_RH by its m_LSP,max/100 GeV
at c = 3.2 gives:

| Case | T_RH,min × m_LSP,max/100 GeV |
|---|---|
| VIII | 1.1×10¹⁰ × 1.25 = 1.38×10¹⁰ |
| V | 1.15 × 1.19 = 1.37×10¹⁰ |
| VII | 1.5 × 0.92 = 1.38×10¹⁰ |
| VI | 2.0 × 0.70 = 1.40×10¹⁰ |
| II | 4.4 × 0.31 = 1.36×10¹⁰ |

So the threshold is 1.36–1.40×10¹⁰ GeV, and the rule reproduces A5's conclusion: VIII and V pass, VII fails at c = 3.2.
The same tables give ≈ 1.9×10¹⁰ GeV (c = 2.3) and ≈ 1.0×10¹⁰ GeV (c = 4.5) for the labels. Write those numbers into the
plan. Because a case can sit within 2% of the edge (VIII at 1.38), freeze the threshold as the formula, or to three
figures (1.37×10¹⁰), not as a rounded "1.4". Do not use A5 §5.1's "about 2×10¹⁰" (the older Antusch et al. coefficient). The plan correctly does not.
Also state that T_RH,min is minimised over M₁, ratio and ordering.

**Label rule (§7).** See N5. Fix: for each systematic, re-bisect the minimum M₁ (to 0.05 dex) at the benchmark's ordering
and ratio, starting from the primary bracket. "Changes the verdict" then means: the sign flips, there is no success up to the cap, or the
minimum moves by > 0.3 dex. Drop "over the whole scanned range" and "working ordering changes", or run the
systematic over the full grid. Note that A5's washout systematic alone moved M₁ by up to ×2.7 (0.43 dex), so
expect "washout-dependent" on many SUSY rows. That is acceptable and informative, but the write-up should expect it.

**Neighbour-based success rule (§6).** See S4. The "two neighbouring grid points" idea is sound. In a fixed-ratio model
the neighbour is along M₁. There, success at one M₁ grid point almost always implies success at the next one up (η_B grows
with M₁ within a regime), so the test is nearly automatic. That is acceptable, since the ratio is a model prediction,
but say so.

**Phase/budget rule (§10).** The order is sound. Gaps:
- Phase 2 (the coarse grid, about 80% of the per-model cost) has no fallback if it overruns.
- The SUSY gravitino verdict needs phase 3, so a budget cut there removes the mini-split verdict. Such a model must
  read "succeeds; mini-split not assessed (budget)", not be dropped from the counts.
- Gate 4 (the cross-check of survivors) can only run after phase 3. "Each gate must pass before the next step"
  should say that for gate 4.

---

## 3. New issues

### FATAL
None.

### SERIOUS

**S1. "Benchmark" is undefined, and survival is decided there.** §7 ("succeeds … at its benchmark"), §7 labels and §10 phase 2
all use it. §3 says the best fit is "our own re-minimisation", but SCOPE line 18 says "the paper's benchmark". The
two can differ (the papers fit older NuFIT versions, and the atlas drops θ₁₂).
*Fix:* state it. The suggested rule is round-2 N4(c): the paper's admitted point, unless it is Δχ² > 9 from our NuFIT 6.1 minimum.
In that case use our minimum and flag it. For "paper-fit" models, the paper's point. Also define "the benchmark's
ordering and ratio" as the ordering and ratio at which the benchmark's minimum M₁ is attained.

**S2. The consequences of the two owner decisions are not stated.** Counted from CENSUS/GROUPS, there are **11 supersymmetric 3RHN
cases**: G2 (3), G4 (4), G9 Model B (1), G10 (1), and the two 1910.03460 3RHN examples in G5. Nine are expected to be zero at tree level
(decision 2). The other two, plus any G2/G4 case that the pre-screen finds non-zero, become SM proxies (decision 1). The plan must say:
- (a) **Survivor status.** §7 requires a SUSY survivor to "pass that category", and SM-proxy rows have no verdict. State plainly:
  SM-proxy rows are **never counted as survivors in any gravitino category**, including "split", where the verdict
  "equals the leptogenesis verdict". They get a separate "SM proxy: η_B sufficient / not" column and a separate count.
  The tan β-dependent and washout-dependent labels are "n/a". Use v (not v_u) for the Yukawa normalisation and
  perturbativity, and record that choice.
- (b) **What the atlas must not claim.** In v1 no SUSY 3RHN model can be a survivor, so the atlas's SUSY survivor set is
  2RHN only. It must not say, or imply in a count or pattern, that 3RHN fixed-point models fail or work. Zero-at-tree-level models are
  "not assessed beyond tree level", not failures. They are excluded from any denominator. Exact degeneracy is the
  textbook setting for resonant leptogenesis (for example Wang–Zhou 1910.09473 for a modular S4 minimal seesaw), so
  "zero" would mislead. This affects 2212.10666 most of all.
- (c) Put these counts (11 cases; expected 9 zero and 2 proxy, to be updated after the pre-screen) in §1 or §5, and add
  "SM proxy" and "not assessed (zero at tree level)" to the output-table columns. Answer the §1 question ("each gravitino
  category") explicitly as "for 2RHN models".

**S3. The scan and the de-duplication rest on a statement that is not generally true** (§2 above). *Fix:* add the rescaling rule
(Y = Ŷ·diag(M)^(1/2), with Ŷ fixed by the fit). Add the criterion that a heavy-mass ratio is **free** only if the model's own couplings
can absorb it by a pure column rescaling in the mass basis. Otherwise it is fixed by the fit, or it is a fit parameter, and Ŷ must
be recomputed per point. Each reproducer records each ratio as fixed / natural-range / free (round-2 N6(d), m5). For
1812.05620's RH-sector parameters and 2103.16311's weighton, scan the stated or natural range, label it, and do not treat them as
free. In §4, define Ŷ as v_u Y M^(−1/2), and compare Ŷ classes only after this classification.

**S4. The success rule does not say what "success at a grid point" means.** A grid point is (M₁, ratio) or (M₁, r₁, r₂).
*Fix:* "a ratio point succeeds if η_B ≥ 6.1×10⁻¹⁰ with the correct sign at some M₁ grid value ≤ the cap with all
|Y_ij| ≤ 1, and the M₁ bracket used for bisection contains no sign change; two ratio points that are one step apart and on the
same side of every excluded window, both succeeding, give success. With no free ratio, two consecutive M₁ grid values must
both succeed." Add: "windows narrower than one grid step fail by design."

### MINOR

- **m-a** (§5) Compute the full ε^(i)_αβ matrix (both terms, every α and β, every i, in the heavy-mass basis after the degeneracy
  test). "Zero at tree level" requires every element below 10⁻¹² of the Davidson–Ibarra value. For a degenerate pair in 3RHN,
  set the pair's mutual terms to zero and evaluate the rest. Evaluate the pre-screen at the benchmark and at the fit-region extremal points. A
  "structural zero" must vanish at all of them.
- **m-b** (§4) Add Im[Ŷ*_αi Ŷ_αj (Ŷ†Ŷ)_ji] and |(Ŷ†Ŷ)_ij| to the invariant set. Use the tolerance "1% relative or 10⁻³ of the largest" so that
  texture zeros compare cleanly. Note that heavy states can be re-signed but not freely rephased.
- **m-c** (§3) In the IO χ², take the NuFIT IO–NO offset out of each 1D profile and add it once. State SK-atm in or out. Report χ²
  next to the dof-free cut. Define "low-predictivity" numerically (for example k ≥ 5).
- **m-d** (§2/§3) For "paper-fit" models, the fit and JUNO cuts use the paper's quoted low-scale predictions (one point, no
  interval). The scan holds the paper's high-scale Ŷ fixed. Also state that no model's Y is run from its fit scale to M_i in v1.
- **m-e** (§7) Systematics: re-bisect, as in §2 above. Tan β variants: use 2 and 30, because several papers use 5 (round-2 m3). Restore or explicitly drop the
  decoherence ×0.3/×3 systematic, and define "Boltzmann where valid" (round-2 m6).
- **m-f** (§7) "Resonant only" needs a resonant solver that the plan does not specify. Either specify it (ULYSSES 2RES/3RES, SM only,
  the named regulator, "not available" for MSSM, with a gate test) or drop the label in v1, in line with decision 2.
- **m-g** (§6) Bisection bracket = the last failing and first succeeding coarse M₁. Refine the ratio near any sign change. Use the ±0.1 dex fragility label for fixed
  ratios (optional).
- **m-h** (§6) Say that the 0.1–10 TeV gravitino category is dropped because it is failed by construction: the scan
  floor is 10⁸ GeV, far above T_RH ≲ 10⁶ GeV. Define mini-split physically (the gravitino decays before BBN, but LSP annihilation does not
  erase the abundance) and note that A5's edges (0.5–2 PeV for a higgsino) are factor-2 estimates. Either cover the 1–2 PeV gap or
  say that it is ambiguous. Compute T_RH,min also at tan β = 2 as a mini-split label: A5 found ≈ 30% shifts, which is
  enough to cross the threshold at VIII's 2% margin. Instant reheating makes T_RH,min an upper estimate. Say so.
- **m-i** (§10) Give phase 2 its own budget share. If it is projected to overrun after G7–G11, run G8 at 0.5 dex, then a seeded random G8 subset,
  then "not run (budget)".
- **m-j** (§3) The JUNO pass wording is still "the minimum or maximum … lies within 3σ". Change it to "the interval [min, max] overlaps the
  3σ band" (round-2 m1).
- **m-k** (§9) The conjugate model's η_B is −η_B of the original at every point, so its ordering can be read from the existing runs
  without new computing. Use that, with one rerun as a check. Restrict P1 to structures with the same named states (round-2 m10).
- **m-l** Round-2 minors not yet addressed:
  - m7: Y ↔ Yᵀ in the convention set; a minimum-observable rule for 1812.05620, 1908.02770 and 2309.15901.
  - m11: Σm_ν column; label 2111.05674 "indicative".
  - m13: `pipeline/CONVENTIONS.md`, `BENCHMARKS.md` and the cross-check seed must exist inside the tag. `pipeline/` is currently empty.
  - m14: README still says "PLAN.md (not written yet)". GROUPS.md still cites "PLAN Section 3" and the superseded criterion.
- **m-m** The success threshold 6.1×10⁻¹⁰ and the T_RH target 6.12×10⁻¹⁰ should be one stated value, with its citation (Planck 2018).
  The freezing line should say "after the round-3 check".

---

## 4. Verdict

**NOT READY TO FREEZE.** Fix S1 (define the benchmark), S2 (state the consequences of the two decisions:
SM-proxy and zero-at-tree-level rows are never survivors, the 11 affected SUSY 3RHN cases, and the claims the
atlas must not make), S3 (the rescaling rule and the "free ratio" criterion behind Ŷ), and S4 (the exact meaning of
grid-point success). These are text changes of a paragraph each. After that, the plan can be frozen with the
MINOR items (m-a to m-m) fixed at the same time. m-a, m-f, m-h (the three-figure threshold and the tan β = 2 label) and m-j touch
classification or cuts, so do them before tagging. The others may go into the tag as stated limitations. No further
full referee round is needed. The lead can check the diff against this list.
