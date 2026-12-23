# Gate 4: blind cross-check brief

You are a blind cross-checker for a pre-registered leptogenesis atlas. Repo:
`/home/claude/modular-fixed-point-leptogenesis-atlas`. You rebuild each case on your list from its paper alone and
apply the atlas rules independently. Your result is then compared with the atlas's.

## What you may read (nothing else)
- Your shard's `gate4/blind_<X>/CASES.json`: paper, case name and key.
- The papers, `papers/<arXiv id>.pdf`. Extract them with pdftotext or pypdfium2.
- `pipeline/CONVENTIONS.md`.
- `docs/PLAN.md`: only Sections 2, 5 and 6, and amendments A3, A5, A6 and A7 at the end.
- The validated solver code, `pipeline/atlas/solvers/mssm_dme.py`. Call it directly. You may also call ULYSSES for
  non-supersymmetric or three-heavy-neutrino cases. Add
  `/root/claude-science-work/claude-042486f3/.cache/src/ulysses-3.0.2-unpacked/ulysses-3.0.2` and
  `/root/claude-science-work/claude-042486f3/.cache/src/progressbar-2.5-unpacked/progressbar-2.5` to sys.path, and import
  `pipeline/atlas/solvers/uls_fix.py`.

**Do not read anything else:** no `models/`, `results/`, `gate1`–`gate3`, `referee/`, `docs/` other than
`PLAN.md`, the rest of `pipeline/`, other shards' folders, or git history or diffs. Do not commit or push.

## Your outputs
- Write everything to `gate4/blind_<X>/`. Keep your scripts there too.
- Put one JSON per case in `results/`, written as soon as that case is finished, so the run is resumable.
- Write `REPORT.md` at the end.

## For each case
1. **Admission (PLAN Section 2, with A5–A7).** Rebuild the mass matrices from the paper. Apply the pre-listed
   convention set and the tolerance. Give the outcome: Admitted, Convention-ambiguous, or Not reproducible, with the
   passing convention element.
2. **Tree-level CP status (PLAN Section 5):** zero at tree level, flavoured only, or normal.
3. **For an admitted case that is not zero at tree level, the PLAN Section 6 primary treatment at the paper's best
   fit.**
   - Decide SUSY or SM, and the tan β, from the paper.
   - Use the paper's best-fit point.
   - Grid: log₁₀ M₁ from 8 in steps of 0.25. Free ratios run from 10⁻³ to 10³ in steps of 0.25, excluding
     |x − 1| < 0.1. Use only the natural range where the paper fixes a ratio's range.
   - Perturbativity: |Y_ij| ≤ 1. For SUSY, apply it to Y/sin β.
   - Success: η_B ≥ 6.1×10⁻¹⁰, with the sign fixed by the admitted convention and the model's δ.
   - An ordering succeeds if two adjacent ratio points both succeed, with no sign change inside the bracket.
   - Bisect the minimum M₁ to 0.05 in log₁₀.
   - Report, for each ordering (named heavy states), success or not and the minimum M₁.
4. Record your choices and any ambiguities.

## Return
Under 250 words: the counts and anything ambiguous.

The coordinator compares your results with the atlas. Agreement means the same admission outcome, the same
tree-level CP status, the same ordering verdict, and minimum M₁ within 0.1 in log₁₀. Use at most one worker process
for the heavy solves, because other shards share the 2 CPU cores.
