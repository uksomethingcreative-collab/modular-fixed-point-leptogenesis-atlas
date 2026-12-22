# External benchmarks for validation gate 2 (docs/PLAN.md Section 8)

Chosen and written down on 2026-12-22, **before any benchmark was run**. Nothing in this file was computed:
every number below is transcribed from the papers. The choice and the agreement criteria are fixed. A
benchmark that fails is investigated and the failure is recorded here. It may not be swapped for another
benchmark, and its criterion may not be loosened, except by a dated entry under PLAN "Amendments" that
gives the reason and keeps the failed result on record.

PDFs (git-ignored, fetch from https://arxiv.org/pdf/<id>; SHA-256 of the copies read on 2026-12-22):

| arXiv id | version read | file | SHA-256 |
|---|---|---|---|
| 2109.04050 | v2 (9 Dec 2021) | `papers/benchmarks/2109.04050.pdf` | `0bbffca1edce2301c7a28231946b907c1d3fa7f1afaa49a329a14a1389fbca36` |
| 1906.11414 | v3 (27 Apr 2020) | `papers/benchmarks/1906.11414.pdf` | `93f7fdb0020b4f907a1023aa6a5ce900817c0791366d2a26a78289f1360ae9fd` |
| 1808.01005 | v2 | `papers/benchmarks/1808.01005.pdf` | `02e69c55484d70ed351632cdc6a057b0236065022db6b381a6ae922833951a26` |

Each benchmark has two kinds of check:
- **Transcription checks** (before running leptogenesis): we confirm that the inputs as entered reproduce
  the paper's own printed intermediate numbers. If one fails, the transcription or our reading of the
  paper's conventions is wrong. That is fixed and recorded; it is not a gate failure.
- **Gate criterion:** the leptogenesis comparison that passes or fails the gate.

---

## B1. Three heavy neutrinos, flavoured, independent code: Mummidi and Patel (2021)

V. S. Mummidi and K. M. Patel, *Leptogenesis and fermion mass fit in a renormalizable SO(10) model*,
arXiv:2109.04050, JHEP 12 (2021) 042.

**Why this one.** It is a non-supersymmetric type-I seesaw with three heavy neutrinos, M_N1 : M_N2 : M_N3 ≈
1 : 45 : 200, all three included. The asymmetry comes from the full three-flavour density-matrix equations
(their Eq. 17, taken from Blanchet, Di Bari, Jones and Marzola, arXiv:1112.4528), solved with the authors'
own code: the paper does not mention ULYSSES. The complete complex Yukawa and Majorana matrices are printed
(Appendix B), and the numerical η_B from the full DME is stated (Eq. 47). The asymmetry is dominated by N₂,
with N₁ washout in the intermediate (τ-coherent / μ-partly-coherent) regime and N₃ strongly washed out.
This exercises exactly what the atlas's primary 3DME treatment needs and that the A5 gates never tested
(three states, N₂ production, flavour projection across states). The mass range (4.4×10⁹ to 8.9×10¹¹ GeV)
lies inside the atlas scan (PLAN Section 6).

### Equations used by the paper
- DME, their Eqs. 17–27. Decays and inverse decays only: no ΔL = 1 scatterings, no thermal corrections, no
  spectator effects. Damping of off-diagonal elements by τ and μ Yukawa interactions, Eq. 27:
  Im(Λ_μ)/(Hz) = 1.7×10⁻¹⁰ M_P/M₁, Im(Λ_τ)/(Hz) = 4.7×10⁻⁸ M_P/M₁; no electron term.
- CP-asymmetry matrix ε^(j)_αβ, Eq. 23 (includes the lepton-number-conserving term). Washout K_jα =
  M_j |Y_αj|²/(8π H(M_j)), Eq. 21, with Y_αj rows = lepton flavours, columns = heavy states (the atlas
  convention).
- Normalisation N^eq_Ni(z → 0) = 1, Eq. 18; η_B = 0.96×10⁻² N^f_{B−L}, Eq. 29.
- H = 1.66 √g* M₁²/(M_P z²), Eq. 22. **g* and M_P are not stated numerically.** We use 106.75 and
  1.22×10¹⁹ GeV (ULYSSES defaults).
- Initial condition: **thermal** heavy-neutrino abundance (text after Eq. 46). Their footnote 3 says the
  result is the same with vanishing abundance, because K₂ ≫ 1.

### Inputs (Appendix B, Eqs. B1 and B3; Eq. 6)

Fit parameters, Eq. B1:
```
H' = diag(0.00023, -0.04811, -5.79504) x 1e-3

F' = [[-0.0088+0.0178i,  0.0475-0.0889i,  0.4635+0.6797i],
      [ 0.0475-0.0889i,  1.1279+0.5108i, -1.2218-2.5921i],
      [ 0.4635+0.6797i, -1.2218-2.5921i,  5.4683-5.9856i]] x 1e-4

r = 77.4189,   s = 0.3140 - 0.0282i,   v_S' = 9.84e14 GeV
```
Relations, Eq. 6: Y_e = H' − 3F', Y_ν = r(H' − 3sF'), M_R = v_S' F'. All matrices are symmetric, so the
Y ↔ Yᵀ ambiguity does not arise.

Printed Yukawas, Eq. B3 (these are in the **SO(10) basis**, not the mass bases):
```
Y_nu = [[ 0.0007 -0.00135i, -0.00288+0.0068i,  -0.03825-0.04653i],
        [-0.00288+0.0068i,  -0.12283-0.02987i,  0.10606+0.18102i],
        [-0.03825-0.04653i,  0.10606+0.18102i, -4.84601+0.47224i]] x 1e-1

Y_e  = [[ 0.00286-0.00534i, -0.01426+0.02668i, -0.13906-0.20392i],
        [-0.01426+0.02668i, -0.38648-0.15325i,  0.36655+0.77764i],
        [-0.13906-0.20392i,  0.36655+0.77764i, -7.43553+1.79568i]] x 1e-3
```
The leptogenesis Yukawa is Y = U_e† Y_ν U_νR (Eq. 16): U_e from diagonalising Y_e, U_νR from the Takagi
factorisation of M_R (CONVENTIONS "Fields, bases and units"). Light neutrinos: M_ν = −v_u² Y_ν M_R⁻¹ Y_νᵀ
(Eq. 8), v_u = v sin β, v = 174 GeV, **tan β = 1.5** (Section IV; the theory below the GUT scale is a
two-Higgs-doublet model). v_u affects only the light masses, not K or ε.

Use Eq. B1 with Eq. 6 as the primary input (more digits than B3); B3 is the cross-check.

### Published values for the transcription checks (Table I, "Predictions" and fitted rows)
- Heavy masses: M_N1 = 4.36×10⁹, M_N2 = 1.97×10¹¹, M_N3 = 8.86×10¹¹ GeV. Check: Takagi values of v_S'F'
  within 1%.
- Eq. B3 Y_ν and Y_e reproduced from Eq. 6 to their printed rounding. Eq. B4 singular values of Y_ν:
  8.11×10⁻⁵, 1.30×10⁻², 0.486.
- Leptons: Δm²_sol = 7.48×10⁻⁵ eV², Δm²_atm = 2.517×10⁻³ eV², sin²θ₁₂ = 0.311, sin²θ₂₃ = 0.554,
  sin²θ₁₃ = 0.02229, δ = 354.6°, α₂₁ = 181.8°, α₃₁ = 123.7°, m_ν1 = 0.0060 eV, m_ββ = 0.0082 eV.
- Convention: the charged-lepton rotation (U_e versus U_e*, since Y_e is complex symmetric) and the overall
  conjugation passed to ULYSSES are fixed by CONVENTIONS "Matching the paper": the choice must reproduce
  δ = 354.6° (not 5.4°) together with the angles above.

### Published output
- **η_B = 4.2×10⁻¹⁰** from the numerical DME (Eq. 47), thermal initial abundance, positive (baryon excess).
- Not to be used: η_B = 6.10×10⁻¹⁰ in Table I, which comes from their approximate analytic solution
  (Eq. 45). They state the two differ by 30%.

### Gate criterion
ULYSSES 3DME (version recorded, all three states, thermal initial abundance, no scatterings), fed Y and M_i
from above:
**η_B > 0 and 0.67 ≤ η_B / 4.2×10⁻¹⁰ ≤ 1.5** (|Δlog₁₀| ≤ 0.18).

Justification: both codes solve the same density-matrix equations (same source, same damping form,
neither with scatterings), so remaining differences come only from the unstated g* and M_P (about 2% if they
used the 2HDM g* = 110.75), rounded decoherence constants, the 3–5 significant figures of the printed
inputs, and the two-figure output. Independent DME codes agreed to 0.1% in A5 (note Section 9.7), so 50% is
generous. It is still well inside the 0.3 in log₁₀ that PLAN Section 7 uses for "changes the verdict", so a
pass shows the pipeline is accurate at better than the resolution the atlas reports. Also reported, not
gated: the zero-initial-abundance value (expected within a few per cent of the thermal one, per their
footnote 3) and the 3DMEsct value.

### Caveats
- N₂-dominated: the result depends on how the N₂-produced asymmetry is projected onto N₁'s flavour
  direction. That makes it a sensitive test, but it may also amplify input rounding. If the transcription
  checks pass and η_B lies just outside the window, check sensitivity by perturbing the inputs within
  their last printed digit before calling it a failure; record the spread.
- δ = 354.6° is close to CP conservation, so the δ-based sign rule is a weaker test of the sign convention
  than for the Littlest Seesaw benchmarks. The angles plus α₂₁ and α₃₁ still single out one convention.
- The Yukawas are GUT-scale values, used without running, as in the paper.

---

## B2. Supersymmetric (MSSM), two heavy neutrinos, flavoured: Chen, Ding, King and Li (2019)

P.-T. Chen, G.-J. Ding, S. F. King and C.-C. Li, *A New Littlest Seesaw Model*, arXiv:1906.11414,
J. Phys. G 47 (2020) 065001.

**Why this one.** It has two right-handed neutrinos with a fully specified complex Yukawa matrix (Eq. 30)
fixed by two fitted numbers (Table 1). It gives an MSSM result from **numerically solved** flavoured Boltzmann
equations that include sneutrinos (Eqs. 40–43), at a stated tan β = 5, and a four-figure output (Eq. 52). The
structure is close to the A5 and atlas models (CSD-like alignments, m₁ = 0), and the regime (M₁ ≈ 4×10¹⁰ GeV)
is where the atlas's supersymmetric verdicts are decided. Its electron row is zero (K_e = ε_e = 0), so the
result does not depend on whether e and μ are treated separately. That removes the main ambiguity between a
two-flavour Boltzmann treatment and our three-flavour density matrix.

### Equations used by the paper
- Superpotential/Lagrangian Eq. 2, two-component notation. Light-neutrino convention
  L_eff = −½ ν̄ᶜ m_ν ν (footnote 1).
- MSSM Boltzmann equations, Eq. 41: N and Ñ each relax with 2K; the source is (ε + ε̃) for each species; the
  washout is K_α (Y^eq_N + Y^eq_Ñ)/Ŷ^eq_ℓ acting through the flavour matrix A^MSSM. The two-flavour (τ, e+μ)
  regime with A^MSSM = (1/761)[[−541, 152], [46, −494]] (Eq. 43). ΔL = 1 scatterings enter through f₁(z) =
  2f₂(z) (Eqs. 27–28, K_s/K = 9/(8π), M_h = 125 GeV). g*_MSSM = 228.75; Y_B = (10/31) Σ_α Ŷ_Δα (Eq. 40).
- CP asymmetries, Eqs. 44–47, hierarchical limit g_MSSM → −3/√y, so ε_1α depends on M₁ b²/M₂ only:
  ε_1e = 0, ε_1μ = −(45/32π)(M₁/M₂) b², ε_1τ = −(9/32π)(M₁/M₂) b².
- Washout: K_α = m̃_1α/m*_MSSM, m̃_1α = |λ_1α|² v_u²/M₁, v_u = v sin β, m*_MSSM ≈ sin²β × 1.58×10⁻³ eV
  (Eqs. 48–49).
- Initial abundance: not stated for the MSSM run. In strong washout (K ≈ 15) the result does not depend on
  it at the level of this criterion. Our primary (vanishing) is used.

### Inputs
- Yukawa, Eq. 30, **rows = heavy states (N_atm, N_sol), columns = (e, μ, τ)** in the charged-lepton mass
  basis (the T-diagonal basis; PMNS Eq. 4 has rows e, μ, τ):
  ```
  lambda = [[ 0,              -a,                     a                    ],
            [ b e^{-i pi/4},  (5/2) b e^{-i pi/4},   -(1/2) b e^{-i pi/4} ]]
  ```
  i.e. x = −1/2, η = −π/2 (the solar column is (1, 2−x, x) as in Eq. 1. Note that Eq. 3 writes the flavon
  VEV as (1, x, 2−x): an implicit μ↔τ swap of the kind seen in A5, harmless because Eqs. 1, 11 and 30
  agree). Atlas Y = λᵀ, with the conjugation fixed by the δ rule below.
- Table 1, row (1, −1/2, 5/2)ᵀ: **m_a = 22.366 meV, r = m_s/m_a = 0.145** (so m_s = 3.243 meV),
  η = −π/2. (Do not confuse with Eq. 9, m_a = 23.133 meV with x = −0.615, or Eq. 20, m_a = 22.663 meV, which is
  the three-RHN variant.)
- a² = m_a M₁/v_u², b² = m_s M₂/v_u² (Eq. 1 and Eq. 48, with v_u in the MSSM; v = 246/√2 GeV).
- **tan β = 5**, **M₁ = M_atm = 3.992×10¹⁰ GeV** (N_atm lighter; footnote 3: N_sol lighter gives no
  successful leptogenesis).
- M₂ = M_sol is not given: the paper works in the hierarchical limit. We use **M₂ = 10³ M₁** (the largest
  ratio the atlas scans) and repeat at 10² as a check; the two must agree to within 5%, or the limit is not
  reached.

### Published values for the transcription checks
- Table 1: sin²θ₁₃ = 0.0220, sin²θ₁₂ = 0.318, sin²θ₂₃ = 0.599, δ_CP/π = −0.354 for η = −π/2 (text: δ ≃ 1.646π
  = 296.3°), ϕ/π = −0.317 (lower sign), m₂ = 8.670 meV, m₃ = 50.167 meV, m_ee = 3.241 meV, m₁ = 0.
- Washout: K_e + K_μ = K_τ = 14.722 at tan β = 5 (Eq. 51), and 20.709 in the SM (Eq. 38).
- ε_1α against Eq. 47 to 1% (M₂/M₁ = 10³).
- Sign convention: the conjugation choice that reproduces δ = 296.3° (CONVENTIONS "Matching the paper").

### Published output
- **MSSM, tan β = 5: Y_B = 8.7×10⁻¹¹ at M₁ = 3.992×10¹⁰ GeV** (Eq. 52; abstract; target from Eq. 21,
  Y_B = 0.8703×10⁻¹⁰). Y_B > 0. Our solver gives η_B; convert with Y_B = η_B/7.04.
- Supplementary, SM (not gated): Y_B = 8.7×10⁻¹¹ at M₁ = 1.176×10¹¹ GeV (Eq. 39), from the SM equations
  (Eqs. 22–33, A^SM Eq. 26, same scattering factors).

### Gate criterion
The A5 MSSM density-matrix solver (`susy_dme/mssm_dme.py`), nominal settings (sneutrino washout factor 2,
decoherence × (1 + tan²β)), tan β = 5, M₁ = 3.992×10¹⁰ GeV, M₂ = 10³ M₁, vanishing initial abundance:
**Y_B > 0 and 0.5 ≤ Y_B / 8.7×10⁻¹¹ ≤ 2** (|Δlog₁₀| ≤ 0.3). Since Y_B ∝ M₁ here, this is the same as the
M₁ that gives 8.7×10⁻¹¹ lying within 0.3 in log₁₀ of 3.992×10¹⁰ GeV. Report, not gated: the values at washout
factors 4/3 and 4, and the supplementary SM check with ULYSSES 2DME (same window).

Justification: the two calculations differ in known ways that the atlas's own treatment also ignores.
The paper includes the A^MSSM flavour-coupling matrix (diagonal entries ≈ 0.65–0.71) and approximate ΔL = 1
scatterings; our solver has neither. Each is expected to move Y_B by tens of per cent. The off-diagonal
coherence and the e/μ split are irrelevant here (K_e = ε_e = 0). A factor of 2 is the same 0.3 in log₁₀ that
PLAN Section 7 uses for "changes the verdict", so a pass means the MSSM solver is good at the resolution at
which supersymmetric verdicts are stated. Tighter agreement is not expected, given A and the scatterings.

### Caveats
- **Same research group as the King–Molina Sedgwick–Rowley benchmark (B3)**, one year later and with the
  same notation. B3's published Y_B sits a factor of about 3 above its own printed formulas. If B2 fails by a
  similar factor with the correct sign, first check whether the supplementary SM run is off by the same
  factor. If both are off by about the same factor, the cause is probably the paper's normalisation, not our
  MSSM solver. That must be recorded as such. In that case, and only in that case, the gate is decided by the
  following pre-registered ratio test, not by the amendment process and not by widening the window:
  **ratio test:** the paper's own SM and MSSM results imply η_MSSM/η_SM = 2.95 at equal M₁. Our MSSM and SM
  solvers, run on the same inputs at equal M₁, must give a ratio within 0.2 in log₁₀ of 2.95, with the same
  sign. This cancels any normalisation common to the paper's two results (such as the factor of about 3
  seen in B3), and the flavour-coupling matrix and scatterings largely cancel too.
- At tan β = 5 the μ-decoherence scale is (1 + tan²β)×10⁹ ≈ 2.6×10¹⁰ GeV, just below M₁. This is harmless
  only because the electron row is zero. Do not reuse this benchmark at other tan β without rechecking.
- The superequilibrium and A-matrix choices behind Eq. 41 are those of Antusch, King and Riotto
  (hep-ph/0609038, their ref. [68]). Our solver's sneutrino-washout convention (factor 2) was set
  independently in A5. A disagreement within the 4/3–4 band but outside the window is a fail at nominal,
  and the band values are recorded beside it.

---

## B3. King, Molina Sedgwick and Rowley (2018), as in the A5 note

S. F. King, S. Molina Sedgwick and S. J. Rowley, *Fitting high-energy Littlest Seesaw parameters using
low-energy neutrino data and leptogenesis*, arXiv:1808.01005, JHEP 10 (2018) 184. SM, two heavy neutrinos. Already
used in A5 (note Section 9.3; `preflight/king2018.py`, `king2018_analytic.py`, `king2018_running.py`).

### Inputs (Table 2; Yukawa forms Eqs. 11–12)
Columns ordered lighter, heavier (M₁ < M₂); rows (e, μ, τ); ω = e^{iπ/3}:
- Case A: λ = [[0, bω], [a, 3bω], [a, bω]], M_R = diag(M_atm, M_sol).
- Case D: λ = [[bω*, 0], [bω*, a], [3bω*, a]], M_R = diag(M_sol, M_atm).

| | A1 | D1 | A2 | D2 |
|---|---|---|---|---|
| Λ_GUT / GeV | 1.0×10¹⁶ | 1.0×10¹⁶ | 2.0×10¹⁶ | 2.0×10¹⁶ |
| M_atm / GeV | 5.10×10¹⁰ | 1.59×10¹² | 5.05×10¹⁰ | 1.36×10¹³ |
| M_sol / GeV | 3.28×10¹⁴ | 1.08×10¹⁰ | 5.07×10¹³ | 1.06×10¹⁰ |
| a | 0.00817 | 0.0456 | 0.00806 | 0.135 |
| b | 0.215 | 0.00117 | 0.0830 | 0.00116 |

v = 174 GeV; zero initial abundance; λ passed to ULYSSES unconjugated, the choice that reproduces their δ ≈ −90°
(A5 `king2018.py`).

### Published outputs (Table 3)
δ = −89.0°, −93.2°, −87.4°, −93.0° and **Y_B = 0.860, 0.860, 0.860, 0.861 ×10⁻¹⁰** (A1, D1, A2, D2), at
M_Z after their REAP running.

### Known discrepancy and what the gate compares against
A5 found that Table 3's Y_B is a constant factor 3.1 ± 0.1 above the paper's **own printed recipe**
(Eqs. 17–32 applied as written, ε_α and K_α from Eqs. 24–25): recipe Y_B = 0.285, 0.275, 0.278, 0.276
×10⁻¹⁰. Reproducing their running changes the recipe value by under 0.3% (0.286 → 0.285 for A1), so
running does not explain the factor. Dividing by 37/12 fits three of four to 1%, but no error is asserted.
As in the A5 note, the gate therefore uses the formula-based comparison, not Table 3.

A5 reference values (note Section 9.3 and `preflight/king2018_output.txt`), Y_B ×10⁻¹⁰:

| | A1 | D1 | A2 | D2 |
|---|---|---|---|---|
| ULYSSES 2BE2F (A5, fixed) | 0.244 | 0.237 | 0.237 | 0.238 |
| ULYSSES 2DME, zero start (A5) | 0.245 | 0.195 | 0.239 | 0.194 |
| Printed recipe (Eqs. 17–32) | 0.285 | 0.275 | 0.278 | 0.276 |
| Table 3 (published) | 0.860 | 0.860 | 0.860 | 0.861 |

### Gate criterion (all four cases)
1. Sign and phase: η_B > 0, and the tree-level δ (no running) within 5° of Table 3 (A5: −84.6°, −92.0°,
   −85.2°, −91.3°).
2. Formula check: ε_μ, ε_τ, K_μ, K_τ from the atlas pipeline equal their Eqs. 24–25 to 1% (A1:
   ε_μ = −2.23×10⁻⁶, ε_τ = −7.43×10⁻⁷, K_μ = K_τ = 36.7).
3. Formula-based Y_B: ULYSSES 2BE2F within 25% of the printed recipe (A5: ratio 0.86).
4. Regression: 2BE2F and 2DME equal the A5 values above to 2% (same code, same inputs).
The factor of about 3 against Table 3 is recorded, not gated.

Caveat: `preflight/king2018_analytic_output.txt` in A5 prints a different "analytic |Y_B|" (0.257, 0.249,
0.251, 0.250). That comes from a different analytic efficiency, not the printed recipe. The recipe values
above are the ones in the note's table and in `king2018_running_output.txt`.

---

## Candidates rejected

| Candidate | Reason |
|---|---|
| Moffat, Pascoli, Petcov, Schulz, Turner, arXiv:1804.05066 | Three RHN, DME, full Casas–Ibarra benchmarks (Table II), but η_B for BP1–BP4 only as curves (Fig. 2). Table III points sit at M₁ ~ 10⁶ GeV, below the atlas scan, with large R-matrix entries and one-loop-corrected seesaw. Also the code that became ULYSSES, so not independent. |
| Granelli et al., ULYSSES papers arXiv:2007.09150, 2301.05722 | Example cards printed (e.g. Listing 4: m = 10⁻¹·¹ eV, M_i = 10¹²·¹, 10¹²·⁶, 10¹³ GeV) but no numerical η_B printed for them. ULYSSES itself. **Fallback for B1 only**, by running the shipped `examples/3N3F.dat` and comparing with a figure value, which would be a weak test. |
| Granelli, Moffat, Petcov, arXiv:2107.02079 | Printed η_B values (e.g. plateau values), but computed with ULYSSES and effectively N₁-dominated. **Second fallback for B1** (not independent). |
| Blanchet, Di Bari, Jones, Marzola, arXiv:1112.4528 | Source of the DME used by B1, but analytic and qualitative; no complete numerical benchmark. |
| Di Bari, Marzola, Re Fiorentin, arXiv:1411.5478 | SO(10)-inspired, results only as scatter plots and analytic N_{B−L} limits. |
| Antusch, Di Bari, Jones, King, arXiv:1107.6002 | SM, contour plots over complex z; no single printed point output. |
| King, Molina Sedgwick, Rowley, arXiv:1808.01005 | Already B3 (and SM only), so not reused for B1 or B2. |
| Björkeroth, de Anda, de Medeiros Varzielas, King, arXiv:1505.05504 | MSSM, 2RHN CSD(n), but Y_B from efficiency factors read off fits (Eq. 26) and inverted to M₁. An analytic estimate ("Y_B ∼"), not a solved equation. |
| Antusch, King, Riotto, hep-ph/0609038 | MSSM flavoured Boltzmann (tan β = 50), but outputs are efficiency curves (Fig. 1) and an example (Fig. 2) whose Yukawas are "determined from the data assuming SD", so not fully explicit. |
| Björkeroth et al., arXiv:1609.05837 (Δ(27)×SO(10)) | MSSM, numerical flavoured BEs, but three RHN and outputs only as allowed regions. |
| Di Bari, Re Fiorentin, arXiv:1512.06739 | MSSM, three RHN, N₂-dominated scans; no single explicit point output. |
| Qu, Liu, Chen, Ding, arXiv:2106.11659 | Modular S₄, MSSM inputs, but three RHN at 2–7×10¹⁵ GeV (unflavoured regime, above the atlas cap) and K ≈ 10⁶. |
| Wang, Zhou, arXiv:1910.09473 | MSSM modular S₄ minimal seesaw, but resonant (degenerate states), which the atlas excludes. |
| Fong, Meloni, Meroni, Nardi, arXiv:1412.4776 | Not assessed: the PDF did not extract. Not pursued, because B1 already met the requirements. |

---

## B1′. Replacement three-heavy-neutrino benchmark (amendment A4)

Chosen and written down on 2026-12-22 under amendment A4, **before anything was run for it**. B1 above stays
on record unchanged, with its failed result in `gate2/REPORT.md`. Everything under "Inputs" and "Published
values" is transcribed from the paper. The only computed numbers are the self-consistency checks. These are
arithmetic and diagonalisations done with numpy; no Boltzmann or density-matrix equation was solved. The
scratch scripts are in `/tmp/scout_chk/` (not kept).

C. S. Fong and K. M. Patel, *Electroweak triplet scalar contribution to SO(10) leptogenesis*,
arXiv:2505.06391, JHEP 09 (2025) 148 (doi:10.1007/JHEP09(2025)148).

| arXiv id | version read | file | SHA-256 |
|---|---|---|---|
| 2505.06391 | v1 (9 May 2025; the only arXiv version) | `papers/benchmarks/2505.06391.pdf` | `aeb85e1efe00b6546624e26d5580628d87bd0f28099a3a14fc00d795ba8b5bbe` |

The JHEP version could not be fetched (the publisher's host is not reachable from this machine). If it is
read later, any difference in the numbers below must be recorded here before the run.

**Why this one.**
- It is non-supersymmetric type-I leptogenesis with three heavy neutrinos at M = 7.15×10⁹, 2.79×10¹¹ and
  1.43×10¹² GeV, all inside the atlas range.
- All three states take part. N₂ and N₃ produce the asymmetry. Their flavoured CP asymmetries are of comparable
  size in the μ direction (see the checks below). N₁ has negligible CP violation but supplies the decisive
  washout (paper, text after Fig. 5).
- It is flavoured: the lepton-flavour-covariant density-matrix equations of Fong (arXiv:2109.04478, their
  ref. [48]). They are solved with the authors' own code, and the paper does not mention ULYSSES. The code is
  also independent of B1's: B1's code is the one whose printed output could not be reproduced.
- The inputs are complete:
  - Fit parameters to six significant figures (Eqs. 64–65).
  - The neutrino Yukawa y in the N mass basis and the charged-lepton Yukawa y_E (Eq. 67).
  - The heavy masses (Table II).
  - The equations (Eqs. 42–63).
  - The stated statement that the result is independent of the initial N abundance.
- There is a numerical output for the N-only case: Y_B = 3.1×10⁻¹¹.
- Unlike B1, the printed numbers are mutually consistent: see "Self-consistency" below.
- It is the same SO(10) 10 + 126-bar Yukawa structure as B1 (Patel is an author of both). So it tests the same
  physics regime B1 was meant to test: N₂-dominated, a very strong N₁ τ washout, and M₁ in the partly
  μ-coherent band near 10⁹–10¹⁰ GeV. This time the output is consistent with the inputs.

### Equations used by the paper (Section III C)
- **Flavour-covariant Boltzmann equations for 3×3 matrices** Y_Δ̃ (Δ̃ ≡ B/3 − L per flavour, Eq. 44) and Y_ΔE
  (right-handed charged leptons), Eqs. 45–46. Charged-lepton Yukawa interactions enter with reaction density
  γ_E ≈ 5×10⁻³ T⁴/6, which is how the paper prints it (refs. [49, 50]), acting through the full matrix y_E. That
  is, flavour decoherence is modelled by explicit Yukawa interactions, not by a commutator-damping term.
- **Source and washout for N_j**, Eq. 48:
  S^I = −Σ_j (E_j^{I,N} + E_j^{I,T}) γ_Nj (Y_Nj/Y^eq_Nj − 1) + ½ Σ_j (γ_Nj/Y^nor)(½{P_j, Y_Δℓ/(g_ℓζ_ℓ)} + P_j Y_Δh/(g_hζ_h)).
  The washout acts on lepton **and Higgs** asymmetries, which is flavour coupling.
  - The CP matrix E_j^{I,N} is Eq. 28 (it includes the lepton-number-conserving term).
  - P_j is the tree-level projector.
  - Decays and inverse decays only: no ΔL = 1 scatterings and no thermal corrections.
  - Maxwell–Boltzmann statistics: γ_Nj = s Y^eq_Nj Γ_Nj K₁/K₂, with Y^eq_Nj = (45/2π⁴g*)(M_j/T)²K₂(M_j/T).
  - N abundances: Eq. 50.
- **Spectator effects:** Y_Δℓ = (2/15) c_B 𝟙 Tr Y_Δ̃ − Y_Δ̃ and Y_Δh = −c_H (Tr Y_Δ̃ − 2 Tr Y_ΔE), Eqs. 57–58.
  - c_B = 1 − e^{−T_B/T} with T_B = 2.3×10¹² GeV.
  - c_H is stepwise (Eq. 60), with the thresholds printed below Eq. 60.
- **Output:** Y_B−L = Tr Y_Δ̃ − Tr Y_ΔE (Eq. 61). Y_B = c_sp Y_B−L with **c_sp = 0.315** (Eqs. 62–63, m_t = 173 GeV),
  and Y_B^CMB = 8.70×10⁻¹¹.
- **Constants:** H = 1.66 √g* T²/M_Pl with M_Pl = 1.22×10¹⁹ GeV; Y^nor = 15/(8π²g*); g_ℓ = g_h = 2, g_E = 1;
  ζ_ℓ = ζ_E = ζ_h/2 = 1. **g* is not stated numerically.** We use 106.75, the SM value and the ULYSSES default.
  The companion paper with the same code (arXiv:2409.03840, Eq. 3.12) uses 106.75.
- **Initial condition:** not needed. The paper states the final Y_B−L is independent of the initial N_j
  abundances, because the large |y| thermalises the N_j before they decay (text after Fig. 5).
- **The run that defines the benchmark is "purely N_j contributions"** (Fig. 5, red-blue curve): no triplet
  decays.

### Inputs

Fit parameters at M_GUT, Eqs. 64–65. H is diagonal and real; F is complex symmetric.
```
H = diag(0.000257, -0.056806, 6.73755) x 1e-3

F = [[-0.001214+0.002247i,  0.005611-0.011005i, -0.091735+0.054459i],
     [ 0.005611-0.011005i,  0.14708 +0.06613i,   0.325945-0.157876i],
     [-0.091735+0.054459i,  0.325945-0.157876i, -1.00934 +0.29367i ]] x 1e-3

r = -67.8665,  s = 0.2984 - 0.0274i,  r_nu = 22.3872,  chi_nu = 1.1016,  v_R = 1.2273e15 GeV
```

Relations: Eq. 19 after the rephasing of Eq. 20, which moves all removable phases into μ.
- M_R = v_R F*
- y = r (H − 3sF)*
- y_E = (H − 3F)*

Lagrangian, Eq. 18 (two-component fields):

−L ⊃ ½ (M_R)_ij N_i N_j − y_iα N_i hᵀεℓ_α + (y_E)_αβ E_α h†ℓ_β + h.c.

So **y has rows = heavy states and columns = lepton flavours**, and y_E has rows = E and columns = ℓ.

Mass basis: M_R = U_M† M̂ U_M* and ỹ = U_M y (text above Eq. 22).

Printed Yukawas, Eq. 67. y is in the N mass basis; both y and y_E are in the original lepton basis, where y_E is
not diagonal.
```
y  = [[ 0.000312+0.000133i,  0.000432+0.000076i,  0.030454-0.007283i],
      [ 0.000880+0.000816i, -0.016814-0.001377i,  0.123818+0.036829i],
      [ 0.003090-0.005643i, -0.010841+0.016423i, -0.043428-0.498744i]]

y_E = [[ 0.000390+0.000674i, -0.001683-0.003301i,  0.027521+0.016338i],
       [-0.001683-0.003301i, -0.049805+0.019839i, -0.097783-0.047363i],
       [ 0.027521+0.016338i, -0.097783-0.047363i,  0.976556+0.088101i]] x 1e-2
```
Heavy masses, Table II: M₁ = 7.14×10⁹, M₂ = 2.79×10¹¹, M₃ = 1.43×10¹² GeV.

**What is fed to ULYSSES.**
- **Primary input:** Eqs. 64–65 with Eq. 19. These carry more digits than Eq. 67 or Table II.
  - The heavy masses are the Takagi values of v_R F*.
  - The Yukawa is ỹ = U_M y.
- **Cross-check:** Eq. 67.
- **Atlas Yukawa** (rows = e, μ, τ in the charged-lepton mass basis; columns = N₁, N₂, N₃):
  Y = B ỹ†, with B = P U_ℓ† and U_ℓ† the eigenvectors of y_E† y_E.
  - Equivalently, Y_ν = r(H − 3sF) Takagi-rotated as in CONVENTIONS, with M = v_R F and Y_e = H − 3F.
  - This is the conjugation the Lagrangian fixes, since y_iα N ℓ h + h.c. ↔ ℓ̄ Y N h̃ gives Y = y†. It is also
    the one the δ rule selects (sin δ < 0; below). The conjugation is therefore final.
  - Then × i as usual.
- **Do not build Y from the low-energy parameters by Casas–Ibarra.** The light masses carry a type-II piece
  (Eq. 15, r_ν term) that is not part of (Y, M). See below.
- v = 174 GeV.

### Transcription and self-consistency checks
Published values are from Tables I and II and Eqs. 64–67, at M_GUT; there is no running between the fit and
leptogenesis. Results of the scout's checks on 2026-12-22:

| Quantity | Published | From the printed inputs | Verdict |
|---|---|---|---|
| y_E = (H − 3F)* vs Eq. 67 | — | max abs. difference 1×10⁻⁸ (that is, rounding) | pass |
| y_E singular values | y_e, y_μ, y_τ = 2.77×10⁻⁶, 5.84×10⁻⁴, 9.93×10⁻³ | 2.775×10⁻⁶, 5.845×10⁻⁴, 9.933×10⁻³ | pass |
| Takagi masses of v_R F* | 7.14×10⁹, 2.79×10¹¹, 1.43×10¹² GeV | 7.148×10⁹, 2.791×10¹¹, 1.434×10¹² GeV | pass (M₁ looks truncated rather than rounded: 0.1%. Input-rounding spread of M₁ is 7.146 to 7.149×10⁹) |
| ỹ = U_M r(H − 3sF)* vs Eq. 67 | — | rows 2 and 3 agree up to an overall sign (a free sign of a Takagi row); max abs. difference 1×10⁻⁵ on entries up to 0.5 | pass |
| Light ν from Eq. 15 (type I + II), v = 174 GeV | Δm²₂₁ 7.53×10⁻⁵, Δm²₃₁ 2.534×10⁻³ eV², sin²θ₁₂ 0.313, sin²θ₂₃ 0.551, sin²θ₁₃ 0.02190, sin δ −0.56, m_ν1 6.2 meV, m_β 10.8 meV, m_ββ 0.44 meV | 7.62×10⁻⁵, 2.521×10⁻³, 0.3129, 0.5533, 0.02184, −0.597 (δ = 323.3°), 6.24, 10.83, 0.439 | pass within input rounding (next rows) |
| Rounding test: every printed input in Eqs. 64–65 varied uniformly within its last digit (20 000 to 40 000 draws) | as above | 95% ranges: Δm²₂₁/Δm²₃₁ 0.0287–0.0318 (published 0.0297), sin δ −0.64 to −0.556, sin²θ₁₃ 0.02177–0.02191, m_ν1 6.13–6.34 meV. **One draw reproduces every published value at once to within 0.9 of a half-last-digit**: 0.02973, 2.530×10⁻³, 0.3130, 0.5512, 0.02190, −0.559, 6.25 meV | pass: the table is self-consistent |
| Majorana phases, rephasing invariants I₁,₂ of ref. [21] (Patel, arXiv:2212.04095, Eq. 11), with η from the arcsine as there | sin η₁ = −0.25, sin η₂ = −0.83 | Among draws with sin δ ∈ [−0.565, −0.555]: \|sin η₁\| = 0.245–0.252, \|sin η₂\| = 0.825–0.835 | magnitudes pass |

**Majorana-phase sign.** With the conjugation that gives sin δ < 0, Eq. 11 of ref. [21] gives positive
sin η₁,₂. The printed values are negative. This is a sign convention for η, which the paper only cites; it is
not an inconsistency among the printed numbers. The magnitudes agree and the Lagrangian fixes the conjugation
independently. So the δ rule (sin δ < 0) and Eq. 18 decide the conjugation, and the η signs are recorded, not
used.

**Type-I-only light masses**, for the admission code, which rebuilds m_ν from (Y, M) only:
- Δm²₂₁ = 8.29×10⁻⁵ eV², Δm²₃₁ = 2.545×10⁻³ eV²
- sin²θ₁₂ = 0.3035, sin²θ₂₃ = 0.5489, sin²θ₁₃ = 0.02187
- sin δ = −0.629 (δ = 321.0°)
- m₁ = 6.11 meV

They differ from Table I because the type-II term is 2% of the type-I term (largest entries) and is absent from
(Y, M). The admission check for this benchmark is therefore:
1. Eq. 15 in full reproduces the table, as above.
2. The type-I rebuild matches the values just listed to 0.1%.
3. The chosen conjugation has sin δ < 0 (only sin δ is published).

**Leptogenesis quantities.** The paper does not print K or ε for this point. These are our values, from the
primary inputs, with m* = 1.07×10⁻³ eV (g* = 106.75):

| | e | μ | τ | total |
|---|---|---|---|---|
| K₁α | 1.68 | 57.1 | 3825 | K₁ = 3884 |
| K₂α | 0.88 | 9.69 | 1711 | K₂ = 1721 |
| K₃α | 1.84 | 24.4 | 4930 | K₃ = 4956 |
| ε₁α | 2.0×10⁻⁹ | 2.7×10⁻⁸ | 3.4×10⁻⁷ | 3.7×10⁻⁷ |
| ε₂α | 8.9×10⁻⁷ | 8.4×10⁻⁶ | 1.98×10⁻³ | 1.99×10⁻³ |
| ε₃α | −6.3×10⁻⁸ | −4.3×10⁻⁶ | −1.18×10⁻⁴ | −1.22×10⁻⁴ |

- The ε_iα (Covi–Roulet–Vissani, atlas Y) equal the diagonal of the paper's Eq. 28 computed directly from ỹ,
  sign included. So the conjugation chain and the paper's own CP matrix agree.
- The traces agree with the paper's statement that N₁'s CP violation is negligible and that N₂ (with N₃) is the
  source.
- **The triplet term E_j^{I,T}** (Eq. 29) was evaluated at the paper's Fig. 5 values M_T = 10¹² GeV, q = 0.5,
  ϕ = 4.76. Per flavour it is at most 1.4% of E_j^{I,N} (N₃, e); for N₂ it is 0.05% or less. So whether
  "purely N_j" excludes it does not matter at the level of the criterion.

### Published output
- **Purely N_j contributions: Y_B = 3.1×10⁻¹¹** (text below Fig. 4, and caption of Fig. 5: "about a factor of
  three smaller than the observed value"), positive (baryon excess). It is independent of the initial N
  abundance (paper's statement).
- **Comparison quantity.** To remove the sphaleron-factor convention (c_sp = 0.315 in the paper; 28/79 in
  ULYSSES), we compare B − L:
  - Y_B−L = 3.1×10⁻¹¹ / 0.315 = 9.84×10⁻¹¹.
  - In the pipeline's η_B convention (η_B = 7.039 × (28/79) × Y_B−L) this is **η_B^ref = 2.46×10⁻¹⁰**.
- Not to be used: Y_B = 8.8×10⁻¹¹ (it includes triplet decays, which the atlas does not model).

### Gate criterion
ULYSSES 3DME, with the version recorded, all three states, decays and inverse decays only, and vanishing initial
abundance (primary). It is fed Y and M_i from the primary inputs above.

**η_B > 0 and 0.5 ≤ η_B / 2.46×10⁻¹⁰ ≤ 2** (|Δlog₁₀| ≤ 0.3). That is, η_B between 1.23×10⁻¹⁰ and 4.91×10⁻¹⁰.

Report, not gated:
- the thermal-initial-abundance value (it should agree with the primary to within a few per cent, by the paper's
  statement);
- the 3DMEsct value;
- the spread of η_B over 20 draws of the inputs within their last printed digit (numpy default_rng, seed 20261224), as in B1's
  caveat.

**Justification for the window.** Both calculations use the same Yukawa, masses and CP matrix, with decays and
inverse decays only and Maxwell–Boltzmann rates. They differ in ways that the atlas's own treatment also ignores,
and these effects are not small here:
1. **Spectator effects and flavour coupling.** The paper includes c_B and c_H (Eqs. 57–60), and its washout
   acts on the Higgs asymmetry. ULYSSES 3DME has neither. With K₁τ ≈ 3800 and K₁μ ≈ 57, what survives sits in
   the e (and partly μ) direction. There, coupling to the τ washout through the Higgs asymmetry can move the
   result by tens of per cent (compare Di Bari and King, arXiv:1507.06431, where flavour coupling changes
   N₂-dominated results by O(1) in extreme cases).
2. **Decoherence.** The paper models it with explicit right-handed charged-lepton asymmetries and γ_E (Eqs.
   45–46). ULYSSES damps off-diagonal elements with Im Λ_α. M₁ = 7×10⁹ GeV is in the partly μ-coherent band,
   where the two treatments are not identical.
3. **Smaller items:** the unstated g*, the two-figure output, and input rounding (sin δ moves by about 7%
   across the rounding box).

A factor of 2 is the largest window PLAN Section 7 allows. It is the resolution at which atlas verdicts are
stated, so a pass shows the three-state solver is good at that resolution. **This comparison is less
like-for-like than B1 was meant to be** (B1's paper also had no spectators). If η_B has the right sign and lies
a factor 2–4 outside, the investigation must look first at items 1 and 2 above. It must record what it finds;
the window may not be widened, as for every benchmark.

### Caveats
- **Type-II admixture.** The paper's light-neutrino masses include a type-II term (r_ν/r² = 0.0049; 2% of the
  type-I matrix). It does not enter the N-decay CP asymmetries or washouts, except through E^{I,T}, bounded
  above at 1.4% or less. It does mean low-energy data cannot be used to rebuild Y.
- **Sign.** Fig. 5 plots |Y_B−L|. The positive sign rests on the text value Y_B = 3.1×10⁻¹¹. It is supported by
  the Lagrangian conjugation and the δ rule agreeing, and by our ε signs matching the paper's Eq. 28. As in B1,
  the sign is gated.
- **Same group as B1.** Patel is an author of both. The leptogenesis code, however, is Fong's flavour-covariant
  code (also used by Babu, Di Bari, Fong and Saad, arXiv:2409.03840), not B1's.
- **Version.** arXiv v1 only; the JHEP version was not checked (see above).

### Candidates rejected for B1′ (in addition to the list above)

| Candidate | Reason |
|---|---|
| Babu, Di Bari, Fong, Saad, arXiv:2409.03840 | Independent code (the same as B1′), three RHN, inputs printed (Apps. A–C), η_B numerical. But M₁ = 6.6×10⁴ GeV (NO) and 1.1×10⁴ GeV (IO), far below the atlas range; the Yukawas are also used at two different scales. |
| Babu, Fong, Saad, arXiv:2508.14969 | Same code. M₁ = 9.0×10⁴ GeV, below range. |
| He, Huang, Volkas, Xiao, arXiv:2609.12542 | Printed table with ε, K and η_B for four points (DME with a spectator switch). But M₁ = 4.5×10⁴ to 2.1×10⁷ GeV, near-degenerate pairs (\|ΔM\|/M < 10⁻³), and no printed matrices: they must be rebuilt from running quark or lepton masses. |
| Kaladharan, Saad, arXiv:2308.04497 | Masses in range (5.6×10⁹, 2.13×10¹¹, 2.37×10¹¹ GeV) and Y printed in both mass bases. But: (i) the initial abundance is not stated; (ii) the printed Y and M do not reproduce the light-neutrino data without the authors' REAP running (type-I gives sin²θ₁₂ = 0.459 and sin²θ₂₃ = 0.359 against the fitted 0.304 and 0.449), so self-consistency cannot be checked; (iii) its DME and constants are the same as B1's (Eqs. 62–73 = B1 Eqs. 17–27), whose numerical output could not be reproduced. |
| Patel, arXiv:2212.04095 | DME by B1's procedure; M₁ = 7.0×10⁶ GeV, below range. |
| Fu, King, Marsili, Pascoli, Turner, Zhou, arXiv:2209.00021 | ULYSSES 3DME (not independent). Masses in range (BP1: 4.2×10¹¹, 5.3×10¹¹, 1.7×10¹³ GeV). Not needed as a fallback, since B1′ qualifies. |
| Ding, King, Lu, Qu, arXiv:2206.14675 | Supersymmetric, and computed with ULYSSES. |
| Fong, Meloni, Meroni, Nardi, arXiv:1412.4776 (not assessed under B1) | Assessed now: inputs are in another paper (Dueck and Rodejohann), and outputs are only curves against the vev ratio t_d (Figs. I–II). |
| Di Bari, King, arXiv:1507.06431; Di Bari, Re Fiorentin, arXiv:1705.01935; Di Bari et al., arXiv:1802.07690; Di Bari, Hu, arXiv:2507.06144, 2611.16604 | SO(10)-inspired, so M₁ ≲ 10⁷–10⁸ GeV (for example 5×10⁵ GeV in 1507.06431). η_B comes from analytic or semi-analytic flavoured solutions, not a solved DME at a printed point. |
| Kitabayashi, arXiv:2611.33862 | 200-point statistics; no single printed point. |
| Engelhard, Grossman, Nardi, Nir, hep-ph/0612187 | Qualitative N₂ discussion; no printed point. |
| arXiv:2502.10093, arXiv:2312.08357 | Use ULYSSES; not pursued, since B1′ qualifies. |
