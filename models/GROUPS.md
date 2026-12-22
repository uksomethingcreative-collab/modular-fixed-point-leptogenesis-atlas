# Preliminary grouping of the in-scope cases (for assigning reproducers)

Built from `CENSUS.md` and the scope rulings in `docs/SCOPE.md`. This is a working grouping, not a
de-duplication result. Two cases count as the same model for the atlas only if, after rebuilding,
their **Dirac Yukawa matrix and right-handed neutrino mass matrix in the charged-lepton mass basis**
agree up to rephasing and relabelling at the parameter point used (see `docs/PLAN.md`, Section 3).
The same light-neutrino texture is not enough: leptogenesis depends on the full high-energy matrices.
Each group gets one reproducer, who rebuilds every case in it and records which are genuinely identical.

| Group | Cases | Papers | Notes |
|---|---|---|---|
| G1. CSD(1±√6) Littlest Seesaw | ≈ 10 | 1910.03460 (B), 2103.16311, 2211.00654 (2), 2304.05958, 2309.15901 (2), 2312.09010, 2601.09598 (S4′ A, B) | Same light texture. Fits differ (low-scale, GUT-scale with charged-lepton corrections, orbifold). |
| G2. TM1 from two S4 moduli, 3 RHN | 3 | 1908.02770, 2103.02633, 2511.16348 (Model C) | Dirac ∝ permutation (e.g. P₂₃): likely zero at tree level (PLAN Section 5). |
| G3. TM1 from three S4 moduli, 2 RHN | 1 | 1906.02208 | |
| G4. TM2 from two A4 moduli | 4 | 2107.04042, 2401.17810 (A, B, C) | Confirm 2107.04042's τ_l from the PDF. Dirac matrix may be a permutation: likely zero at tree level (PLAN Section 5). |
| G5. Other S4/A4 fixed-point cases | 6 | 1910.03460 (A, C, weight-6, S4 3RHN, A4 2RHN, A4 3RHN) | |
| G6. S4′ beyond LMS | 2 | 2601.09598 (S4′ C, D) | |
| G7. A5 fixed points | 14 | 2601.09598 (A5 I–XIV) | I–IX already computed in a5-modular-leptogenesis: these are the pipeline's validation gate. X–XIV new. |
| G8. Δ(96) fixed points | 35 | 2607.07865 (N1–N21, I1–I14) | Largest group; likely to split between reproducers. |
| G9. Modulus + flavon tier | 2 | 1812.05620, 2511.16348 (Model B) | Model B: tree-level asymmetry zero by construction. 1812.05620: run flavoured. |
| G10. Region-validated | 1 | 2212.10666 (k_N = 0) | Exactly degenerate heavy neutrinos. |
| G11. Extended sector, low predictivity | 1 | 2111.05674 | Benchmark only. |
| Census only (not run) | 1 | 2511.16348 (Model A) | Non-viable in its own paper. |
