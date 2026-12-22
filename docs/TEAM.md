# Team and workflow

`docs/PLAN.md` is authoritative wherever this file differs from it.

Josh Butler sets the direction and makes the decisions. Claude (the lead) keeps the plan and the
pipeline and assigns the work. All other roles are separate AI agents. Each starts without
the lead's reasoning and works only from the brief and files it is given.

| Role | Job | Sees | Does not see |
|---|---|---|---|
| Librarian | Finds every exactly-fixed-point type-I seesaw model; downloads each paper into `papers/`; records the model list in `models/CENSUS.md` | The scope definition | Any results |
| Reproducer (one per group in `models/GROUPS.md`) | Rebuilds each case in its group from the PDF and runs the admission test of `docs/PLAN.md` Section 2 | Its group's papers and `pipeline/CONVENTIONS.md` | Other groups, leptogenesis results |
| Plan referee | Reads the pre-registered plan before any computing and tries to break it | `docs/PLAN.md`, the conventions file | The lead's notes |
| Cross-checker | Rebuilds the cases named in `docs/PLAN.md` gate 4 without seeing the reproducer's work | The paper and `pipeline/CONVENTIONS.md` | Reproducer's code and numbers until done |
| Red team | Reads the finished atlas as a sceptical expert or journal referee would | Everything finished | — |

## Rules

1. **Papers first.** No model is built from memory or a summary. Every model is rebuilt from the
   downloaded paper (`papers/<arXiv id>.pdf`), with equation and table numbers cited.
2. **Reproduce before use.** A model enters the atlas only after it passes the admission test in
   `docs/PLAN.md` Section 2. A failure is logged, not patched over.
3. **Pre-register.** Viability cuts, solver settings and pass/fail rules are fixed in `docs/PLAN.md`
   and refereed before any leptogenesis is computed.
4. **The A5 cases are the first test.** The pipeline must reproduce the published A5 results
   (a5-modular-leptogenesis, Zenodo) before it runs anything new.
5. **Independence is limited.** All agents are the same underlying model. Their checks catch many
   errors but can share blind spots, so they do not replace review by a human expert.
