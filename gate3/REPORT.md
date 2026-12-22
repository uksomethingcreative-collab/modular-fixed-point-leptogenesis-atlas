# Gate 3: unit tests (docs/PLAN.md Section 8, gate 3)

Run 22 December 2026 (`pipeline/gate3.py`, seed 20261222). **8/8 pass.**

| Test | Result |
|---|---|
| Dirac matrix proportional to a unitary matrix gives zero for every flavoured asymmetry | pass (max abs eps_ab 6.6e-21) |
| Permutation (P23) Dirac matrix gives zero at tree level | pass |
| Y^dag Y real with complex Y: unflavoured zero, flavoured non-zero | pass (max abs eps_i 5.8e-20; max abs eps_ia 8.5e-05) |
| Three exactly degenerate heavy states give zero at tree level | pass |
| Degenerate pair plus a third state is not zero (pair terms dropped) | pass |
| Davidson-Ibarra bound in the hierarchical limit (random Casas-Ibarra points) | pass (max abs eps_1 / DI = 0.882) |
| Takagi factorisation and light-mass rebuild for a non-diagonal M_R | pass |
| Planted duplicate (case VIII in another basis) merged; VIII and VII kept apart; same model at other heavy masses merged | pass |

Extra check: the atlas CP-asymmetry matrix equals A5's independent scalar (Di Bari) form for case VIII to 2.5e-17.

## Re-run after the de-duplication fix (2026-12-22)
Two reproducers (G5/G6 and G2/G3) independently found that `dedup.same_fit` used one absolute floor across invariant
families that scale as Ŷ, Ŷ² and Ŷ⁴. As a result, the CP invariants were never really compared. The floor is now
applied per family (1e-3 of that family's largest member), which is the plan's stated tolerance applied family by
family. All 8 gate-3 tests pass again, including the planted duplicate (merged) and VIII against VII (kept apart).
Consequence: G1's provisional merge classes (from the old code) are superseded. Re-checked with the fixed code, only
2312.09010 natural and 1910.03460 B merge. Other same-texture fits differ by 1–4% in the invariants and stay separate
under the 1% rule; this goes to the rulings referee.

## Takagi fix (2026-12-22)
`conventions.takagi` failed for exactly degenerate masses (reported by the G9–G11 reproducer: 2212.10666 gave masses
(1, 0, 0)). It now uses the SVD-based Autonne–Takagi construction, W = U (Uᴴ V*)^(1/2), which also holds for
degenerate masses, and it checks M = W D Wᵀ. Without degeneracy the factorisation is unique up to signs of
the columns, which leave every invariant and η_B unchanged, so no earlier result moves. A new test,
"Takagi with degenerate masses", passes. All 9 gate-3 tests pass.
