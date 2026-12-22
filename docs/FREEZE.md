# Freeze record

| | |
|---|---|
| Pre-registration | `prereg-v1` |
| Frozen commit | `beea4a8` (2026-12-22 02:23 UTC) |
| Signed off by | Josh Butler, 2026-12-22 |
| Frozen files | `docs/PLAN.md` (v1.0), `pipeline/CONVENTIONS.md`, `pipeline/BENCHMARKS.md`, the seeds in PLAN |
| Referee rounds before freezing | scope borderline (2 referees), plan v0.1 (2), v0.2, v0.3, freeze package (reports in `referee/`) |
| Computing before freezing | none for any new model |

From this commit on, the frozen files change only by dated amendments in `docs/PLAN.md`, each approved by
Josh and stating which results had been seen when it was written.

A git tag `prereg-v1` pointing at `beea4a8` is created on GitHub (the session's git connection could not
push tags), and the commit is archived on Zenodo with the first release.
