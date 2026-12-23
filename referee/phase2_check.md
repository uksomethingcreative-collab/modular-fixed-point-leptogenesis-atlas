# Phase 2 referee check (coarse grid at the benchmark)

Referee: independent subagent, 23 December 2026. Scope: `results/phase2/` (SUMMARY.md, R*.json, PLAN_RUN.md) and
`pipeline/phase2/`, against `docs/PLAN.md` Sections 4, 6, 7 and 10 and amendments A1–A9, `pipeline/CONVENTIONS.md`,
`models/REGISTRY.md` and `models/fit.json`. Scratch scripts: `/tmp/p2ref/` (yhat_check.py, rules.py, recompute.py).
Nothing in the repository was edited apart from this file.

*Results seen when written:* all phase-2 results.

## 1. Rulings on the runner's choices (R = follows from the plan's words; A = needs Josh)

**(a) "No sign change inside the bracket" — R, and the runner's rule is the strict reading in practice.**
Section 6 says a ratio point succeeds only if "the M₁ bracket used for bisection contains no sign change", and
defines that bracket as "the last failing and first succeeding coarse M₁ value". Strictly, the bracket is the
lowest onset, and if η_B one step below is negative the ratio point fails. The runner allows a fall-back to a higher
clean onset. I re-derived every row's verdict from the stored η values under three rules: the runner's, strict
(lowest onset only) and "ignore sign changes". **Runner = strict in all 60 rows. The fall-back was never used: not
one ratio point anywhere was saved by a higher clean onset.** The rule only makes ratio points fail. The "48 rows
affected" are flags on failing ratio points, nearly all in the non-working ordering at M₁ ≈ 10^12.5–10^14.5. If sign
changes were ignored, about 35 rows would gain a second ordering at 10^12.5–10^14.5. No row's overall success and no
row minimum would change, apart from R47's second ordering (12.75 → 12.5). Keep the runner's rule. Recommend
re-labelling it in the write-up as "lowest onset; ratio point fails if η_B one step below is negative", since that
is what it does.

**(b) Refinement midpoints and the ordering verdict — R: the merged (refined) grid decides; report the coarse-only
verdict as a label.** Section 6 refines the ratio grid "once by a factor of 2" near sign changes and then asks for
"two ratio points one step apart". On a refined stretch, one step is 0.125. So R47, R52, R61, R62 and R64 succeed in
the ordering concerned, and R46 fails in M_sol < M_atm. Points to know:
- R46's flip happens because the midpoint −0.375 fails *only* through rule (a). Its η_B at 10^12.75 is +2.9×10⁻⁹,
  the same M₁ at which its neighbours succeed, but η_B at 10^12.5 is −1.17×10⁻⁹. So this is the intended
  fragility test, not noise.
- No row's overall success depends on (b): each affected row succeeds in its other ordering on the coarse grid.
- **One row minimum does depend on it: R61, 10^12.0 (merged, M_atm < M_sol, pair 1.125/1.25) against 10^12.5
  (coarse only).** Report both.

**(c) Upper-edge successes (R53, R58, R59a/b, R61) — R: these are not edge minima.** In every flagged ordering, the
same first-success M₁ is also reached at interior ratio points, where it is not the top perturbative value: R53 at
log ratio 2.0–2.75; R58 and R59a at 0.5, 0.75 and 1.75–2.5; R59b at 1.75–2.5; R61 at −2.25 to −0.5. So the minimum
is a value, not "at upper edge" (Section 6). Keep the flag on the individual ratio points only.

**(d) Minima at ratio-grid edges — R.** The ratio range 10⁻³–10³ and the excluded window are part of the
pre-registered question. Section 6's "≤ 10⁸ / at upper edge" wording is about the M₁ edges. So report the value as
"minimum within the scanned range, reached at log ratio −3 (or ±0.25, next to the excluded window)". The −3 minima
are never there alone: the same M₁ holds at interior ratios. Only four orderings have their minimum solely at
±0.25: R19, R33, R40 (M_atm < M_sol) and R64 (M_a < M_s). Each is exactly one step (0.25) below the next ratio
point. Dropping every |log ratio| ≤ 0.375 point changes no row's success. It moves the row minimum only for R33
(10^10.75 → 10^11.0), and it removes R47's M_atm < M_sol ordering. Not an artefact: x = 1.78 is far from
resonance, and there the MSSM loop function is only about 1.26 times its hierarchical value. A "next to window" note
in the table is enough.

**(e) Perturbativity on Y/sin β — R.** Section 4 defines Ŷ with v = v_u for supersymmetric models, so the model's
own Yukawa is m_D/v_u = Y_SM/sin β. This is the stricter choice: 0.5% at tan β = 10, 2% at tan β = 5. The
upper-edge points would survive the looser one.

Nothing in (a)–(e) needs Josh. Optional for him: whether R61's row minimum, which depends on the midpoint grid,
needs a sentence in the write-up.

## 2. Independent recomputation

My own driver (`/tmp/p2ref/recompute.py`) reads Ŷ directly from `fit.json` (registry for paper-fit rows), builds
Y = Ŷ diag(M)^{1/2}/174 with my own ordering logic, checks v²YM⁻¹Yᵀ = ŶŶᵀ (≤ 7×10⁻¹⁶), applies |Y|/sin β ≤ 1, and
calls `mssm_dme.solve` directly. It does not use the runner or `run.py`. It covered **38 points in 7 rows**: R01,
R25, R31, R46, R53, R64 and R18 (A5 IV). These include both ends of each reported minimum bracket, the
sign-change brackets (R25 +0.25, R31 +0.25, R46 −0.375, R53 +1.0, R18 +0.25), R46's coarse and midpoint points,
R64's midpoint pair, and R53's top perturbative point and first excluded point. **All 38 agree to every printed
digit: sign, value and |Y|max. The excluded point (|Y|/sin β = 1.189) is excluded in both.** I also re-derived
every success, bracket and ordering verdict in all 60 rows from the stored η values with my own code. It matches the
JSONs in all rows.

**Benchmark Ŷ.** For all 58 rows with a fit.json benchmark, Ŷ rebuilt from the benchmark parameters with
`rowmodels.build` equals the stored Ŷ exactly. For paper-point rows the stored Ŷ equals the registry's exactly. δ
computed from ŶŶᵀ with my own PMNS code equals the benchmark δ. For re-fitted rows it stays on the same side of 180°
as the paper's δ (for example R11 290 → 280°, R61 205 → 215°), so the admitted conjugation fixes the sign as
CONVENTIONS requires. This recomputation checks the driver, the Yukawas and the rules, not the solver physics. That
rests on gates 1 and 2.

## 3. Plausibility

**A5 rows against A5 v1.9.1 Table 3b (tan β = 10).** All consistent within the 0.25 coarse step:

| A5 case | A5 minimum M₁ (log₁₀) | Atlas coarse bracket |
|---|---|---|
| I | 11.40 | [11.25, 11.5] |
| II | 10.50 | [10.25, 10.5] |
| III | 11.50 | [11.25, 11.5] |
| IV | 11.53 | [11.5, 11.75] |
| V | 10.57 | [10.5, 10.75] |
| VI | 10.09 | [10.0, 10.25] |
| VII | 10.04 | [10.0, 10.25] |
| VIII | 9.89 | [9.75, 10.0] |

- IX is "fragile" in A5. The atlas fails its M_sol < M_atm ordering (sign changes) and finds M_atm < M_sol from
  10^12.0, outside A5's x range.
- At x = 3, A5 has V from 4.3×10¹¹ (atlas, log ratio 0.5: [11.5, 11.75]) and I from 2.4×10¹¹ (atlas, +0.25:
  [11.25, 11.5]).
- A5's "none" for IV at x = 3 comes from its secant search: `scan.py` stops at the first negative η_B. It is
  compatible with the atlas success at 10^12.5–12.75.

**59/60 is plausible.** With Ŷ fixed by the light fit, ε₁ grows roughly ∝ M₁, and the scan reaches 10^12–10^14
perturbatively over six decades of ratio and both orderings. Any row with an O(1) phase is therefore expected to
reach 6.1×10⁻¹⁰ somewhere, typically at M₁ ≈ 10^10–10^12. Row minima span 10^9.75–10^12.5.

The single failure, R07, is a pure sign failure: η_B < 0 at every point, down to −7×10⁻⁷. Its ratio range is
restricted to 10⁻³–10⁻¹, in one ordering only. Its δ (197°) reproduces the paper.

No success is driven by near-degenerate enhancement (see (d)). R59a's re-fit landed on R58's minimum: Ŷ moduli
agree to 5×10⁻⁹, χ² is identical, and δ moved 338° → 209°. So R59a's phase-2 results are identical to R58's. It is
not counted, but the write-up should say so.

## 4. For Josh

- Phase 2 is a weak filter: free ratios plus a high perturbative ceiling let almost every row through. The
  discriminating steps are phase 3/4: T_RH,min against 1.37×10¹⁰ GeV for mini-split, and the systematics.
- R07 fails only on sign.
- R61's row minimum depends on the refinement grid (12.0 against 12.5).
- R59a duplicates R58 after its re-fit.
- None of these needs an amendment.
