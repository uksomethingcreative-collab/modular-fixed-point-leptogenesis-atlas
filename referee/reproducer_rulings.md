# Referee rulings on the reproducers' open questions (22 December 2026)

Independent referee. Rules applied: `docs/PLAN.md` v1.0 with amendments A1–A4, `docs/SCOPE.md`, `pipeline/CONVENTIONS.md`.
Read: those files, `models/GROUPS.md`, `models/reproducers/BRIEF.md`, every reproducer report (including the coordinator's
G4 ruling), and `pipeline/atlas/{model,conventions,dedup,a5,a5_new,g1,g8_no,g8_io}.py`, plus A5's `code/a5_lepto.py`
(commit used by gate 1). No `gate*/` file or leptogenesis number was read. *Results seen when written:* admission,
pre-screen and Ŷ results of every group; no leptogenesis result.

Each item is marked **(R)** a reading of the plan's existing words, applied to every case it touches; **(A)** needs a
dated amendment signed by Josh; **(P)** pipeline or convention behaviour.

## (R) Readings

**R1. Tolerance (a) is ±½ unit of the last quoted digit, with all inputs varied together.** "Varied within its last
quoted digit" is the set of values that print as the quoted number, which is ±½ unit. ±1 unit goes beyond that set.
"Every input is varied" means joint variation: take the maximum change over the corners of the input box, or use a
constrained optimiser where the response is not monotone. G1's per-input sum is an approximation; recompute it wherever
it decides a case. Rounding of the *output* (the printed observable) is not in (a) or (b), so as written it does not
count (see A2). Consequences: 1910.03460 B fails (δ 0.73° against 0.50°), and so does 1906.02208 (δ 0.538° against
0.50°). G8a N5, N7, N10, N13, N18 and N21 fail on δ.

**R2. The admission observables are the closed list in Section 2:** sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ, masses or mass ratios,
and m_ββ where given. "m_ββ where given" shows that optional observables were considered, and Majorana phases were not
listed. Majorana phases and χ² are recorded but do not decide admission. A 1% tolerance applies to masses, mass ratios,
m_ββ and Σ. Consequences: G8a N9 and N20 (whose only misses are on β) pass. The unmatched α₂₁ in 2111.05674 is a flag,
not a failure.

**R3. Misprinted inputs are never corrected.** Section 2 says "Nothing outside this set may be tried." Changing a
printed input, sign or fixed point is outside the set, so the case is **Not reproducible**, and the diagnosis is
recorded. This applies to 2401.17810 A, B and C (g′ sign; agrees with the coordinator), G5 A4_2RHN (m_a), G5 A4_3RHN
(U_e = 1, which changes the stated stabiliser), G5 S4_W6 and S4_3RHN, and the no-SK fit of 2211.00654 CSD(1−√6) (m_b).
For self-inconsistent quoted *outputs*, see A3.

**R4. Several printed fits of one case.** The benchmark is "the paper's *admitted* best-fit point". If a paper prints
several fits of one solution branch (with or without SK, or different data releases), the benchmark is the one the
paper designates, provided it is admitted. Otherwise it is the admitted fit with the lowest χ². The row is flagged if the
designated fit fails. Distinct branches (NO versus IO, or separately presented local minima) are separate cases, and so
separate rows, because Section 4 says "several distinct fits give several rows". Consequences:
- 2211.00654 CSD(1−√6) is admitted on its with-SK fit (flagged).
- 2304.05958 gives one row.
- 2107.04042 NO and IO give 2 rows.
- 2111.05674 is admitted on IH; NH is Not reproducible. The NH row in the census is replaced.
- 2312.09010: the natural fit is admitted; the unrestricted fit is Not reproducible.
- The local minima of 2103.16311 are Not reproducible, because U_ℓ is not printed.

**R5. Benchmark inside the input-rounding box (G8b question 2; also G11).** The printed inputs are known only to their
printed digits, and rule (a) already accepts this. Any point in the ±½-digit box is therefore "the paper's best fit".
Where the printed point does not reproduce the paper's own predictions, the benchmark is the box point that minimises
the largest deviation/tolerance over the R2 observables. This is defined mechanically and never chosen with reference to
leptogenesis. The Δχ² > 9 re-fit rule then applies as written. Accepted for G8b `BENCH` and for 2111.05674 IH.

**R6. No case is admitted without quoted observables.** 2309.15901 CSD(1+√6) quotes no observable and does not print m_a,
so nothing can be checked and its matrices cannot be rebuilt from the paper. It is **Not reproducible**, like its
CSD(1−√6) partner.

**R7. "Admitted at structure level" is not a PLAN outcome.** 2511.16348 Model B gives ranges only, so it is
region-validated (SCOPE). It must reproduce Figs. 3–4, as G2 did for Model C. Until it does, it is pending. Its status
is zero at tree level either way. 2212.10666 does not reproduce its ranges (5× narrower, no IO), so it is **Not
reproducible**.

**R8. Cusps are out of scope.** SCOPE allows images of a fixed point only "strictly inside the upper half-plane (cusps such
as τ = ±1 do not count)". Real-axis images of i∞ are cusps; i∞ itself is listed and is allowed. G5 S4_C (τ_e = −1) and G6
S4′ C and D (τ_sol = 2 or 0) are **excluded** and recorded in the census. No amendment is recommended: the exclusion was
a deliberate referee decision, and the modular forms there need the dropped automorphy factor, which is singular at a
cusp.

**R9. De-duplication.**
- Merging requires the same **structure** first (same modular group, fixed points, representations and weights in the
  neutrino sector), then Ŷ invariants within 1% using the corrected `dedup.py`.
- Different structures are never merged, whatever their Ŷ. Example: G8a N8 (Δ(96)) and 2312.09010 natural (S4) are
  separate rows, noted as "same Ŷ".
- Fits that differ by 1–4% are separate rows, grouped together.
- Mirror pairs (μ↔τ swap plus conjugation) are never merged, because Section 4 allows neither row permutation nor
  conjugation. They are named as pairs. A mirror pair does not replace Section 9's conjugate rerun.
- G2 has 3 rows in one structure: two of its cases have no paper point, so there is no positive Ŷ match to merge on.
- With 1910.03460 B not admitted, no merged class mixes GUT-scale and low-scale members. If one ever arises, the plan
  is silent and an amendment would be needed.

**R10. Ratio classes.**
- The test in Section 4 governs, not the parenthetical example. 1812.05620's ratio is absorbed by rescaling a column, so
  it is **free**; the natural point (~10⁻³) is reported as a label.
- In 1906.02208 the N_A/N_B coupling ratio is a model parameter that oscillations do not fix and that no pure mass-basis
  column rescaling can absorb. It is **natural-range**.
- Uniform natural range for an unstated O(1) coefficient ratio: [0.1, 10], as G1 used for 2103.16311.

**R11. Low-predictivity count.** Count every real parameter the fit varies that affects m_ν or U_PMNS, minus the
non-neutrino observables it is also fitted to. On this count 2103.16311 is low-predictivity.

**R12. Diagonal M_R.** Follow the paper's own model as fitted: diagonal M_R in G8b I1–I5, and the off-diagonal term
dropped in 2103.16311. Label it "diagonal by assumption".

**R13. 2111.05674.**
- The decoupled dark-matter state, which has a zero Dirac column, is not a seesaw state. The model runs as 2RHN (2DME),
  and "M₁" means the lightest active heavy state.
- Z′/B−L washout is not modelled. It is labelled as such, and the row stays "indicative" in lean mode.

## (A) Items needing Josh

**A-conj (recommend APPROVE).** Proposed CONVENTIONS text: "Whenever U_ℓ is complex, U_ℓ and U_ℓ* are both in the
convention set. Equivalently, overall conjugation may be applied before or after B. The order of operations is as in
a5_lepto.basis(): m → (B m Bᵀ)^(*)."

Why an amendment is needed: see P1. Under the current set, the following are Not reproducible:
- G1 2103.16311;
- G8a N1–N8 and N12–N15;
- G8b I1–I11.

Reasons to approve:
- It is the same ambiguity, between the paper's U_ℓ and ours (U versus U*), that CONVENTIONS already accepts for complex
  symmetric M_ℓ.
- Uniqueness is still enforced.
- In the Δ(96) cases the passing element is the paper's own printed U_PMNS formula.

Every model is re-admitted. I checked A5 I–IX: every new element fails by at least 34× the tolerance, so they stay
uniquely admitted and gate 1 is untouched. 2111.05674 must be re-checked with U_ℓ*. G8a N7 has two passing elements
with the same Ŷ; it is Admitted once their verdicts are confirmed equal.

**A-tol (recommend APPROVE, the weakest of the three).** Add (c): half a unit of the observable's last printed digit.
New tolerance = max((a) + (c), (b)). This is the honest combination of the two rounding sources: input rounding, which
the plan already accepts, and output rounding. It rescues:
- 1906.02208 (0.538° against 0.876°);
- G8a N5, N7, N10, N13, N18 and N21.

It does not rescue 1910.03460 B (0.73° against 0.50°).

**A-incons (recommend APPROVE, narrowly).** A quoted observable is dropped from the test only if the paper's *own other
printed numbers* contradict it through a model-independent relation (for example m_ββ = |Σ U_ei² m_i| using the
paper's angles, phases and masses) by more than the tolerance. The case is labelled "paper inconsistency". Inputs are
never changed. It applies to:
- G8b's IO m_ee column, all 14 cases (13 are below the IO lower bound, and I12 is 3.5% off);
- 1812.05620 fit 1, whose m_ee is impossible with the paper's own α₂₃ = 180°.

## (P) Pipeline

**P1. Conjugation order.** CONVENTIONS' words do not fix the order of conjugation and B. Its reference implementation,
`a5_lepto.basis()`, rotates and then conjugates, and so does `TwoRHNModel`. That is the CONVENTIONS order.

The premise that "A5 I–XIV have U_ℓ = 1" is false. I–IX have complex U_ℓ (`a5.py`), and they pass **only** in the
rotate-then-conjugate order. G8b's literal reading, conjugate first, would therefore fail the gate-1 cases.

`D96Model`, and the U_ℓ → U_ℓ* encodings in `g1.py` and `g8_no.py`, are in fact the U_ℓ* element. That element is
admissible only under A-conj.

**P2. De-duplication.** Use the corrected `dedup.same_fit`, with a floor for each family of invariants, which is what
"10⁻³ of the largest" means. Discard the earlier class assignments and rerun de-duplication across the whole atlas.

**P3. G2 region validation.** Redo it with the published NuFIT 4.0 and 6.0 tables, not values typed from memory, before
the result is final.

**P4. Takagi fix.** Record the `takagi` fix and add a gate-3 unit test for the degenerate case.

## Resulting admitted rows

| Group | Now (R only) | If A-conj, A-tol, A-incons are all approved |
|---|---|---|
| G1 | 6: 2211 (+), 2211 (−) flagged, 2304, 2312 natural, 2601 A, 2601 B | 7 (+2103.16311) |
| G2 | 3 (all zero at tree level; 2 region rows provisional, P3) | 3 |
| G3 | 0 | 1 |
| G4 | 2 (2107 NO and IO; zero at tree level) | 2 |
| G5 | 1 (S4_A) | 1 |
| G6 | 0 (cusps) | 0 |
| G7 | 14 | 14 |
| G8a | 6 (N9, N11, N16, N17, N19, N20) | 21 (A-conj alone gives 15; A-tol alone gives 9) |
| G8b | 0 | 14 (A-incons alone gives 3: I12–I14) |
| G9 | 0 (Model B pending R7) | 1 (+ Model B) |
| G10 | 0 | 0 |
| G11 | 1 (IH; indicative) | 1 |
| **Total** | **33** | **65** |
