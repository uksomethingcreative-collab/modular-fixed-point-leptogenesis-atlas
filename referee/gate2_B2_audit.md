# Gate 2, B2 audit: why the supersymmetric enhancement is x1.3 in our solver and x2.95 in Chen, Ding, King and Li

Independent auditor, 22 December 2026. No repository file other than this report was changed. Scratch scripts are in
`/tmp/b2audit/scripts/` (`ours.py`, `paper_be.py`, `akr_fig1.py`) and `/tmp/b2audit/mod/` (a patched scratch copy of
`mssm_dme.py` with switches for m* and sin^2 beta). Sources read: 1906.11414 (Eqs. 22-52), Antusch, King and Riotto
hep-ph/0609038 (AKR, Eqs. 3-34 and Fig. 1), and Giudice, Notari, Raidal, Riotto and Strumia hep-ph/0310123 (GNRRS,
Section 5 and Figs. 8 and 11), all fetched from arXiv.

## 1. Result in one paragraph

The paper's printed equations, solved literally, give **exactly** its published numbers: SM Y_B = 8.705e-11 at
M1 = 1.176e11 GeV (they need M1 = 1.1753e11 for 8.7e-11), and MSSM Y_B = 8.706e-11 at M1 = 3.992e10 GeV (they need
3.9894e10). So the paper solved what it printed. The factor between the paper and us in the MSSM/SM ratio is one
term: **the MSSM washout in Eq. 41 is half the physical one**. The cause is the denominator Ŷ_ℓ^eq = Y_ℓ^eq + Y_ℓ̃^eq
(Eq. 42). The paper takes this from AKR, whose own Fig. 1 was computed the same way. The physical washout of the
combined lepton+slepton asymmetry has Y_ℓ^eq (a single species) in the denominator. That is what our solver does.
With this one change, the paper's own equations give MSSM/SM = 1.305 at equal M1, which is our 1.305. GNRRS's full
MSSM computation agrees with the physical washout and not with AKR's. **Our solver is right on this point. The
paper's 2.95 is wrong by a factor of 2.25 in Y_B.** We do have one small error of our own: sin^2 beta is missing
from m*_MSSM (x0.955 on Y_B at tan beta = 5).

## 2. Term-by-term comparison (tan beta = 5, M1 = 3.992e10 GeV, M2 = 1e3 M1)

| Item | Paper (Eqs.) | Ours (`mssm_dme.py`) | Effect on Y_B | Verdict |
|---|---|---|---|---|
| CP asymmetry | eps_mu = -(45/32pi)(M1/M2)b^2 = -1.99065e-6, eps_tau = -3.98129e-7 (Eq. 47) | eps_matrix(susy=True): 1.99065e-6, 3.98130e-7 (exact loop functions; magnitudes agree to <1e-5; the sign follows our Di Bari convention, Y_B > 0 with the conjugated Yukawa) | none | agrees |
| SM asymmetry | -9.576e-7, -1.915e-7 (Eq. 34) | 9.570e-7, 1.914e-7 (v = 174 vs 173.95) | 0.06% | agrees |
| Source | K(eps+eps~) per species with relaxation 2K, i.e. eps per decay, two species (AKR Eq. 33 normalisation) | ns * eps * D(Kd = 2K): the same | none | agrees |
| N, Ñ abundances | Y^eq = 45 z^2 K2/(2 pi^4 g*), g* = 228.75, each | 3/8 z^2 K2 per species, g* dilution in `conv` | none | agrees |
| Washout parameter per flavour | K_mu = K_tau = m_a/(sin^2 beta * 1.58 meV) = 14.722 (Eq. 51); SM 20.709 | Kw_alpha = m_a/(1.0 meV * sqrt(228.75/106.75)) = 15.279; SM 22.366 | (a) 1.0 vs 1.08 meV base (the ULYSSES default `mstar = 1.0e-12`): x0.913 MSSM, x0.911 SM, cancels in the ratio. (b) missing sin^2 beta: our MSSM K is 3.8% too small, Y_B x1.047 too high | (a) a legitimate convention; (b) **our error** |
| Washout strength of the asymmetry (the key term) | K_alpha z K1/K2 f2 (Y_N^eq + Y_Ñ^eq) A Ŷ / Ŷ_ℓ^eq with Ŷ_ℓ^eq = 2 Y_ℓ^eq and f2 -> 1/2. Net K_alpha z^3 K1/4 A Ŷ, the same form as the SM | ns * (1/2) W {P, n} = 2 W(Kw) = Kw z^3 K1/2. Twice the SM form per K | **x2.254 (paper's MSSM Y_B is 2.25 times too high)**; ratio 2.94 -> 1.305 | **paper-side error** (inherited from AKR) |
| A^MSSM (Eq. 43), A^SM (Eq. 26) | included | omitted (A = -1) | x1.785 MSSM, x1.762 SM (with scatterings); changes the ratio by 1.3% | legitimate difference of treatment, but large in absolute terms |
| Delta L = 1 scatterings, f1 = 2 f2 (Eqs. 27-28) | included | omitted | x0.829 MSSM (A = -1), x0.815 SM; changes the ratio by 1.2% | legitimate difference of treatment |
| B conversion | Y_B = (10/31) Σ Ŷ (MSSM), (12/37) Σ Y (SM) | conv = 0.013 (8/23)/(28/79)(106.75/228.75), η_B/7.04 | paper/ours per unit asymmetry: x1.027 MSSM, x1.0135 SM | legitimate (sphaleron factor choice) |
| Density matrix, N2, decoherence vs two-flavour Boltzmann | N1 only, Boltzmann | 3x3 density matrix, N2 included | 0.2% (MSSM), 2.5% (SM) | negligible |

## 3. The washout term in detail

The AKR rates (their Eqs. 23-24) give, per flavour, Γ(N→ℓH_u) + Γ(N→ℓ̄H̄_u) = K_α H, the same for the slepton channel
and for the conjugate decays of Ñ and Ñ*. The ℓ and ℓ̃ asymmetries in the MB, superequilibrium approximation are
Δℓ = Δℓ̃ = 2 n^eq μ/T, so Ŷ = 4 n^eq μ/T. Summing the eight inverse-decay channels gives
dŶ_α/dz ⊃ -K_α z (K1/K2) (1/2)(Y_N^eq + Y_Ñ^eq) Ŷ_α / **Y_ℓ^eq**. That is AKR's Eq. 22 with f2 = 1/2 and
Ŷ^eq = Y_ℓ^eq, a single species. AKR's text says they used Y_ℓ̃^eq ≈ Y_ℓ^eq "to combine" the two terms, which is
consistent with this. But the paper's Eq. 42 defines Ŷ_ℓ^eq = Y_ℓ̃^eq + Y_ℓ^eq, which halves the term. As a check on
the SM side, the same counting gives AKR's SM Eq. 4 (γ_D^α/2) Y_ℓ/Y_ℓ^eq, the standard W_ID = K z^3 K1/4.

Evidence for which reading each source used:
- **Chen et al. numerics:** the literal (halved) form reproduces Eq. 39 and Eq. 52 to 0.07% (Section 1). With the
  physical form, 8.7e-11 needs M1 = 9.0e10 GeV, not 3.992e10.
- **AKR numerics:** we read AKR's Fig. 1 (MSSM efficiency, zero start) at |A K| = 1, 3, 10, 100 as about 0.20, 0.10,
  0.025, 0.002. The literal form gives 0.216, 0.104, 0.024, 0.0017. The physical form gives 0.158, 0.045, 0.011,
  0.0008 (`akr_fig1.py`). So AKR's figure was computed with the halved washout too.
- **GNRRS (an independent full MSSM computation, thermal start):** we read the contour positions off Figs. 8 and 11
  at m_N1 = 1e10 GeV. η = 1e-2 sits at m̃1 = 0.0254 eV in the SM and 0.0186 eV in the MSSM; η = 1e-3 sits at 0.19
  and 0.138 eV. The MSSM needs a 0.73 times smaller m̃1 for the same η, so its effective K is 1.37 times the SM's.
  The physical form predicts 2/(sqrt(228.75/106.75) sin^2 beta) = 1.38 at tan beta about 10. The AKR/Chen form
  predicts 0.69. GNRRS agrees with our solver.
- **Our solver:** setting `wfac = 0.5` (the paper's washout) gives MSSM Y_B = 5.58e-11 and ratio 2.99, against the
  paper's 2.95. That one switch closes the gap.

## 4. Independent solver (`/tmp/b2audit/scripts/paper_be.py`)

Two flavours (e+μ, τ), N1 only, Eqs. 23-28 and 40-43 as printed, zero initial abundance. Y_B values (×1e-11):

| f1, f2 scatterings | A | SM, M1 = 1.176e11 | MSSM literal (Ŷ^eq = 2Y^eq) | MSSM physical (Ŷ^eq = Y^eq) | MSSM/SM at equal M1, literal / physical |
|---|---|---|---|---|---|
| yes | paper | **8.705** | **8.706** | 3.863 | **2.941** / **1.305** |
| yes | -1 | 4.939 | 4.808 | 2.164 | 2.864 / 1.289 |
| no | paper | 10.97 | 11.25 | 4.767 | 3.019 / 1.280 |
| no | -1 | 6.057 | 5.990 | 2.611 | 2.913 / 1.270 |

Our solver at the same treatment (no A, no scatterings), with m* = 1.08 meV and sin^2 beta added: MSSM 2.546, SM
(1.176e11) 6.130. The independent solver at the same treatment, scaled by the conversion-factor difference, gives
2.542 and 6.139. They agree to 0.2%. So our solver integrates the physical equations correctly.

## 5. Full accounting of ours (2.435e-11) against the paper (8.7e-11), MSSM

2.435 × 0.955 (sin^2 β fix) × 1.095 (m* 1.0 → 1.08 meV) × 1.027 (10/31 conversion) × 0.829 (scatterings) × 1.785
(A^MSSM) × 2.254 (paper's halved washout) = 8.72, against 8.706 from the literal solve. SM (5.587e-11 → 8.705e-11):
× 1.097 (m*) × 1.0135 (12/37) × 0.975 (density matrix/N2) × 0.815 (scatterings) × 1.762 (A^SM).

## 6. Conclusions

1. **Paper-side (the cause of the gate failure):** MSSM washout halved by Ŷ_ℓ^eq = Y_ℓ + Y_ℓ̃ in Eq. 42, as in AKR's
   own numerics. This accounts for a factor of 2.25 in the MSSM Y_B and 2.94/1.305 = 2.25 in the ratio. The
   pre-registered ratio target 2.95 carries this error. With the physical washout, the paper's own equations give
   1.305, equal to ours.
2. **Our error, small:** `pipeline/atlas/solvers/mssm_dme.py` line 63,
   `mstar=1.0e-12*np.sqrt(gstar/106.75)`, should be `mstar=1.0e-12*np.sqrt(gstar/106.75)*sb**2`. The reason:
   m̃ = |h_sm|^2 V^2/M = |h|^2 v_u^2/M, so m* must carry v_u^2, as in AKR Eq. 25 and the paper's Eq. 49. Effect on
   Y_B: x0.955 at tan β = 5 (ratio 1.305 → 1.246), about x0.99 at tan β = 10, larger at small tan β (sin^2 β = 0.8
   at tan β = 2). The header comment ("in m~ with v_u") should be corrected to match. Gate 1 should be re-checked
   after the fix. Expect shifts of a few per cent at the A5 tan β values.
3. **Legitimate differences, not errors:** the omission of A (x1.76-1.79) and of ΔL = 1 scatterings (x0.81-0.83).
   Together they give about x1.45 in absolute Y_B and cancel in the ratio to 1-3%. The m* base of 1.0 meV is the
   ULYSSES default (x0.91, common to SM and MSSM). The sphaleron conversion (10/31 vs 8/23) changes the ratio by
   1.3%. These explain the SM 0.64 completely (Section 5).
4. The superequilibrium factor-2 convention in our solver (`ns*0.5*W`, i.e. total 2W(K)) is the physical one. The
   paper's choice is half of it (`wfac = 0.5`). That is below the low end of the pre-registered band (the ×4/3
   value, Y_B = 3.94e-11), and that band therefore does not reach the paper's 8.7e-11.
5. A gate decision for Josh: B2's published MSSM value is not physical. We recommend recording it as caused by the
   benchmark (as with B1 and B3), with the sin^2 β fix applied and re-run.
