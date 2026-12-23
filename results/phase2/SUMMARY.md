# Phase 2 summary: coarse grid at the benchmark (PLAN Section 6)

Runner `pipeline/phase2/run_phase2.py`; per-row results `results/phase2/<row>.json`; plan and projection `results/phase2/PLAN_RUN.md`. Success: eta_B >= 6.1e-10 (sign as admitted). Ordering success: two adjacent ratio points both succeed (PLAN Section 6). Bracket: (last failing, first succeeding) M1 in GeV, coarse 0.25 grid; phase 3 bisects inside it. No bisection, systematics or fit-region points in this phase.

*Results seen when written:* the phase-2 results themselves.

## Counts by group (rows succeeding in at least one ordering, coarse level)

| Group | Rows run | Succeeding | Convention-ambiguous run (succeeding) |
|---|---|---|---|
| G7 | 14 | 14 | - |
| G1 | 7 | 6 | - |
| G3 | 1 | 1 | - |
| G5 | 1 | 1 | - |
| G9 | 1 | 1 | - |
| G8 | 34 | 34 | 2 (2) |

Total compute: 55303 core-seconds (15.36 core-hours) of solver time; sum of row wall times 35013 s.

Problems: no failed solves, no NaN

## Rows

Solved / grid points: perturbative points solved / all grid points. Refined: ratio midpoints added. Seconds: solver CPU seconds for the row.

| Row | Group | Solver | Ordering(s) | Success? | Coarse min-M1 bracket (GeV) | Edge flags | Lean flag | Solved / grid | Refined | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| R24 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +0.375<br>- | sign change in lowest bracket at ratio -0.5000, -0.2500 | lean (fit cut; JUNO primary) | 593 / 723 | 2 | 1962 |
| R25 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.00, 10^10.25] at log ratio -1.25 | sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.6250, +0.7500 |  | 754 / 913 | 9 | 2327 |
| R26 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +1.25<br>- | sign change in lowest bracket at ratio -0.6250, -0.5000, -0.3750, -0.2500, +0.2500, +0.3750 |  | 692 / 839 | 6 | 1726 |
| R27 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.50, 10^10.75] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.5000 | lean (fit cut; JUNO primary) | 540 / 660 | 0 | 1018 |
| R28 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.00, 10^11.25] at log ratio +1.25<br>[10^10.25, 10^10.50] at log ratio -1 | sign change in lowest bracket at ratio +0.2500, +0.3750 |  | 875 / 1047 | 14 | 1100 |
| R01 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +1.25<br>- |  |  | 555 / 692 | 1 | 642 |
| R02 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.25, 10^10.50] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000 |  | 608 / 755 | 3 | 710 |
| R03 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.25, 10^10.50] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000 |  | 608 / 755 | 3 | 717 |
| R04 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.25, 10^10.50] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.3750, +0.5000 |  | 608 / 755 | 3 | 708 |
| R05 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.25, 10^10.50] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000 |  | 608 / 755 | 3 | 735 |
| R06 | G1 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +1.25<br>- |  |  | 555 / 692 | 1 | 694 |
| R07 | G1 | MSSM DME tb=10 | M_sol < M_atm | no | - |  | lean (low predictivity) | 180 / 234 | 0 | 249 |
| R11 | G3 | MSSM DME tb=10 | M_A < M_B<br>M_B < M_A | no<br>yes | -<br>[10^10.25, 10^10.50] at log ratio +0 | M_B < M_A: minimum at a ratio-grid edge (log ratio 0)<br>sign change in lowest bracket at ratio -0.7500 | lean (low predictivity) | 313 / 379 | 3 | 395 |
| R14 | G5 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.50, 10^10.75] at log ratio +0.375<br>- | sign change in lowest bracket at ratio -0.5000, -0.3750, -0.2500 | lean (fit cut) | 633 / 754 | 3 | 850 |
| R64 | G9 | MSSM DME tb=5 | M_a < M_s<br>M_s < M_a | yes<br>yes (coarse-only: no) | [10^11.00, 10^11.25] at log ratio +0.25<br>[10^11.00, 10^11.25] at log ratio -1.12 | M_a < M_s: minimum at a ratio-grid edge (log ratio 0.25) |  | 835 / 964 | 11 | 1090 |
| R29 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.25, 10^10.50] at log ratio +0.5<br>- | sign change in lowest bracket at ratio -0.6250, -0.5000, -0.2500 |  | 622 / 754 | 3 | 809 |
| R30 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.75, 10^11.00] at log ratio -1.5 | sign change in lowest bracket at ratio -0.3750, -0.2500, +0.2500, +0.3750, +0.6250 |  | 650 / 786 | 4 | 870 |
| R31 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.00, 10^10.25] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.6250 |  | 621 / 754 | 3 | 799 |
| R32 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +1.25<br>- | sign change in lowest bracket at ratio -0.5000, -0.2500 |  | 567 / 691 | 1 | 741 |
| R33 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.50, 10^10.75] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>sign change in lowest bracket at ratio -0.5000, -0.3750, -0.2500 |  | 582 / 724 | 2 | 796 |
| R34 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.50, 10^10.75] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500 |  | 555 / 692 | 1 | 746 |
| R35 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.75, 10^11.00] at log ratio -1.25 |  |  | 555 / 692 | 1 | 838 |
| R36 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.25, 10^10.50] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>sign change in lowest bracket at ratio -0.5000, -0.3750 |  | 608 / 755 | 3 | 981 |
| R37 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^9.75, 10^10.00] at log ratio -1 | sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.7500 |  | 696 / 824 | 6 | 895 |
| R38 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +1<br>- | sign change in lowest bracket at ratio -0.5000, -0.3750, -0.2500 |  | 696 / 824 | 6 | 853 |
| R39 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.00, 10^10.25] at log ratio -1 | sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.6250, +0.7500 |  | 718 / 851 | 7 | 925 |
| R40 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +0.25<br>[10^10.00, 10^10.25] at log ratio -3 | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3) |  | 751 / 881 | 8 | 1022 |
| R41 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.50, 10^11.75] at log ratio +1.25<br>- | sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.6250, +0.7500, +0.8750, +1.6250, +1.7500, +1.8750 |  | 751 / 881 | 8 | 1096 |
| R42 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.00, 10^11.25] at log ratio +1<br>- |  |  | 568 / 742 | 3 | 746 |
| R43 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.50, 10^10.75] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000 |  | 556 / 724 | 2 | 682 |
| R44 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^11.00, 10^11.25] at log ratio -1.75 |  |  | 583 / 723 | 2 | 877 |
| R45 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.25, 10^10.50] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>sign change in lowest bracket at ratio -0.6250, -0.5000, -0.3750, -0.2500 |  | 583 / 723 | 2 | 985 |
| R46 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no (coarse-only: yes) | [10^10.50, 10^10.75] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>sign change in lowest bracket at ratio -0.7500, -0.6250, -0.3750 |  | 784 / 947 | 10 | 1209 |
| R47 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes (coarse-only: no)<br>yes | [10^12.50, 10^12.75] at log ratio +0.375<br>[10^11.00, 10^11.25] at log ratio -1.25 | sign change in lowest bracket at ratio -0.3750, -0.2500, +0.5000, +0.6250, +0.7500 |  | 738 / 894 | 8 | 1127 |
| R48 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.50, 10^10.75] at log ratio -1.25 | sign change in lowest bracket at ratio +0.2500, +0.5000 |  | 568 / 692 | 1 | 862 |
| R49 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^10.75, 10^11.00] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>sign change in lowest bracket at ratio -0.6250, -0.5000, -0.3750, -0.2500 |  | 650 / 786 | 4 | 1003 |
| R50 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.75, 10^12.00] at log ratio +1.25<br>[10^10.75, 10^11.00] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3) |  | 597 / 744 | 3 | 1032 |
| R51 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +0.75<br>[10^11.50, 10^11.75] at log ratio -1.75 | sign change in lowest bracket at ratio -1.2500, -1.1250, +1.1250, +1.2500, +1.3750, +1.5000 |  | 704 / 876 | 8 | 1024 |
| R52 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes (coarse-only: no) | [10^10.75, 10^11.00] at log ratio +0.5<br>[10^11.50, 10^11.75] at log ratio -1.38 | sign change in lowest bracket at ratio -1.5000, +1.3750, +1.5000, +1.6250, +2.0000, +2.7500 |  | 701 / 876 | 8 | 1018 |
| R53 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.75, 10^12.00] at log ratio +2<br>[10^11.50, 10^11.75] at log ratio -1.38 | M_atm < M_sol: first success at the top perturbative point (ratio 3)<br>sign change in lowest bracket at ratio +1.0000, +1.1250, +1.2500, +1.3750 |  | 782 / 952 | 10 | 935 |
| R54 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +1.25<br>[10^11.50, 10^11.75] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio -1.5000, -1.3750, -1.2500, -1.1250 |  | 782 / 952 | 10 | 935 |
| R55 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +1.88<br>[10^11.25, 10^11.50] at log ratio -2.25 | sign change in lowest bracket at ratio -1.3750, +0.7500, +1.0000, +1.7500 |  | 710 / 887 | 8 | 845 |
| R56 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^10.75, 10^11.00] at log ratio +0.625<br>[10^10.75, 10^11.00] at log ratio -1.12 | sign change in lowest bracket at ratio -2.7500, -2.5000, -2.2500, -2.0000, -1.7500, -1.6250, -1.5000, -1.3750, -1.2500 |  | 758 / 947 | 10 | 930 |
| R57 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^10.75, 10^11.00] at log ratio +0.625<br>[10^10.75, 10^11.00] at log ratio -3 | M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3) |  | 641 / 803 | 5 | 790 |
| R58 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.50, 10^11.75] at log ratio +0.5<br>- | M_atm < M_sol: first success at the top perturbative point (ratio 2.75)<br>sign change in lowest bracket at ratio -1.7500 |  | 568 / 744 | 3 | 691 |
| R59a (conv.-ambiguous, not counted) | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.50, 10^11.75] at log ratio +0.5<br>- | M_atm < M_sol: first success at the top perturbative point (ratio 2.75)<br>sign change in lowest bracket at ratio -1.7500 |  | 568 / 744 | 3 | 673 |
| R59b (conv.-ambiguous, not counted) | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.50, 10^11.75] at log ratio +1.75<br>- | M_atm < M_sol: first success at the top perturbative point (ratio 2.75)<br>sign change in lowest bracket at ratio -2.2500, -2.0000, -1.8750, -1.7500, -1.6250, +1.0000, +1.2500 |  | 797 / 1037 | 13 | 991 |
| R60 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.25, 10^11.50] at log ratio +1.88<br>- | sign change in lowest bracket at ratio +0.6250, +0.7500, +0.8750, +1.0000, +1.2500, +1.5000, +1.7500 |  | 663 / 831 | 6 | 874 |
| R61 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes (coarse-only: no)<br>yes | [10^11.75, 10^12.00] at log ratio +1.12<br>[10^12.25, 10^12.50] at log ratio -2.5 | M_sol < M_atm: first success at the top perturbative point (ratio -2.5)<br>sign change in lowest bracket at ratio +0.2500 |  | 767 / 926 | 9 | 939 |
| R62 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes (coarse-only: no)<br>yes | [10^11.50, 10^11.75] at log ratio +1.25<br>[10^11.50, 10^11.75] at log ratio -1 | sign change in lowest bracket at ratio -1.6250, -1.5000, -1.2500, -1.1250 | lean (fit cut) | 684 / 828 | 6 | 799 |
| R63 | G8 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.50, 10^11.75] at log ratio +0.5<br>[10^11.50, 10^11.75] at log ratio -1.38 | sign change in lowest bracket at ratio +1.1250, +1.2500, +1.3750, +1.5000, +1.6250 |  | 706 / 854 | 7 | 821 |
| R15 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.25, 10^11.50] at log ratio +0.25<br>- | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25) |  | 620 / 722 | 2 | 733 |
| R16 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +1.12<br>[10^10.25, 10^10.50] at log ratio -0.75 | sign change in lowest bracket at ratio +0.2500, +0.3750, +0.5000, +0.6250, +0.7500 |  | 821 / 977 | 11 | 974 |
| R17 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.25, 10^11.50] at log ratio +1<br>- |  |  | 605 / 721 | 2 | 759 |
| R18 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.50, 10^11.75] at log ratio +1<br>- | sign change in lowest bracket at ratio -2.0000, -1.7500, -0.5000, -0.3750, +0.2500, +0.3750 |  | 728 / 863 | 7 | 950 |
| R19 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +0.25<br>[10^10.50, 10^10.75] at log ratio -3 | M_atm < M_sol: minimum at a ratio-grid edge (log ratio 0.25)<br>M_sol < M_atm: minimum at a ratio-grid edge (log ratio -3)<br>sign change in lowest bracket at ratio +0.7500 |  | 698 / 806 | 5 | 884 |
| R20 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>yes | [10^11.25, 10^11.50] at log ratio +2<br>[10^10.00, 10^10.25] at log ratio -1 | sign change in lowest bracket at ratio +0.2500, +0.5000, +0.7500, +0.8750 |  | 742 / 874 | 8 | 997 |
| R21 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^10.00, 10^10.25] at log ratio -1.25 | sign change in lowest bracket at ratio +0.2500, +0.5000, +0.6250 |  | 579 / 691 | 1 | 788 |
| R22 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | no<br>yes | -<br>[10^9.75, 10^10.00] at log ratio -1 | sign change in lowest bracket at ratio +0.2500, +0.5000, +0.6250, +0.7500 |  | 677 / 807 | 5 | 914 |
| R23 | G7 | MSSM DME tb=10 | M_atm < M_sol<br>M_sol < M_atm | yes<br>no | [10^11.75, 10^12.00] at log ratio +0.625<br>- | sign change in lowest bracket at ratio -1.5000, -1.3750, -1.1250, -1.0000, +0.2500, +0.3750, +0.5000 |  | 906 / 1079 | 15 | 1224 |
