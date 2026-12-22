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
