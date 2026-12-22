# Leptogenesis atlas of modular fixed-point seesaw models

**Status: plan pre-registered and frozen** ([prereg-v1](https://doi.org/10.5281/zenodo.25510883), DOI 10.5281/zenodo.25510883). **Validation in progress; no atlas results yet.**

A planned survey of thermal leptogenesis across every published lepton flavour model with modular
symmetry in which all moduli sit exactly at fixed points and neutrino masses come from a type-I
seesaw. Each model is rebuilt from its paper and checked against the paper's own fit before it is
used. The same cuts (JUNO's sin²θ₁₂, the observed baryon asymmetry, the gravitino bound for
supersymmetric models) are then applied to all of them on one footing.

The pipeline starts from, and must first reproduce, the validated A5 analysis in
[a5-modular-leptogenesis](https://github.com/uksomethingcreative-collab/a5-modular-leptogenesis).

- `docs/SCOPE.md`: which models are in and out
- `docs/TEAM.md`: roles and working rules
- `docs/PLAN.md`: the pre-registered plan (frozen at tag `prereg-v1` once signed off)
- `pipeline/CONVENTIONS.md`, `pipeline/BENCHMARKS.md`: conventions and external benchmarks, frozen with the plan
- `papers/`: the source papers, downloaded from arXiv
- `models/`: the census and each model's rebuild
- `pipeline/`: leptogenesis code
- `referee/`: independent checks

Idea and direction: Josh Butler. Calculations and code: Claude (Anthropic) and separate AI agents,
as described in `docs/TEAM.md`.
