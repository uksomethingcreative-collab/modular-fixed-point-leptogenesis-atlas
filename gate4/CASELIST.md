# Gate 4 case list (blind cross-check, PLAN Section 8 item 4)

Built by the coordinator from models/registry.json and results/phase3/ (survivor status only). The blind agents get this list
(paper and case name only), not the set column or any result.

Survivors (split category, counted rows): 52 rows, 52 cases. Not reproducible: 22. Sample: population = the other 13 admitted cases in CENSUS order (census index as in pipeline/fit/fit.py); n = ceil(0.2 N) = 3; numpy default_rng(20261222).choice(N, n, replace=False) gives indices [0, 5, 12]. Convention-ambiguous rows (R59a, R59b) are not admitted and not in the list.

| # | Set | Paper | Case key |
|---|---|---|---|
| 1 | survivor | 2211.00654 | 2211.00654_CSD(1+sqrt6)_SK |
| 2 | survivor | 2211.00654 | 2211.00654_CSD(1-sqrt6)_SK |
| 3 | survivor | 2304.05958 | 2304.05958_CSD(1-sqrt6)_noSK |
| 4 | survivor | 2312.09010 | 2312.09010_natural |
| 5 | survivor | 2601.09598 | 2601.09598_S4p_A |
| 6 | survivor | 2601.09598 | 2601.09598_S4p_B |
| 7 | survivor | 2601.09598 | 2601.09598_A5_I |
| 8 | survivor | 2601.09598 | 2601.09598_A5_II |
| 9 | survivor | 2601.09598 | 2601.09598_A5_III |
| 10 | survivor | 2601.09598 | 2601.09598_A5_IV |
| 11 | survivor | 2601.09598 | 2601.09598_A5_V |
| 12 | survivor | 2601.09598 | 2601.09598_A5_VI |
| 13 | survivor | 2601.09598 | 2601.09598_A5_VII |
| 14 | survivor | 2601.09598 | 2601.09598_A5_VIII |
| 15 | survivor | 2601.09598 | 2601.09598_A5_IX |
| 16 | survivor | 2601.09598 | 2601.09598_A5_XI |
| 17 | survivor | 2601.09598 | 2601.09598_A5_XII |
| 18 | survivor | 2601.09598 | 2601.09598_A5_XIV |
| 19 | survivor | 2607.07865 | 2607.07865_N1 |
| 20 | survivor | 2607.07865 | 2607.07865_N2 |
| 21 | survivor | 2607.07865 | 2607.07865_N3 |
| 22 | survivor | 2607.07865 | 2607.07865_N4 |
| 23 | survivor | 2607.07865 | 2607.07865_N5 |
| 24 | survivor | 2607.07865 | 2607.07865_N6 |
| 25 | survivor | 2607.07865 | 2607.07865_N7 |
| 26 | survivor | 2607.07865 | 2607.07865_N8 |
| 27 | survivor | 2607.07865 | 2607.07865_N9 |
| 28 | survivor | 2607.07865 | 2607.07865_N10 |
| 29 | survivor | 2607.07865 | 2607.07865_N11 |
| 30 | survivor | 2607.07865 | 2607.07865_N12 |
| 31 | survivor | 2607.07865 | 2607.07865_N13 |
| 32 | survivor | 2607.07865 | 2607.07865_N14 |
| 33 | survivor | 2607.07865 | 2607.07865_N15 |
| 34 | survivor | 2607.07865 | 2607.07865_N16 |
| 35 | survivor | 2607.07865 | 2607.07865_N17 |
| 36 | survivor | 2607.07865 | 2607.07865_N18 |
| 37 | survivor | 2607.07865 | 2607.07865_N19 |
| 38 | survivor | 2607.07865 | 2607.07865_N20 |
| 39 | survivor | 2607.07865 | 2607.07865_N21 |
| 40 | survivor | 2607.07865 | 2607.07865_I1 |
| 41 | survivor | 2607.07865 | 2607.07865_I2 |
| 42 | survivor | 2607.07865 | 2607.07865_I3 |
| 43 | survivor | 2607.07865 | 2607.07865_I4 |
| 44 | survivor | 2607.07865 | 2607.07865_I5 |
| 45 | survivor | 2607.07865 | 2607.07865_I6 |
| 46 | survivor | 2607.07865 | 2607.07865_I7 |
| 47 | survivor | 2607.07865 | 2607.07865_I8 |
| 48 | survivor | 2607.07865 | 2607.07865_I9 |
| 49 | survivor | 2607.07865 | 2607.07865_I11 |
| 50 | survivor | 2607.07865 | 2607.07865_I12 |
| 51 | survivor | 2607.07865 | 2607.07865_I14 |
| 52 | survivor | 1812.05620 | 1812.05620_fit1 |
| 53 | not reproducible | 2211.00654 | 2211.00654_CSD(1-sqrt6)_noSK |
| 54 | not reproducible | 2312.09010 | 2312.09010_unrestricted |
| 55 | not reproducible | 2103.16311 | 2103.16311_localmin1 |
| 56 | not reproducible | 2103.16311 | 2103.16311_localmin2 |
| 57 | not reproducible | 1910.03460 | 1910.03460_B |
| 58 | not reproducible | 2309.15901 | 2309.15901_CSD(1+sqrt6) |
| 59 | not reproducible | 2309.15901 | 2309.15901_CSD(1-sqrt6) |
| 60 | not reproducible | 2401.17810 | 2401.17810_A_NO |
| 61 | not reproducible | 2401.17810 | 2401.17810_B_NO |
| 62 | not reproducible | 2401.17810 | 2401.17810_C_NO |
| 63 | not reproducible | 2401.17810 | 2401.17810_A_IO |
| 64 | not reproducible | 2401.17810 | 2401.17810_B_IO |
| 65 | not reproducible | 2401.17810 | 2401.17810_C_IO |
| 66 | not reproducible | 1910.03460 | 1910.03460_S4_W6 |
| 67 | not reproducible | 1910.03460 | 1910.03460_S4_3RHN |
| 68 | not reproducible | 1910.03460 | 1910.03460_A4_2RHN |
| 69 | not reproducible | 1910.03460 | 1910.03460_A4_3RHN |
| 70 | not reproducible | 1812.05620 | 1812.05620_fit2 |
| 71 | not reproducible | 2212.10666 | 2212.10666-kN0_NO |
| 72 | not reproducible | 2212.10666 | 2212.10666-kN0_IO |
| 73 | not reproducible | 2111.05674 | 2111.05674_IH |
| 74 | not reproducible | 2111.05674 | 2111.05674_NH |
| 75 | sample | 1906.02208 | 1906.02208 |
| 76 | sample | 2107.04042 | 2107.04042_NO |
| 77 | sample | 2607.07865 | 2607.07865_I13 |
