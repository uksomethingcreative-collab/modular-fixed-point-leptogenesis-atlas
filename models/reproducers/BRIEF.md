# Reproducer brief (common to every group)

You are the reproducer for one group in `models/GROUPS.md`. Repo: `/home/claude/modular-fixed-point-leptogenesis-atlas`.
Your job is only to rebuild your group's cases from their papers and run the admission test. **Do not run leptogenesis.**
Do not read `gate*/` reports, other groups' reproducer reports, or any leptogenesis results. Write only the files named below.
Do not commit or push.

Read first, and follow exactly:
- `docs/PLAN.md` Sections 2, 3 (the admission and GUT-scale rules only), 4 (ratio classification) and 5;
- `pipeline/CONVENTIONS.md`;
- `docs/SCOPE.md` (borderline rulings that concern your papers);
- your rows in `models/GROUPS.md` and `models/CENSUS.md`.

`pipeline/atlas/a5.py` and `pipeline/atlas/a5_new.py` are worked examples of how a case is encoded. Both use
`TwoRHNModel` from `pipeline/atlas/model.py`; the latter is a completed reproducer's output. Write a model
class of your own (in your own module) where the structure differs, for example 3 RHN or a non-diagonal M_R.
Use `pipeline/atlas/conventions.py` (takagi, mass_basis_yukawa, angles), `cp.py` (prescreen, invariants,
degenerate_pairs, davidson_ibarra) and `dedup.py` (yhat, same_fit). Python: python3 with numpy/scipy; put
`<repo>/pipeline` on sys.path. Papers are in `papers/<arXiv id>.pdf`; extract text with pdftotext or pypdfium2.
Use your own scratch folder under `/tmp`.

For each case:
1. Transcribe from the PDF:
   - the modular forms at the fixed point, representations and weights;
   - the Dirac, right-handed and charged-lepton matrices, and the parameters;
   - the best-fit point and every observable the paper quotes (angles, δ, phases, masses or ratios, m_ββ, χ²).
   Record the equation and table numbers. A GUT-scale fit follows PLAN Section 2's GUT-scale rule.
2. Rebuild m_ν per `CONVENTIONS.md`. Apply only the pre-listed convention set: overall conjugation, the six
   charged-lepton permutations, Y vs Yᵀ, and the paper's stated rephasing. Apply the admission tolerance of
   PLAN Section 2. Give the outcome as Admitted, Convention-ambiguous candidate, or Not reproducible, with any
   discrepancy. Region-validated models must reproduce the paper's ranges.
3. Record:
   - the number of heavy neutrinos;
   - whether M_R is diagonal (use Takagi if not);
   - each heavy-mass ratio as fixed, natural-range or free (PLAN Section 4), with its range if natural-range;
   - the count of free real parameters in the light fit (low-predictivity flag at 5 or more).
4. Run the PLAN Section 5 pre-screen at the best fit. Report degeneracy, the invariants, and the verdict:
   zero at tree level, flavoured only, or normal.
5. Compute Ŷ and its invariants at the best fit. Report duplicates within your group (`dedup.same_fit`), and
   any near-mirror pairs (μ↔τ swap plus CP conjugation), which stay separate rows but are named.
6. Put the admitted cases, and any convention-ambiguous candidates (flagged), in a new module
   `pipeline/atlas/<group>.py` with a `MODELS` dict, so the leptogenesis stage can import them. Each model
   must expose the Yukawa in the heavy-mass basis and the heavy masses at its benchmark, as the A5 modules do.
   Do not modify existing files.

Be strict. Report anything ambiguous in the PDF as ambiguous: a sign, a normalisation, which fixed point, a
missing parameter. Do not guess silently. Where you must choose, list the choice under "Reproducer choices".
Write the report to `models/reproducers/<group>.md`, with a per-case table and verdicts.

Return a summary of under 250 words: per-case verdict, RHN count, ratio classes, pre-screen verdict,
duplicates and mirror pairs, and open questions for the human.
