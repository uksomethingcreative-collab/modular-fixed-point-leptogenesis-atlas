`docs/PLAN.md` is authoritative wherever this file differs from it.

# Scope (revised 22 December 2026 after two independent referee reports; to be fixed in PLAN.md)

## In scope
Lepton flavour models with modular symmetry in which **every modulus sits exactly at a fixed point
in the model's reported fit**: τ = i, ω = e^{2πi/3}, i∞, or a modular image of one, strictly inside the
upper half-plane (cusps such as τ = ±1 do not count). No modulus value may be fitted to data. Light neutrino
masses must come from a **type-I seesaw** with two or three right-handed neutrinos, with the lepton
mass matrices written out explicitly enough to rebuild. Where a paper gives several variants, only
the exact-fixed-point variants count.

## Flagged tiers (in scope, reported separately)
- **Modulus + flavon:** models that also use flavon vacuum alignments, provided the alignments are fixed
  and discrete (for example set by orbifold boundary conditions), not fitted.
- **Extended sector:** models with extra particles, such as a dark-matter candidate or gauged B−L.
- **Low predictivity:** every model records its free-parameter count. Models with many free couplings are
  computed at the paper's benchmark only and are not counted as a test of the framework.
- **Region-validated:** models whose paper gives allowed ranges rather than a best fit are validated
  against those ranges.

## Out of scope (recorded in the census as excluded, with the reason)
- Models where the modulus is fitted, or shifted off a fixed point by an amount that enters the neutrino
  observables ("near a fixed point").
- Type-II, type-III, inverse, linear, radiative and scotogenic seesaws (leptogenesis there needs different
  equations; the closest such work is cited, not rerun).
- Models whose mass matrices cannot be rebuilt from the paper.

## Recorded for every model, but not used to exclude
- The paper's predicted sin²θ₁₂, δ, mass ordering and best-fit parameters (the JUNO cut is applied later,
  under the pre-registered plan).
- Whether the paper already computed leptogenesis; supersymmetric or not; free-parameter count.
- Models the source paper itself shows to be non-viable stay in the census with that outcome and are not run.

## Decided in PLAN.md before computing
- How to report a baryon asymmetry that is **zero by construction** (exactly degenerate heavy neutrinos,
  or a Dirac matrix proportional to a unitary matrix): reported as such, with any splitting or
  flavoured treatment fixed in advance, not tuned afterwards.

## Rulings on the borderline papers
Both referees (`referee/scope_borderline_A.md`, `referee/scope_borderline_B.md`) agreed on every call:

| Paper | Ruling |
|---|---|
| 1812.05620 | In, modulus + flavon tier. Unflavoured asymmetry vanishes by symmetry, so run flavoured. |
| 2511.16348 Model A | Census only: the paper shows it cannot fit θ₁₃ with both mass splittings. |
| 2511.16348 Model B | In, modulus + flavon tier. Tree-level asymmetry is exactly zero by construction. |
| 2512.24804 | Out: the shift off the fixed point is fitted and drives θ₁₃. |
| 2604.04585 | Out: type-III seesaw; also uses cusps τ = ±1. Cited as closest work. |
| 2212.10666, k_N = 0 | In, region-validated. Three exactly degenerate heavy neutrinos: asymmetry zero unless the plan fixes a splitting rule. |
| 2212.10666, k_N = 1 | Out: needs a shift off the fixed points. |
| 2111.05674 | In, extended-sector and low-predictivity tiers: lean mode (benchmark only), not counted as a test. |
