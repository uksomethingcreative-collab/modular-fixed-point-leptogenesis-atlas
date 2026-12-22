# Atlas registry (admission, de-duplication, pre-screen)

Written by the admissions registrar, 22 December 2026, with `pipeline/atlas/admission.py` (one uniform routine: PLAN Section 2 with A5-A7, readings R1-R13 of `referee/reproducer_rulings.md`), `admission_cases.py` (the cases, from the group modules' transcriptions) and `registry.py` (`python3 -m atlas.registry --build` from `pipeline/`). Machine-readable copy: `models/registry.json`; rows for the leptogenesis stage: `atlas.registry.ROWS`. No leptogenesis was run and no gate leptogenesis number was read.

*Results seen when written:* the reproducers' admission results, the rulings, gates 1-3 as summarised in PLAN amendments A1-A7; no leptogenesis result of any atlas model.

## Case table

Status: Admitted / Convention-ambiguous / Not reproducible / Out of scope / Census only (Pending: R7, not yet validated). Element: the passing element of the pre-listed set (P = charged-lepton permutation applied after U_l^dagger; conj = overall conjugation after the rotation; U_l* = the A5 element). Ratio: heavy-mass ratio class (PLAN Section 4). LP: low predictivity (>= 5 free real parameters, R11). Row: atlas row after de-duplication.

| # | Group | Paper | Case | Status | Element (passing) | RHN | Ratio | LP | Pre-screen | Labels | Row |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G1 | 2211.00654 | CSD(1+sqrt6), noSK fit | Admitted | P123, conj | 2 | free | no | non-zero | secondary fit of the same branch (R4): not a row; benchmark is 2211.00654_CSD(1+sqrt6)_SK | R01 (secondary fit) |
| 2 | G1 | 2211.00654 | CSD(1-sqrt6), noSK fit | Not reproducible (no element passes; closest P123, conj fails on dm21 (dev 0.065, tol 0.02), dm31 (dev 0.0445, tol 0.0351)) |  | 2 | free | no |  |  |  |
| 3 | G1 | 2211.00654 | CSD(1+sqrt6), SK fit | Admitted | P123, conj | 2 | free | no | non-zero |  | R01 |
| 4 | G1 | 2211.00654 | CSD(1-sqrt6), SK fit | Admitted | P123, conj | 2 | free | no | non-zero | benchmark inside the input box (R5; d met only through (a)); flagged (R4): the designated / lowest-chi2 fit of this branch fails admission | R02 |
| 5 | G1 | 2304.05958 | CSD(1-sqrt6), noSK fit | Admitted | P123, no conj | 2 | free | no | non-zero |  | R03 |
| 6 | G1 | 2304.05958 | CSD(1-sqrt6), SK fit | Admitted | P123, no conj | 2 | free | no | non-zero | secondary fit of the same branch (R4): not a row; benchmark is 2304.05958_CSD(1-sqrt6)_noSK | R03 (secondary fit) |
| 7 | G1 | 2312.09010 | natural fit (M_e diagonal, C7) | Admitted | P123, no conj | 2 | free | no | non-zero | paper-fit; GUT-scale (high-scale Yukawa, not run); M_e off-diagonals set to zero (C7); benchmark inside the input box (R5; d met only through (a)) | R04 |
| 8 | G1 | 2312.09010 | unrestricted fit (U_l-independent observables only: M_e not encoded) | Not reproducible (no element passes; closest P213, no conj fails on dm21 (dev 0.0753, tol 0.02), dm3l (dev 0.0772, tol 0.02)) |  | 2 | free | yes |  | paper-fit; GUT-scale |  |
| 9 | G1 | 2601.09598 | S4' case A | Admitted | P123, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_S4p_B | R05 |
| 10 | G1 | 2601.09598 | S4' case B | Admitted | P123, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_S4p_A, 2607.07865_N8 | R06 |
| 11 | G1 | 2103.16311 | best fit (Table 5) | Admitted | P123, conj, U_l* | 2 | natural-range [0.001, 0.1] | yes | non-zero | paper-fit; GUT-scale (high-scale Yukawa, not run); low predictivity (R11: 22); M_R off-diagonal dropped as in the paper (diagonal by assumption, R12) | R07 |
| 12 | G1 | 2103.16311 | local minimum 1 (Table 6) | Not reproducible (R4: U_l of the local minima is not printed, so they cannot be rebuilt) |  | 2 | free | yes |  |  |  |
| 13 | G1 | 2103.16311 | local minimum 2 (Table 6) | Not reproducible (R4: U_l of the local minima is not printed, so they cannot be rebuilt) |  | 2 | free | yes |  |  |  |
| 14 | G1 | 1910.03460 | S4 case B (Table 4) | Not reproducible (no element passes; closest P123, conj fails on d (dev 0.727, tol 0.5)) |  | 2 | free | no |  |  |  |
| 15 | G1 | 2309.15901 | CSD(1+sqrt6) | Not reproducible (R6: no observable quoted (only chi2 ~ 1.9) and m_a not printed) |  | 2 | free | yes |  | GUT-scale |  |
| 16 | G1 | 2309.15901 | CSD(1-sqrt6) | Not reproducible (R6: no fit point published) |  | 2 | free | yes |  | GUT-scale |  |
| 17 | G2 | 2103.02633 | SU(5) best fit (Eqs. 40-41) | Admitted | P123, no conj | 3 | fixed | yes | zero at tree level | paper-fit; GUT-scale (high-scale Yukawa, not run); low predictivity (5) | R08 |
| 18 | G2 | 1908.02770 | region | Admitted |  | 3 | fixed | yes | zero at tree level | low predictivity (5); region-validated; representative point is a reproducer choice; region-validated with the published NuFIT 4.0 tables (P3); provisional: NO minima 3.6-5.2% below the paper's "approx." values (see REGISTRY.md) | R09 |
| 19 | G2 | 2511.16348 | Model C (region) | Admitted |  | 3 | fixed | yes | zero at tree level | low predictivity (5); region-validated; representative point is a reproducer choice; region-validated with the published NuFIT tables (P3) | R10 |
| 20 | G3 | 1906.02208 | best fit (Table 3 BF) | Admitted | P123, conj | 2 | natural-range [0.1, 10.0] | yes | non-zero | low predictivity (5); benchmark inside the input box (R5; d met only through (a)) | R11 |
| 21 | G4 | 2107.04042 | NO fit (Table V) | Admitted | P123, conj | 3 | fixed | yes | zero at tree level | low predictivity (5) | R12 |
| 22 | G4 | 2107.04042 | IO fit (Table V) | Admitted | P123, conj | 3 | fixed | yes | zero at tree level | low predictivity (5); benchmark inside the input box (R5; dm21 met only through (a)) | R13 |
| 23 | G4 | 2401.17810 | case A, NO (Table 3, as printed) | Not reproducible (no element passes; closest P231, conj fails on s12 (dev 14.5, tol 0.5), s23 (dev 31.8, tol 0.5), s13 (dev 32.7, tol 0.5), d (dev 2.65, tol 0.983), alpha (dev 13.8, tol 0.207), mbb (dev 0.58, tol 0.0116), H21 (dev 0.579, tol 0.01), H31 (dev 0.231, tol 0.01)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 24 | G4 | 2401.17810 | case B, NO (Table 3, as printed) | Not reproducible (no element passes; closest P231, conj fails on s23 (dev 3.15, tol 0.5), s13 (dev 2.28, tol 0.5), d (dev 26.2, tol 0.941), alpha (dev 9.1, tol 0.541), mbb (dev 8.64, tol 0.205), H21 (dev 0.512, tol 0.0126), H31 (dev 1.08, tol 0.0492)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 25 | G4 | 2401.17810 | case C, NO (Table 3, as printed) | Not reproducible (no element passes; closest P213, no conj fails on s12 (dev 7.52, tol 0.5), s23 (dev 20.2, tol 0.5), s13 (dev 24, tol 0.5), d (dev 13, tol 0.832), alpha (dev 0.459, tol 0.0645), mbb (dev 0.197, tol 0.058), H21 (dev 0.337, tol 0.0117), H31 (dev 0.669, tol 0.01)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 26 | G4 | 2401.17810 | case A, IO (Table 3, as printed) | Not reproducible (no element passes; closest P213, no conj fails on s23 (dev 4.44, tol 0.5), s13 (dev 26.7, tol 0.5), d (dev 32.4, tol 0.992), alpha (dev 16.5, tol 0.353), mbb (dev 0.523, tol 0.01), H21 (dev 0.209, tol 0.01), H31 (dev 0.258, tol 0.01)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 27 | G4 | 2401.17810 | case B, IO (Table 3, as printed) | Not reproducible (no element passes; closest P123, conj fails on s12 (dev 6.57, tol 0.5), s23 (dev 4.57, tol 0.5), s13 (dev 26.7, tol 0.5), d (dev 33.6, tol 0.665), alpha (dev 12.4, tol 0.242), mbb (dev 0.0973, tol 0.0146), H21 (dev 0.608, tol 0.0152), H31 (dev 1.3, tol 0.0299)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 28 | G4 | 2401.17810 | case C, IO (Table 3, as printed) | Not reproducible (no element passes; closest P132, no conj fails on s23 (dev 2.02, tol 0.5), s13 (dev 3.67, tol 0.5), d (dev 84.5, tol 1.09), alpha (dev 1.66, tol 0.0306), mbb (dev 0.546, tol 0.01), H21 (dev 1.59, tol 0.02), H31 (dev 0.169, tol 0.01)) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | low predictivity (5) |  |
| 29 | G5 | 1910.03460 | S4_A | Admitted | P132, conj | 2 | free | no | non-zero |  | R14 |
| 30 | G5 | 1910.03460 | S4_C | Out of scope (R8: tau_e = -1 is a cusp (SCOPE excludes cusps) (routine verdict: Admitted)) | P123, conj | 2 | free | no |  |  |  |
| 31 | G5 | 1910.03460 | S4_W6 | Not reproducible (no element passes; closest P123, no conj fails on s12 (dev 29.8, tol 0.5), s13 (dev 3.74, tol 0.5), s23 (dev 8.06, tol 0.5), d (dev 51.8, tol 0.5), m2 (dev 3.24, tol 0.01), m3 (dev 3.89, tol 0.01)) |  | 2 | free | yes |  | low predictivity (5) |  |
| 32 | G5 | 1910.03460 | S4_3RHN | Not reproducible (no element passes; closest P231, no conj fails on s12 (dev 10.9, tol 0.5), s13 (dev 38.2, tol 0.5), s23 (dev 20.2, tol 0.5), d (dev 19.7, tol 0.5), m1 (dev 5.68, tol 0.01), m2 (dev 2.68, tol 0.0127), m3 (dev 0.939, tol 0.01)) |  | 3 | free | yes |  | low predictivity (5) |  |
| 33 | G5 | 1910.03460 | A4_2RHN | Not reproducible (no element passes; closest P132, conj fails on m2 (dev 0.0876, tol 0.01), m3 (dev 0.0877, tol 0.01)) |  | 2 | free | yes |  | low predictivity (5) |  |
| 34 | G5 | 1910.03460 | A4_3RHN | Not reproducible (no element passes; closest P213, no conj, U_l* fails on s12 (dev 9.26, tol 5.97), s13 (dev 12.9, tol 0.5), s23 (dev 4.96, tol 0.5), d (dev 56.5, tol 8.79)) |  | 3 | free | yes |  | low predictivity (5) |  |
| 35 | G6 | 2601.09598 | S4p_C | Out of scope (R8: tau_sol = 2 (or 0) is a cusp (routine verdict: Admitted)) | P123, conj | 2 | free | no |  |  |  |
| 36 | G6 | 2601.09598 | S4p_D | Out of scope (R8: tau_sol = 2 (or 0) is a cusp (routine verdict: Admitted)) | P123, conj | 2 | free | no |  |  |  |
| 37 | G7 | 2601.09598 | A5 case I | Admitted | P231, conj | 2 | free | no | non-zero |  | R15 |
| 38 | G7 | 2601.09598 | A5 case II | Admitted | P213, conj | 2 | free | no | non-zero |  | R16 |
| 39 | G7 | 2601.09598 | A5 case III | Admitted | P213, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_VII | R17 |
| 40 | G7 | 2601.09598 | A5 case IV | Admitted | P312, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_VI | R18 |
| 41 | G7 | 2601.09598 | A5 case V | Admitted | P213, conj | 2 | free | no | non-zero |  | R19 |
| 42 | G7 | 2601.09598 | A5 case VI | Admitted | P321, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_IV | R20 |
| 43 | G7 | 2601.09598 | A5 case VII | Admitted | P321, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_III | R21 |
| 44 | G7 | 2601.09598 | A5 case VIII | Admitted | P312, conj | 2 | free | no | non-zero |  | R22 |
| 45 | G7 | 2601.09598 | A5 case IX | Admitted | P231, conj | 2 | free | no | non-zero |  | R23 |
| 46 | G7 | 2601.09598 | A5 case X | Admitted | P321, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_XIII | R24 |
| 47 | G7 | 2601.09598 | A5 case XI | Admitted | P123, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_XII | R25 |
| 48 | G7 | 2601.09598 | A5 case XII | Admitted | P132, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_XI | R26 |
| 49 | G7 | 2601.09598 | A5 case XIII | Admitted | P312, conj | 2 | free | no | non-zero | mirror pair: 2601.09598_A5_X | R27 |
| 50 | G7 | 2601.09598 | A5 case XIV | Admitted | P132, conj | 2 | free | no | non-zero |  | R28 |
| 51 | G8 | 2607.07865 | N1 | Admitted | P321, conj, U_l* | 2 | free | no | non-zero | mirror pair: 2607.07865_N2 | R29 |
| 52 | G8 | 2607.07865 | N2 | Admitted | P321, conj, U_l* | 2 | free | no | non-zero | mirror pair: 2607.07865_N1 | R30 |
| 53 | G8 | 2607.07865 | N3 | Admitted | P312, conj, U_l* | 2 | free | no | non-zero | mirror pair: 2607.07865_N4 | R31 |
| 54 | G8 | 2607.07865 | N4 | Admitted | P312, conj, U_l* | 2 | free | no | non-zero | mirror pair: 2607.07865_N3 | R32 |
| 55 | G8 | 2607.07865 | N5 | Admitted | P321, conj, U_l* | 2 | free | no | non-zero |  | R33 |
| 56 | G8 | 2607.07865 | N6 | Admitted | P321, conj, U_l* | 2 | free | no | non-zero |  | R34 |
| 57 | G8 | 2607.07865 | N7 | Admitted | P321, conj + P321, conj, U_l* (one Yhat class) | 2 | free | no | non-zero |  | R35 |
| 58 | G8 | 2607.07865 | N8 | Admitted | P321, conj, U_l* | 2 | free | no | non-zero | mirror pair: 2601.09598_S4p_B | R36 |
| 59 | G8 | 2607.07865 | N9 | Admitted | P132, conj | 2 | free | no | non-zero |  | R37 |
| 60 | G8 | 2607.07865 | N10 | Admitted | P312, conj | 2 | free | no | non-zero |  | R38 |
| 61 | G8 | 2607.07865 | N11 | Admitted | P312, conj | 2 | free | no | non-zero |  | R39 |
| 62 | G8 | 2607.07865 | N12 | Admitted | P231, conj, U_l* | 2 | free | no | non-zero |  | R40 |
| 63 | G8 | 2607.07865 | N13 | Admitted | P231, conj, U_l* | 2 | free | no | non-zero |  | R41 |
| 64 | G8 | 2607.07865 | N14 | Admitted | P231, conj, U_l* | 2 | free | no | non-zero | benchmark inside the input box (R5; d met only through (a)) | R42 |
| 65 | G8 | 2607.07865 | N15 | Admitted | P213, conj, U_l* | 2 | free | no | non-zero |  | R43 |
| 66 | G8 | 2607.07865 | N16 | Admitted | P132, conj | 2 | free | no | non-zero |  | R44 |
| 67 | G8 | 2607.07865 | N17 | Admitted | P132, conj | 2 | free | no | non-zero |  | R45 |
| 68 | G8 | 2607.07865 | N18 | Admitted | P123, conj | 2 | free | no | non-zero |  | R46 |
| 69 | G8 | 2607.07865 | N19 | Admitted | P312, conj | 2 | free | no | non-zero |  | R47 |
| 70 | G8 | 2607.07865 | N20 | Admitted | P312, conj | 2 | free | no | non-zero |  | R48 |
| 71 | G8 | 2607.07865 | N21 | Admitted | P123, conj | 2 | free | no | non-zero |  | R49 |
| 72 | G8 | 2607.07865 | I1 | Admitted | P132, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12, d met only through (a)); mirror pair: 2607.07865_I2 | R50 |
| 73 | G8 | 2607.07865 | I2 | Admitted | P213, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12 met only through (a)); mirror pair: 2607.07865_I1 | R51 |
| 74 | G8 | 2607.07865 | I3 | Admitted | P213, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12 met only through (a)) | R52 |
| 75 | G8 | 2607.07865 | I4 | Admitted | P132, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; mirror pair: 2607.07865_I5 | R53 |
| 76 | G8 | 2607.07865 | I5 | Admitted | P123, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12, d met only through (a)); mirror pair: 2607.07865_I4 | R54 |
| 77 | G8 | 2607.07865 | I6 | Admitted | P231, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12, d met only through (a)); mirror pair: 2607.07865_I8 | R55 |
| 78 | G8 | 2607.07865 | I7 | Admitted | P132, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12, d met only through (a)); mirror pair: 2607.07865_I11 | R56 |
| 79 | G8 | 2607.07865 | I8 | Admitted | P213, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; mirror pair: 2607.07865_I6 | R57 |
| 80 | G8 | 2607.07865 | I9 | Admitted | P213, conj, U_l*; excluded as CP conjugate: P213, no conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb | R58 |
| 81 | G8 | 2607.07865 | I10 | Convention-ambiguous | P123, no conj, U_l* / P132, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; s12, d met only through (a)) | R59b |
| 82 | G8 | 2607.07865 | I11 | Admitted | P213, conj, U_l* | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; mirror pair: 2607.07865_I7 | R60 |
| 83 | G8 | 2607.07865 | I12 | Admitted | P312, conj | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; d met only through (a)) | R61 |
| 84 | G8 | 2607.07865 | I13 | Admitted | P132, conj | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; d met only through (a)); mirror pair: 2607.07865_I14 | R62 |
| 85 | G8 | 2607.07865 | I14 | Admitted | P321, conj | 2 | free | no | non-zero | paper inconsistency (A7): dropped mbb; benchmark inside the input box (R5; d met only through (a)); mirror pair: 2607.07865_I13 | R63 |
| 86 | G9 | 1812.05620 | Table V fit 1 | Admitted | P123, no conj + P132, conj (one Yhat class) | 2 | free | no | flavoured only | modulus + flavon tier; ratio free (R10); natural point M_a/M_s ~ 1e-3 (label); paper inconsistency (A7): dropped mbb | R64 |
| 87 | G9 | 1812.05620 | Table V fit 2 | Not reproducible (no element passes; closest P132, conj fails on s12 (dev 3.66, tol 1.46), s13 (dev 7.85, tol 0.5), dm21 (dev 0.738, tol 0.0405), m2 (dev 0.488, tol 0.0382), sum (dev 0.0714, tol 0.01)) |  | 2 | free | no | flavoured only (reproducer) | modulus + flavon tier; ratio free (R10); natural point M_a/M_s ~ 1e-3 (label); paper inconsistency (A7): dropped mbb |  |
| 88 | G9 | 2511.16348 | Model B | Pending (R7) (R7: region-validated; must reproduce Figs. 3-4 (not done); zero at tree level) |  | 3 | fixed | yes | zero at tree level (reproducer; Dirac P23) | modulus + flavon tier; low predictivity (5); region-validated |  |
| 89 | G10 | 2212.10666 | k_N = 0, NO (region) | Not reproducible (R7: ranges not reproduced (NO regions ~5x narrower; no IO point)) |  | 3 | fixed | no | zero at tree level (degenerate) | region-validated; exactly degenerate heavy states (zero at tree level) |  |
| 90 | G10 | 2212.10666 | k_N = 0, IO (region) | Not reproducible (R7: ranges not reproduced (NO regions ~5x narrower; no IO point)) |  | 3 | fixed | no | zero at tree level (degenerate) | region-validated; exactly degenerate heavy states (zero at tree level) |  |
| 91 | G11 | 2111.05674 | IH benchmark (Table V) | Not reproducible (no element passes; closest P123, conj fails on mbb (dev 0.0149, tol 0.01)) |  | 2 | free | yes |  | extended sector (DM X_R, gauged B-L); low predictivity (16): lean mode; indicative row; run as 2RHN (2DME); M1 = lightest active state (R13); Z'/B-L washout not modelled (R13); alpha21 not matched (flag, R2) |  |
| 92 | G11 | 2111.05674 | NH benchmark (Table IV) | Not reproducible (no element passes; closest P123, conj, U_l* fails on s13 (dev 0.584, tol 0.5), d (dev 4.81, tol 0.907), datm (dev 0.675, tol 0.0643), dm21 (dev 0.0247, tol 0.02), sum (dev 0.248, tol 0.0207), mbb (dev 0.149, tol 0.0212)) |  | 2 | free | yes |  | extended sector (DM X_R, gauged B-L); low predictivity (16): lean mode; indicative row; run as 2RHN (2DME); M1 = lightest active state (R13); Z'/B-L washout not modelled (R13); alpha21 not matched (flag, R2) |  |
| 93 | census | 2511.16348 | Model A | Census only (non-viable in its own paper (Sec. IV B)) |  | 3 | free | no |  |  |  |

## Counts

**Cases** (93 entries; the census's 81 cases with separately printed fits and branches listed individually): Admitted 65, Census only 1, Convention-ambiguous 1, Not reproducible 22, Out of scope 3, Pending (R7) 1.

**Rows** (65 after de-duplication): Admitted 63, Convention-ambiguous 2.
By pre-screen: Admitted / flavoured only: 1, Admitted / non-zero: 57, Admitted / zero at tree level: 5, Convention-ambiguous / non-zero: 2.
**Rows to run** (Admitted, not zero at tree level): **58**; plus 2 convention-ambiguous rows that PLAN Section 2 says are run and reported but never counted as survivors.

| Group | Rows | Rows to run |
|---|---|---|
| G1 | 7 | 7 |
| G2 | 3 | 0 |
| G3 | 1 | 1 |
| G4 | 2 | 0 |
| G5 | 1 | 1 |
| G7 | 14 | 14 |
| G8 | 36 | 34 |
| G9 | 1 | 1 |

## Rows

| Row | Members | Status | RHN | Ratio | SUSY (tan beta) | Pre-screen | Run |
|---|---|---|---|---|---|---|---|
| R01 | 2211.00654_CSD(1+sqrt6)_SK | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R02 | 2211.00654_CSD(1-sqrt6)_SK | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R03 | 2304.05958_CSD(1-sqrt6)_noSK | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R04 | 2312.09010_natural | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R05 | 2601.09598_S4p_A | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R06 | 2601.09598_S4p_B | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R07 | 2103.16311 | Admitted | 2 | natural-range [0.001, 0.1] | yes (10.0) | non-zero | yes |
| R08 | 2103.02633 | Admitted | 3 | fixed | yes (5.0) | zero at tree level | no |
| R09 | 1908.02770 | Admitted | 3 | fixed | yes (10.0) | zero at tree level | no |
| R10 | 2511.16348-C | Admitted | 3 | fixed | yes (10.0) | zero at tree level | no |
| R11 | 1906.02208 | Admitted | 2 | natural-range [0.1, 10.0] | yes (10.0) | non-zero | yes |
| R12 | 2107.04042_NO | Admitted | 3 | fixed | yes (10.0) | zero at tree level | no |
| R13 | 2107.04042_IO | Admitted | 3 | fixed | yes (10.0) | zero at tree level | no |
| R14 | 1910.03460_S4_A | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R15 | 2601.09598_A5_I | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R16 | 2601.09598_A5_II | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R17 | 2601.09598_A5_III | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R18 | 2601.09598_A5_IV | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R19 | 2601.09598_A5_V | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R20 | 2601.09598_A5_VI | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R21 | 2601.09598_A5_VII | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R22 | 2601.09598_A5_VIII | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R23 | 2601.09598_A5_IX | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R24 | 2601.09598_A5_X | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R25 | 2601.09598_A5_XI | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R26 | 2601.09598_A5_XII | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R27 | 2601.09598_A5_XIII | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R28 | 2601.09598_A5_XIV | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R29 | 2607.07865_N1 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R30 | 2607.07865_N2 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R31 | 2607.07865_N3 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R32 | 2607.07865_N4 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R33 | 2607.07865_N5 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R34 | 2607.07865_N6 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R35 | 2607.07865_N7 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R36 | 2607.07865_N8 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R37 | 2607.07865_N9 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R38 | 2607.07865_N10 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R39 | 2607.07865_N11 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R40 | 2607.07865_N12 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R41 | 2607.07865_N13 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R42 | 2607.07865_N14 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R43 | 2607.07865_N15 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R44 | 2607.07865_N16 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R45 | 2607.07865_N17 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R46 | 2607.07865_N18 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R47 | 2607.07865_N19 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R48 | 2607.07865_N20 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R49 | 2607.07865_N21 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R50 | 2607.07865_I1 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R51 | 2607.07865_I2 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R52 | 2607.07865_I3 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R53 | 2607.07865_I4 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R54 | 2607.07865_I5 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R55 | 2607.07865_I6 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R56 | 2607.07865_I7 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R57 | 2607.07865_I8 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R58 | 2607.07865_I9 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R59a | 2607.07865_I10 | Convention-ambiguous | 2 | free | yes (10.0) | non-zero | if ambiguous |
| R59b | 2607.07865_I10 | Convention-ambiguous | 2 | free | yes (10.0) | non-zero | if ambiguous |
| R60 | 2607.07865_I11 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R61 | 2607.07865_I12 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R62 | 2607.07865_I13 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R63 | 2607.07865_I14 | Admitted | 2 | free | yes (10.0) | non-zero | yes |
| R64 | 1812.05620_fit1 | Admitted | 2 | free | yes (5.0) | flavoured only | yes |

## De-duplication (P2, R9)

Corrected `dedup.same_fit` (per-family floors), structure compared first; all pairs of admitted and convention-ambiguous Yhat classes (benchmark Yhat). Earlier class assignments discarded.

- Merged (same structure and same fit): none.
- Same fit but different structure (never merged, R9): 2312.09010_natural ~ 2607.07865_N8 (0.34).
- Mirror pairs (mu<->tau swap plus CP conjugation within the 1%% tolerance; listed, never merged): 2601.09598_S4p_A / 2601.09598_S4p_B (0.33); 2601.09598_S4p_B / 2607.07865_N8 (0.89); 2601.09598_A5_III / 2601.09598_A5_VII (0.84); 2601.09598_A5_IV / 2601.09598_A5_VI (0.00); 2601.09598_A5_X / 2601.09598_A5_XIII (0.95); 2601.09598_A5_XI / 2601.09598_A5_XII (0.29); 2607.07865_N1 / 2607.07865_N2 (0.44); 2607.07865_N3 / 2607.07865_N4 (0.82); 2607.07865_I1 / 2607.07865_I2 (0.28); 2607.07865_I4 / 2607.07865_I5 (0.51); 2607.07865_I6 / 2607.07865_I8 (0.29); 2607.07865_I7 / 2607.07865_I11 (0.70); 2607.07865_I13 / 2607.07865_I14 (0.05).
- Near-mirror (1-5x the tolerance; for information): 2211.00654_CSD(1+sqrt6)_SK / 2304.05958_CSD(1-sqrt6)_noSK (1.3); 2211.00654_CSD(1+sqrt6)_SK / 2312.09010_natural (1.4); 2211.00654_CSD(1+sqrt6)_SK / 2601.09598_S4p_A (2.7); 2211.00654_CSD(1+sqrt6)_SK / 2607.07865_N8 (1.5); 2211.00654_CSD(1-sqrt6)_SK / 2601.09598_S4p_B (3.4); 2211.00654_CSD(1-sqrt6)_SK / 2607.07865_N7 (3.1); 2304.05958_CSD(1-sqrt6)_noSK / 2601.09598_S4p_B (2.0); 2304.05958_CSD(1-sqrt6)_noSK / 2607.07865_N7 (2.5); 2312.09010_natural / 2601.09598_S4p_B (1.2); 2312.09010_natural / 2607.07865_N7 (1.5); 2601.09598_S4p_A / 2607.07865_N7 (1.5); 2601.09598_A5_II / 2601.09598_A5_IX (2.4); 2607.07865_N5 / 2607.07865_N6 (1.1); 2607.07865_N7 / 2607.07865_N8 (1.4); 2607.07865_N14 / 2607.07865_N15 (1.4); 2607.07865_N18 / 2607.07865_N19 (3.8); 2607.07865_N20 / 2607.07865_N21 (1.8); 2607.07865_I9 / 2607.07865_I10 (2.1).

## Gate-1 check (A5 cases I-IX under A5)

| Case | Unique | Same element as gate 1 | Element | Smallest worst dev/tol of a new (U_l*) element |
|---|---|---|---|---|
| I | True | True | P231, conj | 53 |
| II | True | True | P213, conj | 125 |
| III | True | True | P213, conj | 254 |
| IV | True | True | P312, conj | 48 |
| V | True | True | P213, conj | 126 |
| VI | True | True | P321, conj | 203 |
| VII | True | True | P321, conj | 254 |
| VIII | True | True | P312, conj | 73 |
| IX | True | True | P231, conj | 307 |

## How the routine reads the plan (registrar's mechanical choices)

1. **Comparison variables.** Angles are compared as theta_ij in degrees whatever form is printed (sin^2, degrees, sin);
   delta circularly in degrees; masses, Sigma, m_bb and mass ratios relatively. Tolerance (b): 0.5 deg; 1%; and 2% for
   squared-mass quantities (Delta m^2 and Delta m^2 ratios), the image of 1% on a mass (the plan names masses, not
   Delta m^2). (c) is mapped into the same variable.
2. **(a), all inputs together (R1).** Only the printed best-fit parameters are varied (alignments fixed by the modular
   forms, residual-symmetry U_l and printed fitted U_l are held fixed): 3^n grid (n <= 6), 2^n corners (7-12),
   bounded optimisation (n > 12, 2111.05674). Box points that change the mass ordering are excluded (the PDG labels
   change meaning there), as G4 did.
3. **Not tested:** observables identical to an input (m_ee = m_b in 2211.00654, 2304.05958, 2312.09010), splittings
   used to fix an unprinted scale (1812.05620's Delta m^2_31 and m3), m1 = 0 of 2RHN models, Majorana phases and chi^2
   (R2; recorded in `registry.json`).
4. **CP-conjugate exclusion (CONVENTIONS "the paper's delta itself, not its CP conjugate").** When two passing
   elements give exactly CP-conjugate Yhat, the one farther from the quoted delta is excluded. Used once: 2607.07865 I9.
5. **R5 benchmark.** When the passing element meets some observable only through (a), the benchmark is the box point
   minimising the largest deviation / max((c), (b)) (seeded differential evolution, then Nelder-Mead and Powell).
   Cases: 2211.00654 CSD(1-sqrt6) SK, 2312.09010 natural, 1906.02208, 2107.04042 IO, 2607.07865 N14, I1-I3, I5-I7,
   I10, I12-I14 (`bench_params` in registry.json). For G8b these differ from the reproducer's `BENCH` by at most a
   few 1e-3 in each input; Yhat distances 0.2-3.4 x tolerance.
6. **A7** is evaluated only for an observable that fails under every element and only through a relation that is
   model independent and uses the paper's own printed numbers over their rounding: G8b IO m_ee (Eq. 4.14 with the
   paper's s12, s13, m1, m2, beta; 13 cases below the IO bound, I12 at 16.15-16.32 against 16.8) and 1812.05620 m_ee
   (|s12^2 c13^2 m2 +- s13^2 m3| = 1.48 or 3.73 meV against 2.587, for either sign reading of the printed
   alpha23 = 180 deg).
7. **Several printed fits (R4).** Run as separate entries; the branch's row is the designated fit if admitted, else
   the lowest-chi^2 admitted one; other admitted fits are "secondary fit" (not rows). 2211.00654 CSD(1-sqrt6) is
   flagged (its better no-SK fit fails on Delta m^2_21, 6.5% against 2%, as printed: R3).
8. **2312.09010 unrestricted fit:** M_e is not encoded; only the U_l-independent splittings were tested. They fail
   under every element (7.5% and 7.7% against 2%), which settles the verdict whatever U_l is.

## Disagreements with the reproducers (uniform routine against the reproducer's verdict as ruled)

- **2111.05674 IH: Not reproducible** (reproducer: Admitted; ruled acceptable under R5). At the printed point m_ee is
  46.79 meV against 47.5 (1.49%); the true input-box spread of m_ee is (a) = 0.57% (differential evolution over all
  16 inputs), (c) = 0.11%, so the tolerance is 1% (b). The reproducer admitted it because one point inside the input
  box reproduces every observable within (b) (best: 0.93 x tolerance). That is an existential reading of R5 ("any
  point of the box is the paper's best fit"). Applied uniformly it would also admit 1910.03460 B (best box point
  0.69 x tolerance), which R1 states fails, and for 2111.05674 IH the U_l* element also reaches 0.94 (so it would
  then need a class check). The uniform test is therefore made at the printed point, as R1 does. G11 has no row.
- **2607.07865 I10: Convention-ambiguous** (reproducer: unique). Under R2 the Majorana phase beta no longer decides.
  At the printed point I10 is badly conditioned (theta12 = 20.0 deg against 33.7 deg; delta 52-70 deg off), and two
  elements, P123 no conj U_l* and P132 conj U_l* (a mu<->tau-plus-conjugation pair, theta23 = 45 deg), pass only
  through (a) (theta12: 21 deg, delta: 84 deg). Their Yhat classes differ, so both are rows (R59a, R59b), run and
  reported, never survivors. For information: only P132 conj U_l* (the reproducer's element) can reproduce every
  observable at a point of the box (0.01 x tolerance against 7.3 for the other).
- **2607.07865 I9: Admitted, but only through item 4** (the exact CP conjugate, P213 no conj U_l*, also passes
  through (a): delta spread 117 deg over the box). The reproducer's uniqueness came from beta.
- Not verdict changes, but different from the reproducers' notes: with the corrected `same_fit` and structure first
  (R9), no two admitted cases merge. 2304.05958 and 2312.09010 natural share a structure but are 1.75 x tolerance
  apart (G1 had 0.9 with the old floors), so they are separate rows, and no class mixes GUT-scale and low-scale
  members. 2312.09010 natural and 2607.07865 N8 have the same Yhat (0.34) but different structures: separate rows,
  noted. G1's "alpha" and "beta" classes no longer exist as merges (different structures).

Every other case agrees with its reproducer as amended by the rulings: G1 7 rows, G2 3 (zero at tree level), G3 1,
G4 2 (zero), G5 1 (S4_A), G6 0 (cusps), G7 14, G8a 21, G8b 13 + 1 convention-ambiguous, G9 1 (+ Model B pending),
G10 0, G11 0. The passing element is the reproducer's in every admitted case (A5 I-IX: gate-1 table above).

## P3: G2 region validation with the published NuFIT tables

Tables: NuFIT 4.0 (arXiv:1811.05487, Table 1) and NuFIT 6.0 (arXiv:2410.05380, Table 1), both with and without
SK-atm; files and SHA-256 in `papers/MANIFEST.md` (`papers/nufit/`). Neither paper says which variant it used, so
both are shown. Scan: the TM1 parametrisation of `g2_g3` (theta_R, alpha_1, alpha_2, Delta m^2_21, Delta m^2_3l) with
the sum-rule root found for each ordering, every point rebuilt as a matrix, accepted inside the 3 sigma box (with
and without the delta range), extremes refined by constrained minimisation. Scratch: `/tmp/registrar/s/region.py`.

| Quantity (eV) | Paper | NuFIT 4.0 no SK | NuFIT 4.0 SK | NuFIT 6.0 IC19 no SK | NuFIT 6.0 IC24 SK |
|---|---|---|---|---|---|
| 1908.02770 Eq. (53), NO min m_lightest | ~0.025 | 0.0237 | 0.0240 | | |
| NO min m_ee | ~0.021 | 0.0202 | 0.0203 | | |
| IO min m_lightest | ~0.026 | 0.0264 | 0.0272 | | |
| IO min m_ee | ~0.029 | 0.0277 | 0.0278 | | |
| 2511.16348 C, Fig. 3, NO min m_lightest | ~0.025 (read) | | | 0.0246 | 0.0245 |
| NO min m_ee | ~0.021 (read) | | | 0.0207 | 0.0206 |
| IO min m_lightest | ~0.031 (read) | | | 0.0312 | 0.0330 |
| IO min m_ee | ~0.030 (read) | | | 0.0289 | 0.0293 |
| Fig. 4: IO above 0.112; part of NO below | as stated | | | IO min Sigma 0.147; NO min 0.106 | 0.151; 0.106 |

(The delta range changes none of these by more than 0.2%.) Figure values were read off the rendered Fig. 3 with
+-0.03 in log10 (about 7%).
- **2511.16348 Model C: reproduced** within the reading precision with either NuFIT 6.0 variant. Admitted
  (region-validated).
- **1908.02770: provisional.** With the published tables the rebuild sits 3.6-5.2% below the paper's NO values and
  1.4-4.8% from its IO values; the printed "approx. 0.025" carries a rounding of 2%. The deviations are as large as
  with the ranges typed from memory, so the table source was not the cause. Most are on the side expected when the
  paper's minima come from random sampling (the paper's minima are higher), but no rule fixes a tolerance for
  region end points. Kept as Admitted (region-validated, provisional); it is zero at tree level, so no run depends
  on it.

## R7: 2511.16348 Model B (still pending)

A first scan of Eq. (41) against NuFIT 6.0 (constrained minimisation from random starts, scratch
`/tmp/registrar/s/modelB2.py`) gives NO min m_lightest 0.0048 eV and min m_ee 0.0051 eV, close to Fig. 3 (about 0.005
and 0.0054). But it also finds a quasi-degenerate NO branch (m_lightest up to 0.27-0.80 eV, near b2 = 0) that Fig. 3
does not show, and the search found no IO point, whereas Fig. 3 shows an IO curve (m_lightest about 0.015-0.033 eV).
The region is therefore not validated; the case stays pending (zero at tree level either way).

## Open questions

1. **Existential reading of R5.** Should admission be tested at the printed point (as here, and as R1 implies for
   1910.03460 B) or at the best point of the input box (which the 2111.05674 IH ruling implies)? The two readings
   differ for 2111.05674 IH, 1910.03460 B and 2607.07865 I10. A ruling (or amendment) is needed; the registry
   follows the printed-point reading.
2. **Region end-point tolerance** (1908.02770, and Model B when done): no rule exists. Proposed: the paper's own
   rounding, or the figure-reading precision, plus 1%.
3. **I10's two rows** are mirror images that will give opposite-sign flavour effects; they are run and reported as
   convention-ambiguous. Confirm.
4. **2304.05958 / 2312.09010 natural** are one structure with fits 1.75 x tolerance apart: two grouped rows. If a
   later re-fit merges them, the plan is silent on a mixed GUT-scale / low-scale class (R9).
5. **Model B (R7)** needs a finished region scan (IO not found; an extra quasi-degenerate NO branch).
6. Squared-mass tolerance of 2% (item 1) is a registrar reading; with 1% no verdict changes (every passing
   splitting is within 1% or passes through (a)).


## Coordinator's readings of the registrar's questions (2026-12-22)
These are applications of existing rulings, not new rules:
1. Admission is tested at the printed point. Input rounding enters only through tolerance (a), per referee reading R1.
   So 2111.05674 IH, 1910.03460 B and I10 stand as the registrar classed them.
2. Region end points use the same tolerance as admission, (a)+(c) or (b), applied to the end-point values.
3. 2511.16348 Model B stays Pending. It is zero at tree level at every point, so no run depends on it.
4. Squared-mass quantities get 2%, the image of the 1% mass tolerance. This is a mechanical consequence of the 1%
   rule, recorded here.
