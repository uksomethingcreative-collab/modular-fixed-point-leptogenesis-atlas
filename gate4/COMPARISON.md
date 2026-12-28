# Gate 4 comparison: atlas vs blind cross-check (PLAN Section 8 item 4)

Comparator run, 28 December 2026. Inputs: `gate4/CASELIST.md`, `gate4/caselist.json`, `gate4/blind_{A,B,C,D}/results/*.json` and `REPORT.md`; `models/registry.json` (case status, element, prescreen, row), `results/phase2/R*.json` (ordering verdicts, merged grid per referee ruling (b)), `results/phase3/R*.json` (minimum M1 per ordering), `models/fit.json` (re-fitted rows). Machine-readable version: `gate4/comparison.json`.

**Rule.** Agreement = same admission outcome, same tree-level CP status, same ordering verdict for every ordering of named heavy states, and minimum M1 within 0.1 in log10 for every ordering that succeeds on both sides. A criterion is "n/a" when it cannot be compared (case not admitted by the atlas, or zero at tree level, so nothing is run). Tree-level CP, ordering and M1 are compared only where both sides admit. Where the atlas row is in lean mode (no phase 3: R11 = 1906.02208, R62 = I13), the blind bisected minimum is compared with the atlas phase-2 bracket (agreement if it lies inside the bracket widened by 0.1). The atlas vocabulary "non-zero" is read as the blind "normal". Convention-element labels are recorded but are not a criterion (atlas and shard B use different P labels for the same physical element; their minima agree to 1/32 dex).

No new physics runs were made, except one diagnostic check for case 50 (three MSSM solves with shard A's own code, see the disputed list).

## 1. Summary counts

| Set | Cases | Agree (all four) | Disagree | Admission agree / disagree | Tree CP agree / disagree / n/a | Ordering agree / disagree / n/a | Min M1 agree / disagree / n/a |
|---|---|---|---|---|---|---|---|
| Survivors | 52 | 51 | 1 | 52 / 0 | 52 / 0 / 0 | 51 / 1 / 0 | 51 / 1 / 0 |
| Not reproducible | 22 | 18 | 4 | 18 / 4 | 0 / 0 / 22 | 0 / 0 / 22 | 0 / 0 / 22 |
| Sample | 3 | 3 | 0 | 3 / 0 | 3 / 0 / 0 | 2 / 0 / 1 | 2 / 0 / 1 |
| **All** | 77 | 72 | 5 | 73 / 4 | 55 / 0 / 22 | 53 / 1 / 23 | 53 / 1 / 23 |

- Orderings compared with a minimum M1 on both sides from bisection: 68; largest |Δlog10 M1| among them = 0.031 (most are 0.000: both sides use the same solver, grid and 1/32-dex bisection). Non-zero differences: case 12 (A5_VI, 0.031), 18 (A5_XIV, 0.031), 40 (I1, 0.031 in both orderings).
- Re-fitted atlas rows (benchmark = our χ² minimum; blind agents ran at the paper point): R02, R03, R05, R06, R11, R31, R43, R51, R52, R54–R58, R60, R61 (cases 2, 3, 5, 6, 75, 21, 33, 41, 42, 44–48, 49, 50). All but case 50 agree on every criterion despite the different benchmark; in case 50 the benchmark is shown not to be the cause (Section 3). No disagreement is of type (i).
- Secondary fits / merged members: none of the 77 cases is a secondary fit or merged member (each admitted case is its row's lead), so no case needed mapping to another row's benchmark.
- **Disputed: 5 cases** (50, 55, 56, 58, 69). One survivor (50, I12: ordering verdict of M_atm < M_sol); four not-reproducible cases where blind shard C admits (55, 56, 58, 69).
- **No disagreement touches a survivor's survival or mini-split status.** Case 50 (R61) is a split survivor on both sides through M_sol < M_atm (10^12.44 on both sides); its T_RH,min (8.7×10^11 GeV) comes from that ordering, so it fails mini-split either way. The atlas row minimum (10^12.0, already flagged by referee ruling (b) as depending on the midpoint grid) is what is in dispute. The four admission disputes are all low-predictivity cases (n_free 22, 22, 12, 5), which run in lean mode and are not counted even if admitted.

### Blind agents' disclosed rule breaches

- Shard C read `gate4/CASELIST.md` early by mistake and saw the "survivor" label of its cases 1–4 (no other labels); it also saw PLAN amendments A1–A4, A8, A9, and used Table 2 of 2103.16311 (a shard paper) as a diagnostic for the S4 weight-6 normalisation.
- Shards A and D saw PLAN amendments A1, A2, A4, A8, A9 (D also Section 8) while printing PLAN.md. Shard A imported `mydme.py` through `mssm_dme.py` without reading it.
- All say nothing seen was used. The survivor label for cases 1–4 could at most bias admission, and C's admissions of 1–4 match the atlas on independent grounds (unique element, all observables). None of the five disputed cases involves a breached file.

### Blind-run resolution and rules (for reading the table)

- Shard A (2607.07865, 34 cases): M1 search from the neighbour's first success with an integer-step guard (disclosed shortcut); ratio grid refined between neighbours differing in sign or success; bisection to 1/32 dex.
- Shard B (2601.09598, 14 cases): full upward M1 scan, strict sign-change rule (= atlas, referee ruling (a)), bisection to 0.03.
- Shard C (15 cases): η-jump-start M1 search with 0.5 stride when η(1e8) ≤ 0; 0.5 grid for the two-ratio 3RHN case (PLAN Section 6 rule; the brief said 0.25).
- Shard D (14 cases): full scans; bisection to 0.031.

## 2. Per-case table

Ordering cells: "yes m" = succeeds, minimum log10 M1 = m (atlas: phase 3 bisection; bracket = phase-2 coarse bracket for lean rows; "(merged grid)" = succeeds only with refinement midpoints); "no" = fails; "n/r" = not realisable (fixed ratio); "-" = not run. Criteria column: Adm / CP / Ord / M1, ✓ agree, ✗ disagree, – n/a. Bench: atlas benchmark (paper point, re-fit, paper-fit).

| # | Set | Case | Shard | Row (bench) | Admission atlas / blind | Tree CP atlas / blind | Ordering | Atlas | Blind | Adm/CP/Ord/M1 | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survivor | `2211.00654_CSD(1+sqrt6)_SK` | C | R01 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.94 | yes 10.94 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 2 | survivor | `2211.00654_CSD(1-sqrt6)_SK` | C | R02 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.41 | yes 10.41 |  |  |
| 3 | survivor | `2304.05958_CSD(1-sqrt6)_noSK` | C | R03 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.41 | yes 10.41 |  |  |
| 4 | survivor | `2312.09010_natural` | C | R04 (-) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.41 | yes 10.41 |  |  |
| 5 | survivor | `2601.09598_S4p_A` | B | R05 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.41 | yes 10.41 |  |  |
| 6 | survivor | `2601.09598_S4p_B` | B | R06 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.94 | yes 10.94 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 7 | survivor | `2601.09598_A5_I` | B | R15 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.31 | yes 11.31 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 8 | survivor | `2601.09598_A5_II` | B | R16 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.44 | yes 11.44 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.50 | yes 10.50 |  |  |
| 9 | survivor | `2601.09598_A5_III` | B | R17 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.41 | yes 11.41 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 10 | survivor | `2601.09598_A5_IV` | B | R18 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.56 | yes 11.56 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 11 | survivor | `2601.09598_A5_V` | B | R19 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.47 | yes 11.47 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.59 | yes 10.59 |  |  |
| 12 | survivor | `2601.09598_A5_VI` | B | R20 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.44 | yes 11.41 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.09 | yes 10.09 |  |  |
| 13 | survivor | `2601.09598_A5_VII` | B | R21 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.06 | yes 10.06 |  |  |
| 14 | survivor | `2601.09598_A5_VIII` | B | R22 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 9.91 | yes 9.91 |  |  |
| 15 | survivor | `2601.09598_A5_IX` | B | R23 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.81 | yes 11.81 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 16 | survivor | `2601.09598_A5_XI` | B | R25 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.06 | yes 10.06 |  |  |
| 17 | survivor | `2601.09598_A5_XII` | B | R26 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.00 | yes 11.00 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 18 | survivor | `2601.09598_A5_XIV` | B | R28 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.22 | yes 11.22 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.28 | yes 10.31 |  |  |
| 19 | survivor | `2607.07865_N1` | A | R29 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.41 | yes 10.41 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 20 | survivor | `2607.07865_N2` | A | R30 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.81 | yes 10.81 |  |  |
| 21 | survivor | `2607.07865_N3` | A | R31 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.03 | yes 10.03 |  |  |
| 22 | survivor | `2607.07865_N4` | A | R32 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.81 | yes 10.81 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 23 | survivor | `2607.07865_N5` | A | R33 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.75 | yes 10.75 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 24 | survivor | `2607.07865_N6` | A | R34 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.53 | yes 10.53 |  |  |
| 25 | survivor | `2607.07865_N7` | A | R35 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.94 | yes 10.94 |  |  |
| 26 | survivor | `2607.07865_N8` | A | R36 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.41 | yes 10.41 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 27 | survivor | `2607.07865_N9` | A | R37 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 9.88 | yes 9.88 |  |  |
| 28 | survivor | `2607.07865_N10` | A | R38 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.88 | yes 10.88 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 29 | survivor | `2607.07865_N11` | A | R39 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.06 | yes 10.06 |  |  |
| 30 | survivor | `2607.07865_N12` | A | R40 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.50 | yes 11.50 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.25 | yes 10.25 |  |  |
| 31 | survivor | `2607.07865_N13` | A | R41 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.72 | yes 11.72 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 32 | survivor | `2607.07865_N14` | A | R42 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.06 | yes 11.06 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 33 | survivor | `2607.07865_N15` | A | R43 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.59 | yes 10.59 |  |  |
| 34 | survivor | `2607.07865_N16` | A | R44 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.06 | yes 11.06 |  |  |
| 35 | survivor | `2607.07865_N17` | A | R45 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.44 | yes 10.44 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 36 | survivor | `2607.07865_N18` | A | R46 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.66 | yes 10.66 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 37 | survivor | `2607.07865_N19` | A | R47 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 12.56 (merged grid) | yes 12.56 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.16 | yes 11.16 |  |  |
| 38 | survivor | `2607.07865_N20` | A | R48 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | no | no | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.69 | yes 10.69 |  |  |
| 39 | survivor | `2607.07865_N21` | A | R49 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.81 | yes 10.81 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 40 | survivor | `2607.07865_I1` | A | R50 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.78 | yes 11.81 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.91 | yes 10.88 |  |  |
| 41 | survivor | `2607.07865_I2` | A | R51 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.50 | yes 11.50 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.56 | yes 11.56 |  |  |
| 42 | survivor | `2607.07865_I3` | A | R52 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.88 | yes 10.88 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.62 (merged grid) | yes 11.62 |  |  |
| 43 | survivor | `2607.07865_I4` | A | R53 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.84 | yes 11.84 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.62 | yes 11.62 |  |  |
| 44 | survivor | `2607.07865_I5` | A | R54 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.47 | yes 11.47 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.56 | yes 11.56 |  |  |
| 45 | survivor | `2607.07865_I6` | A | R55 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.38 | yes 11.38 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.44 | yes 11.44 |  |  |
| 46 | survivor | `2607.07865_I7` | A | R56 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.84 | yes 10.84 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.84 | yes 10.84 |  |  |
| 47 | survivor | `2607.07865_I8` | A | R57 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 10.84 | yes 10.84 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 10.91 | yes 10.91 |  |  |
| 48 | survivor | `2607.07865_I9` | A | R58 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.53 | yes 11.53 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 49 | survivor | `2607.07865_I11` | A | R60 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.38 | yes 11.38 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | no | no |  |  |
| 50 | survivor | `2607.07865_I12` | A | R61 (re-fit) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 12.00 (merged grid) | no | ✓/✓/✗/✗ | Disagree (**disputed**) |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 12.44 | yes 12.44 |  |  |
| 51 | survivor | `2607.07865_I14` | A | R63 (paper) | Admitted / Admitted | normal / normal | M_atm < M_sol | yes 11.59 | yes 11.59 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes 11.66 | yes 11.66 |  |  |
| 52 | survivor | `1812.05620_fit1` | D | R64 (paper) | Admitted / Admitted | flavoured only / flavoured only | M_a < M_s | yes 11.22 | yes 11.22 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_s < M_a | yes 11.19 (merged grid) | yes 11.19 |  |  |
| 53 | not reproducible | `2211.00654_CSD(1-sqrt6)_noSK` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 54 | not reproducible | `2312.09010_unrestricted` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 55 | not reproducible | `2103.16311_localmin1` | C | - | Not reproducible / Admitted | n/a / normal | M_atm < M_sol | - | yes 10.56 | ✗/–/–/– | Disagree (**disputed**) |
|  |  |  |  |  |  |  | M_sol < M_atm | - | no |  |  |
| 56 | not reproducible | `2103.16311_localmin2` | C | - | Not reproducible / Admitted | n/a / normal | M_atm < M_sol | - | yes 10.56 | ✗/–/–/– | Disagree (**disputed**) |
|  |  |  |  |  |  |  | M_sol < M_atm | - | no |  |  |
| 57 | not reproducible | `1910.03460_B` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 58 | not reproducible | `2309.15901_CSD(1+sqrt6)` | C | - | Not reproducible / Admitted | n/a / normal | M_atm < M_sol | - | yes 10.94 | ✗/–/–/– | Disagree (**disputed**) |
|  |  |  |  |  |  |  | M_sol < M_atm | - | no |  |  |
| 59 | not reproducible | `2309.15901_CSD(1-sqrt6)` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 60 | not reproducible | `2401.17810_A_NO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 61 | not reproducible | `2401.17810_B_NO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 62 | not reproducible | `2401.17810_C_NO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 63 | not reproducible | `2401.17810_A_IO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 64 | not reproducible | `2401.17810_B_IO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 65 | not reproducible | `2401.17810_C_IO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 66 | not reproducible | `1910.03460_S4_W6` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 67 | not reproducible | `1910.03460_S4_3RHN` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 68 | not reproducible | `1910.03460_A4_2RHN` | C | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 69 | not reproducible | `1910.03460_A4_3RHN` | C | - | Not reproducible / Admitted | n/a / normal | M_atm < M_dec < M_sol | - | yes 10.06 | ✗/–/–/– | Disagree (**disputed**) |
|  |  |  |  |  |  |  | M_atm < M_sol < M_dec | - | yes 10.00 |  |  |
|  |  |  |  |  |  |  | M_dec < M_atm < M_sol | - | yes 11.09 |  |  |
|  |  |  |  |  |  |  | M_dec < M_sol < M_atm | - | no |  |  |
|  |  |  |  |  |  |  | M_sol < M_atm < M_dec | - | yes 9.91 |  |  |
|  |  |  |  |  |  |  | M_sol < M_dec < M_atm | - | no |  |  |
| 70 | not reproducible | `1812.05620_fit2` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 71 | not reproducible | `2212.10666-kN0_NO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 72 | not reproducible | `2212.10666-kN0_IO` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 73 | not reproducible | `2111.05674_IH` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 74 | not reproducible | `2111.05674_NH` | D | - | Not reproducible / Not reproducible | n/a / n/a | - | - | - | ✓/–/–/– | Agree |
| 75 | sample | `1906.02208` | D | R11 (re-fit) lean | Admitted / Admitted | normal / normal | M_A < M_B | no | n/r | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_B < M_A | yes [10.25, 10.50] | yes 10.34 |  |  |
| 76 | sample | `2107.04042_NO` | D | R12 (paper) | Admitted / Admitted | zero at tree level / zero at tree level | - | - | - | ✓/✓/–/– | Agree |
| 77 | sample | `2607.07865_I13` | A | R62 (paper) lean | Admitted / Admitted | normal / normal | M_atm < M_sol | yes [11.50, 11.75] (merged grid) | yes 11.75 | ✓/✓/✓/✓ | Agree |
|  |  |  |  |  |  |  | M_sol < M_atm | yes [11.50, 11.75] | yes 11.62 |  |  |

**Notes on agreeing cases.**

- Case 12: A5_VI M_atm<M_sol: 11.44 vs 11.41 (0.03 dex), inside tolerance.
- Case 18: A5_XIV M_sol<M_atm: atlas 10.28 on merged grid (coarse-only 10.31); blind 10.31. Inside tolerance.
- Case 40: I1: 0.03 dex differences in both orderings, inside tolerance.
- Case 52: 1812 fit1: both read the paper's y-parameters as effective (D's 'effective_params' reading); both drop m_ee under A7; M_s<M_a succeeds on both sides only through the refined pair (log ratio 1.0/1.125).
- Case 75: 1906.02208: atlas R11 is lean (low predictivity), re-fitted benchmark, natural-range g in [0.1,10] (registry R10), phase 2 only, so the atlas minimum is the coarse bracket [10.25, 10.5] at g = 1 (mass ratio 1.80); blind D (paper point, ratio fixed at 1.80) gives 10.34, inside the bracket. Ordering M_A<M_B: atlas 'fail' (g < 1 points), blind 'not realisable' (ratio fixed). Both non-success, counted as agreement; the ratio-class reading differs (registry R10 natural-range vs D's fixed ratio) and is recorded.
- Case 76: 2107.04042 NO: zero at tree level on both sides (Y proportional to a unitary matrix); no leptogenesis run on either side.
- Case 77: I13: atlas R62 is lean (fit cut), phase 2 only, so the atlas minimum is the coarse bracket [11.5, 11.75] in both orderings; blind A bisected 11.75 and 11.625, both inside the bracket. M_atm<M_sol succeeds on both sides only through the refined points 1.125/1.375.
- Not-reproducible cases 53, 54, 57, 59, 60–68, 70–74: both sides Not reproducible, with the same failing observables where both give them (53: Δm²21 −6.5%; 54: Δm²21 −7.5%, Δm²3l +7.7%; 57: δ 0.73° vs 0.50°, C notes a ±1-digit reading would admit, R1 rules ±½; 68: m2, m3 both 8.8% low, ratio right; 71–72: NO regions ~5× narrower, no IO point; 73: m_ee 1.5% vs 1%; 74: Δm²atm). Tree CP is n/a for them; where both sides comment on structure they agree (2401.17810: zero, Y ∝ unitary; 2212.10666: zero, degenerate M_R).

## 3. Disputed cases (to a third agent; labelled "disputed" until resolved)

Grouped by most likely cause. All three results (atlas, blind, third agent) are to be recorded in `gate4/comparison.json` under each case.

### (iv) search shortcut in the blind run (shard A)

**Case 50, `2607.07865_I12` (survivor; shard A).** Criteria in disagreement: ordering, min_M1.

- Diagnosis: Ordering M_atm<M_sol: atlas success on the merged grid only (pair log ratio 1.125/1.25, min 10^12.0; referee ruling (b) already flagged that R61's row minimum depends on the midpoint grid; coarse-only label 10^12.44 from M_sol<M_atm); blind A fail. Atlas R61 is re-fitted, but the benchmark is not the cause: eta at (log ratio 1.25, 10^12.0) is 5.760e-10 (atlas, re-fitted) vs 5.782e-10 (blind, paper point). Blind A's ratio point 1.25 evaluated 10^12.0 (fail) and then only integer log10 M1 (13.0, negative) and 13.75+: its stride-1 guard skipped 10^12.25 and 10^12.5, where the atlas finds 7.99e-10 and 7.94e-10. Diagnostic check (one solve set with shard A's own code and element P312, U_l, conj at the paper point): eta(10^12.25) = 8.06e-10, eta(10^12.5) = 8.11e-10, with eta(10^12.0) = 5.78e-10 > 0 below, so the ratio point succeeds with a clean bracket and the pair 1.125/1.25 succeeds at the paper point too. Minimum M1 for that ordering would then be about 10^12.0 (blind's 1.125 point: eta(10^12.0) = 6.22e-10, first success 12.0), matching the atlas. Most likely a blind-side error from the shortcut A disclosed (REPORT choice 5).
- Third agent should check: Recompute ratio point log(M_sol/M_atm) = 1.25 (and 1.125) of I12 at the paper point on the full 0.25 M1 grid, with the strict sign-change rule; confirm the pair 1.125/1.25 and bisect the minimum. Optionally repeat at the atlas re-fitted point. No effect on survival: split survivor via M_sol<M_atm on both sides; T_RH,min (8.7e11 GeV) comes from M_sol<M_atm, so mini-split fails either way.

### (ii) admission rule reading (referee ruling R4: unprinted U_l)

**Case 55, `2103.16311_localmin1` (not reproducible; shard C).** Criteria in disagreement: admission (tree CP, orderings and minimum M1 not comparable: atlas did not admit).

- Diagnosis: Atlas: Not reproducible under reproducer ruling R4 ('U_l of the local minima is not printed, so they cannot be rebuilt'). Blind C: Admitted (P=emt, U_l, Y, conj) by computing U_l itself from Y_e = Y5 - 3 Y45 (phi = 0.1) via Y_e Y_e^dag, checked against Eq. 51 at the global fit only; all Table 6 observables pass; tree CP normal; M_atm<M_sol success 10^10.56, M_sol<M_atm fail. Blind C also scanned the full ratio range 1e-3..1e3 ('no paper fixes a ratio range'), whereas the atlas's 2103.16311 global-fit row R07 uses the paper's natural range M_sol/M_atm in [1e-3, 1e-1] (M_sol<M_atm only) and fails phase 2 (sign); C's success is in the ordering the atlas range excludes.
- Third agent should check: (1) Does Appendix B print the charged-lepton inputs (phi and the Y_e couplings) at each local minimum, or did C carry phi = 0.1 over from the global fit? If printed, R4's factual premise fails and the case should be re-admitted and run; if not, the atlas stands. (2) Whether the natural ratio range of R07 applies to the local minima. Either way no survivor count changes: n_free = 22, low predictivity, lean mode, not counted.

**Case 56, `2103.16311_localmin2` (not reproducible; shard C).** Criteria in disagreement: admission (tree CP, orderings and minimum M1 not comparable: atlas did not admit).

- Diagnosis: As case 55 (local minimum 2). Blind C: Admitted, normal, M_atm<M_sol 10^10.56, M_sol<M_atm fail.
- Third agent should check: As case 55.

### (ii) admission rule reading (referee ruling R6: no quoted observables; missing input)

**Case 58, `2309.15901_CSD(1+sqrt6)` (not reproducible; shard C).** Criteria in disagreement: admission (tree CP, orderings and minimum M1 not comparable: atlas did not admit).

- Diagnosis: Atlas: Not reproducible under ruling R6 (only chi2 ~ 1.9 quoted, m_a not printed). Blind C: Admitted on chi2 alone after fitting the unprinted m_b to NuFIT 5.2 with SK (m_b = 2.293 meV, chi2 = 1.879; element U_l*, conj), reading beta = 1.2378 as beta/pi; C itself labels this 'AMBIGUOUS (chi2 only)'. Fitting a missing input lies outside PLAN Section 2's pre-listed convention set ('Nothing outside this set may be tried') and Section 2 admits on quoted observables, so the atlas reading looks the plan's. C's leptogenesis (tan beta = 5): M_atm<M_sol 10^10.94, M_sol<M_atm fail.
- Third agent should check: Confirm that admission on chi2 with a fitted m_b is outside Section 2 and R6. If so the atlas stands. No survivor impact (n_free 12, low predictivity, GUT-scale paper-fit; would be lean).

### (ii) admission rule reading (misprint / U_e: referee ruling R3)

**Case 69, `1910.03460_A4_3RHN` (not reproducible; shard C).** Criteria in disagreement: admission (tree CP, orderings and minimum M1 not comparable: atlas did not admit).

- Diagnosis: Atlas: Not reproducible (closest P213, no conj, U_l* fails s12, s13 by 12.9 deg, s23, delta). Reproducer ruling R3 records the diagnosis: the case passes only with U_e = 1, 'which changes the stated stabiliser', and misprints are never corrected. Blind C's encoder (m1910.py, A43) uses U_l = 1 (diagonal charged leptons) and admits uniquely (P=emt, U_l, Y, conj), with s12, delta and the Majorana phases passing only through a large tolerance (a) (quasi-degenerate spectrum; s12 0.289 vs 0.310, tol 0.056) computed as a per-input linear sum, not R1's joint-corner box. So the two sides agree on the physics (U_e = 1 reproduces; the stated U_e does not) and differ on whether U_e = 1 is the paper's model or a correction. C then ran the SM proxy (3DME, two ratios on a 0.5 grid): 4 of 6 orderings succeed (min 10^9.91 in M_sol<M_atm<M_dec).
- Third agent should check: Read 1910.03460's A4 3RHN section: is the charged-lepton fixed point / stabiliser stated so that U_e is non-trivial? If yes, atlas NR stands (R3). If the paper states diagonal charged leptons for this model, the atlas encoding is wrong and the case should be re-admitted; also recheck the tolerance (a) with joint corners (R1). No survivor impact either way: low predictivity (n_free 5) and SUSY 3RHN = SM proxy (no gravitino verdict), lean.

Causes not found: (i) different benchmark, (iii) sign-change/bracket rule or grid refinement (both sides apply the strict rule and the merged grid identically wherever both ran), (vi) unclear. For (v) genuine error: case 50 is most likely a blind-side error produced by the shortcut, (iv), confirmed by the diagnostic solve; no atlas-side computational error was found.

## 4. Other observations (not disagreements)

- Agreement on the survivors is nearly exact: 64 of the 68 orderings with a bisected minimum on both sides agree to 0.000 dex (the other 4 differ by 0.031). Both sides use the same validated solver (`mssm_dme.py`), the same grid and the same 1/32-dex bisection, so this tests the rebuild (Yukawa, element, ordering naming, rules), not the solver.
- Re-fitted rows reproduce the blind paper-point minima to 1/32 dex (e.g. R02, R03, R05 vs paper-fit R04: all 10^10.41). The re-fit moves η_B by well under the bisection step at these points (case 50: 0.002 dex in η at the point checked).
- Ordering-verdict fragilities flagged by the atlas (merged-grid-only successes R47, R52, R61, R62, R64; R46 coarse-only) are all reproduced by the blind runs except R61's (case 50).
- Case 75 (1906.02208): ratio-class reading differs (atlas natural-range g, blind fixed ratio), with no effect on any criterion here; recorded for the write-up.
