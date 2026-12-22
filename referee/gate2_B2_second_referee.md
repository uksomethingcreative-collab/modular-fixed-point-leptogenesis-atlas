# Gate 2, B2: second (adversarial) referee of the "halved MSSM washout" claim

Second referee, 22 December 2026. The only repository file written is this report. Scratch work is in `/tmp/b2ref2/`
(`papers/` holds the arXiv PDFs and their text, `scripts/be.py`, `scripts/be_scat.py` and `scripts/akr_eta.py` are my
own solvers, written without using the auditor's scripts). Sources read: AKR hep-ph/0609038v4 (Eqs. 3-34, Fig. 1);
Chen, Ding, King, Li 1906.11414 (Eqs. 22-52); GNRRS hep-ph/0310123 (Sec. 5, Figs. 8 and 11); Plümacher's thesis
hep-ph/9807557 (Ch. 3-4, Eqs. 3.28-3.30, 4.5-4.6); Davidson, Nardi, Nir 0802.2962 (Sec. 10.1); Fong, Nardi, Riotto
1301.3062 (Sec. 1.5); Fong, Gonzalez-Garcia, Nardi, Racker 1009.0003 (Eqs. 3.2-3.5, A.4-A.7).

## Verdict

**CONFIRMED, with one qualification on the size of the factor.** The washout term in Chen et al. Eq. 41-42 (and in
AKR's own numerics) is too weak. No consistent counting gives the published coefficient. Within Maxwell-Boltzmann
(MB) counting, which is the approximation AKR and Chen state they use and the one used by Plümacher, GNRRS and the
DNN/FNR estimates, the physical washout is **exactly twice** the published one. For this benchmark that makes the
published MSSM Y_B **×2.25 too high** (my solver: 8.700e-11 literal against 3.861e-11 physical at M1 = 3.992e10 GeV).
The qualification: if the slepton asymmetry is related to the chemical potential with quantum statistics (bosons
carry twice the fermion asymmetry, as in FGNR 1009.0003 and the FNR review), the correct factor is **4/3**, not 2, and
the published Y_B is ×1.41 too high. Either way the published form is wrong in the same direction. The ×2.25 number
belongs to the MB convention.

## 1. Derivation from first principles (MB statistics, superequilibrium)

Conventions follow AKR. K_α ≡ (Γ(N→ℓ_α H_u) + Γ(N→ℓ̄_α H̄_u))/H(M1) (AKR Eq. 7, 24). This is **one channel pair**.
By supersymmetry (AKR Eq. 23-24, Plümacher Eqs. 3.28-3.29):
- N (Majorana fermion, 2 dof) has four channels, ℓH, ℓ̄H̄, ℓ̃H̃, ℓ̃*H̃bar, each with width K_αH/2. The total N width
  into flavour α is 2K_αH (this is why AKR Eq. 20 has 2K).
- Ñ and Ñ* (one complex scalar, 2 real dof in total, Y_Ñ^eq = Y_N^eq, AKR Eq. 26) each decay with width 2K_αH:
  Ñ→ℓ̃H_u, Ñ→ℓ̄ H̃bar and the conjugates for Ñ*, each channel K_αH.
- The reaction density of all N channels in flavour α is γ_N^α = s Y_N^eq (K1/K2) 2K_α H. The same holds for Ñ+Ñ*.

**Washout.** With MB statistics and a fast elastic bath, the inverse-decay rate of a channel X Y → N is
γ_ch e^{(μ_X+μ_Y)/T}. Set μ_H = 0 (A-matrix and C effects factor out identically in both forms). Each conjugate pair
of channels then gives dn_L/dt ⊃ -γ_ch(e^{μ/T} - e^{-μ/T}) ≈ -2γ_ch μ/T. The pairs are:
- N: (ℓH, ℓ̄H̄) and (ℓ̃H̃, ℓ̃*H̃bar). Each γ_ch = γ_N^α/4, so the total is -γ_N^α μ/T.
- Ñ, Ñ*: (Ñ→ℓ̃H, Ñ*→ℓ̃*H*) and (Ñ*→ℓH̃, Ñ→ℓ̄H̃bar). Each γ_ch = γ_N^α/4, so the total is -γ_N^α μ/T.
- Sum: d(Δℓ + Δℓ̃)/dt = -2 γ_N^α μ/T.

**The asymmetry variable.** ℓ_α is a Weyl doublet with 2 dof, and ℓ̄ has another 2. ℓ̃_α is a complex scalar doublet:
2 dof, and ℓ̃* another 2. In MB, n^eq per dof is the same for bosons and fermions, so n_ℓ̃^eq = n_ℓ^eq. This is AKR's
Y_ℓ^eq = 45/(π^4 g*), which is the 2-dof doublet value. Superequilibrium gives μ_ℓ = μ_ℓ̃ = μ, so
Δℓ = Δℓ̃ = 2 n_ℓ^eq μ/T and Ŷ = Δℓ + Δℓ̃ = 4 n_ℓ^eq μ/T (per s).

**Result.** dŶ_α/dz ⊃ -(z/sH)·2γ_N^α·Ŷ/(4 Y_ℓ^eq s) = -K_α z (K1/K2) Y_N^eq Ŷ_α/Y_ℓ^eq. Written in AKR's form:
K_α z (K1/K2) f2 (Y_N^eq + Y_Ñ^eq) ΣAŶ / **Y_ℓ^eq** with f2 → 1/2. That is equivalent to
f2 → 1 with denominator Y_ℓ^eq + Y_ℓ̃^eq. Chen Eq. 42 uses Ŷ_ℓ^eq = Y_ℓ^eq + Y_ℓ̃^eq **and** f2 → 1/2 (f1 = 2f2,
Eq. 27, the SM functions, which AKR say are "approximately unchanged"). So the published term is half the MB value.

**Check on the SM side.** The same counting with one pair of width K_αH, and Y = 2n^eq μ/T, gives (γ_D^α/2) Y/Y_ℓ^eq.
That is AKR Eq. 4, the standard form, so the normalisations are consistent.

**Cross-check with an independent formalism.** Plümacher's MSSM equations (thesis Eqs. 4.5-4.6, which GNRRS adopt)
keep Y_Lf and Y_Ls separate. Each is washed with its own equilibrium density:
dY_Lf ⊃ -(z/sH) ½(Y_Lf/Y_l^eq)(½γ_N + γ_Ñ^(2)), and the same for Y_Ls with Y_l̃^eq. Here γ_N = 2γ_Ñ^(2)
(Eq. 3.30). Summing at μ_f = μ_s gives -(γ_N/2) Ŷ/Y_l^eq, which is identical to the result above.
FGNR 1009.0003 Eq. A.4 has the same rate structure: -½ Σ(Y_Δx/Y_x^eq)(γ_Ñ^α + ½γ_N^α) = -2γ_N μ.

**Ratio to the SM washout.**
- At equal Yukawa, the MSSM washout rate is 2× the SM rate: twice the channels, twice the heavy species, and half the
  rate per unit asymmetry because the asymmetry is shared by twice as many carriers.
- H is larger by √(228.75/106.75) = 1.464, and m*_MSSM = sin²β·1.58 meV absorbs this.
- At equal m̃ = |λ|²v_u²/M, the effective washout strength relative to the SM is therefore 2/(1.464 sin²β) = 1.37/sin²β
  in MB. The published form gives 0.68/sin²β.

**Factor-2 bookkeeping.** Doublet components are in Y_ℓ^eq (2 dof) on both sides. Fermion vs scalar dof are equal in
MB. The two heavy species are written explicitly as (Y_N^eq + Y_Ñ^eq). Two channels per heavy state per flavour give
total width 2K_α. The asymmetry is normalised as particle + sparticle, which doubles the carriers. Net: the published
form drops one factor of 2.

**Quantum-statistics caveat.** With Δn_b = (g/3)T²μ and Δn_f = (g/6)T²μ (FNR Eq. 1.85, "Y_Δb = 2Y_Δf"), the combined
asymmetry is Ŷ = 3Δℓ rather than 2Δℓ. The washout per unit Ŷ is then (2·2)/3 = **4/3** of the SM-like coefficient,
again against 1 in the published form. This is the treatment used by FGNR. It applies only if the slepton asymmetry is
counted with Bose statistics. AKR and Chen say explicitly that they use MB "for both fermions and scalars".

## 2. Literature values for the MSSM/SM washout

- **Davidson, Nardi, Nir (0802.2962, Sec. 10.1, item 4):** "the associated inverse-decay reactions double the washout
  rates" at fixed Yukawa couplings. Item 5 adds a √2 from H. The result is Y_B^MSSM/Y_B^SM ≈ √2 in strong washout
  (Eq. 10.1).
- **Fong, Nardi, Riotto (1301.3062, Eq. 1.84):** the same √2 (strong) and 2√2 (weak).
  - With the published (halved) washout, the same counting gives 2√2 in strong washout. Chen's equal-M1 ratio is 2.94,
    which follows the halved pattern. The physical value is 1.28-1.31, which follows the √2 pattern (minus sin²β and A
    effects).
- **Plümacher (hep-ph/9807557):** the equations are as in Sec. 1 (the physical form). The conclusion (Sec. 5) reads,
  briefly quoted: "wash-out processes which are stronger than in the latter [the SM]".
- **GNRRS (hep-ph/0310123):** these use Plümacher's MSSM cross sections. I read their thermal-N1 figures from my own
  pixel measurements. The SM η = 0.1, 1e-2 and 1e-3 contours sit at m̃1 ≈ 0.0042, 0.026 and 0.195 eV. The MSSM contours
  sit at ≈ 0.0031, 0.018 and 0.139 eV. The ratio is 1.37-1.42, against a predicted 1.38 (MB physical, tan β ≈ 10),
  0.92 (QS, 4/3) and 0.69 (published form). GNRRS's numerics agree with the factor 2 and exclude the halved form. They
  use MB, so they do not test the 4/3 alternative.
- **FGNR (1009.0003):** the rate structure is the same as mine, with quantum-statistics asymmetries. That implies 4/3,
  not 1.

None of these sources supports a coefficient of 1 (the published form).

## 3. Attempts to refute

- **Does a normalisation of Ŷ or K compensate?** No. AKR Eq. 24 fixes K_α as one channel pair. Eq. 20 (2K for N
  production) is consistent with that. Ŷ is defined as Y_ℓ + Y_ℓ̃ (below Eq. 22), and Eq. 33 normalises η to
  ε(Y_N^eq + Y_Ñ^eq). I checked that the source term 2εK per species reproduces η = 1 for a thermal population with
  no washout. That confirms the source normalisation is right, and only the washout term is off.
- **Is m* hiding the factor?** No. m*_MSSM = sin²β·1.58 meV is exactly 1.08 meV·√(g*ratio)·sin²β, so it carries only
  H and v_u. It has no factor of 2.
- **Did AKR mean Ŷ^eq = Y_ℓ^eq?** Their text ("used Y_ℓ̃^eq ≈ Y_ℓ^eq to combine the washout terms") is ambiguous. Their
  numerics, however, use the halved form. My own solver (`akr_eta.py`, no scatterings, K/|AK| = 100) gives η at
  |AK| = 1, 3.16, 10 and 100 of:
  - published form: 0.168, 0.121, 0.031, 0.0020
  - MB physical: 0.161, 0.056, 0.013, 0.0009
  - My reading of AKR Fig. 1 (re-rendered from the PDF): ≈ 0.20, 0.11, 0.028, 0.002. This matches the published form.
  Chen Eq. 42 states the halved denominator explicitly.
- **Does the paper's own solve use these equations?** Yes. My independent solver (`be_scat.py`, Chen Eqs. 27-28 and
  41-43, zero initial abundance) gives Y_B = 8.700e-11 at M1 = 3.992e10 GeV with the published term (the paper needs
  8.7e-11). It gives 3.861e-11 with the MB-physical term, a ratio of 2.253, and 6.19e-11 with the quantum-statistics
  term, a ratio of 1.405. Without scatterings (`be.py`) the corresponding ratios are 2.36 and 1.44, and the MSSM/SM
  ratio at equal M1 is 3.02 (published) against 1.28 (MB). Both agree with the first auditor's table.
- **Erratum or published discussion?** INSPIRE (recid 725384, JCAP 0611:011, 152 citations) records no erratum. arXiv
  v4 (14 Dec 2006) keeps Eq. 22 unchanged. I screened the titles of all 152 citing records. Only the supersymmetric
  ones were checked further: King et al. 0806.0330 (E6SSM) and Björkeroth et al. 1608.04911. Neither discusses the
  point. FGNR 1009.0003 uses a different, correct structure but does not comment on AKR. I did not read every citing
  paper in full, so a discussion elsewhere cannot be ruled out. I found none.

## 4. What this means for the gate

The first auditor's conclusion stands. The solver's factor-2 (MB) washout is the physical one under the convention the
benchmark itself declares. The published MSSM B2 value (and the 2.95 ratio target) has a washout that is too weak.
I recommend recording B2 as a benchmark-side defect. The quantum-statistics alternative (factor 4/3, Y_B ×1.41 rather
than ×2.25) should be quoted as a convention systematic. It does not rescue the published number either: with the
quantum-statistics term the paper's equations give 6.19e-11, not 8.7e-11. The auditor's separate sin²β fix in
`mssm_dme.py` is unaffected by this report and I did not re-check it.
