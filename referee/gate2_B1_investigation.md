# Gate 2, benchmark B1 (Mummidi and Patel, arXiv:2109.04050): convention investigation

Independent investigator report. Scratch scripts are in /tmp/b1inv/ (core.py, t1.py, brute.py, mc.py, fit.py,
fit2.py, tab.py, herm.py, lepto.py, eq45.py, dme.py, dme2.py, dme3.py). No repository file other than this one was
written. ULYSSES was not run.

## Verdict in one paragraph

No convention reproduces all of Table I's lepton predictions together, because Table I is not internally
consistent. The convention we already use is the one the paper's Lagrangian fixes, and it reproduces every fitted
observable. It also reproduces the paper's own analytic leptogenesis number **exactly** (Eq. 45 gives
η_B = +6.103×10⁻¹⁰, against the 6.10×10⁻¹⁰ in Table I). That is strong evidence that the leptogenesis Yukawa Y below
is the one the authors used. What does not match is m_ββ, δ and α₃₁. (1) m_ββ = 0.0082 eV is reproduced (0.0083) only
if the Majorana (Takagi) phases of U_ν are dropped, that is if U_ν is taken from the eigenvectors of M_ν M_ν†. The
physical value from Eq. 6 + Eq. 8 is 0.00043 eV, and it does not move under any convention or input rounding. In the
PDG convention, Table I's own angles, masses, δ, α₂₁ and α₃₁ give m_ββ = 0.0007 eV, not 0.0082. (2) δ = 354.6° (cos δ > 0)
cannot be reached by any convention that keeps the angles: |U_τ1| fixes cos δ ≈ −1. It is consistent with δ having
been read from sin δ alone (arcsin), but that cannot be shown. (3) α₂₁ ≈ 180° agrees with the paper. α₃₁ = 123.7° is
not reached (we get 168° to 192°). Separately, our own implementation of their printed DME (Eq. 17), with this Y,
gives η_B ≈ +5×10⁻¹², close to the ULYSSES ±4×10⁻¹². So the 100× gap to 4.2×10⁻¹⁰ is **not** a Yukawa convention problem.

## What the paper fixes (text evidence)

- Eq. 4: −L ⊃ L̄_L Y_e h_d e_R + L̄_L Y_ν h_u ν_R + ½ ν_Rᵀ C⁻¹ F ν_R S. The left index is the doublet. App. A states
  Y_f^diag = U_f† Y_f V_f. So U_e is the left unitary (eigenvectors of Y_e Y_e†), and U_PMNS = U_e† U_ν.
- Eq. 8: M_ν = −v_u² Y_ν M_R⁻¹ Y_νᵀ. Footnote 2: the type-II term is assumed subdominant and is **not** included.
- Integrating out ν_R from Eq. 4 gives M_ν = U_ν diag(m) U_νᵀ. The ν_R mass term ν_Rᵀ M_R ν_R needs U_νRᵀ M_R U_νR
  diagonal, so U_νR = W* with M_R = W diag(M) Wᵀ. That gives Y = U_e† Y_ν W*, the same as the CONVENTIONS Takagi rule.
  Check: −v_u² Y diag(1/M) Yᵀ rebuilds U_e† M_ν U_e* to 1×10⁻¹³.
- PDG parametrisation (ref. [63]); m_ββ = |Σ U_ei² m_i| (text before Table I). Eq. 44 labels K_2τ ∝ |Y_32|², so
  Y has rows = flavours and columns = N_j (our convention).

## Hypotheses tested (Eq. B1 inputs throughout)

1. Every combination of Y_e ∈ {H′−3F′, H′+3F′, H′−3F′*, H′+F′}, Y_ν ∈ {r(H′−3sF′), s→s*, F′→F′*, both, sign flips},
   M_R ∈ {F′, F′*}, seesaw forms {Y M⁻¹ Yᵀ, Y† M⁻¹ Y*, Y M*⁻¹ Yᵀ}, U_e from Y_eY_e† or Y_e†Y_e, and U_ν or U_ν* (brute.py).
   Only the variants that are the same physics as ours (or its overall CP conjugate) reproduce the angles.
   All of them give δ = 176.9° (or 183.1° conjugated), α₂₁ = 176.9° (183.1°), α₃₁ = 168.4° (191.6°),
   m_ν1 = 0.00600 eV, m_β = 0.0108 eV and **m_ββ = 0.00043 eV**.
2. Input rounding (mc.py): uniform perturbations within the last printed digit of every entry of H′, F′, r and s.
   δ ranges over 146° to 210° (cos δ < 0 always), α₃₁ over 136° to 205°, and m_ββ stays at 0.00042 to 0.00043 eV.
   Refitting within the rounding box so that s12, s23, s13, Δm² and m_ν1 match Table I exactly (fit.py, fit2.py) gives δ = 170.5°
   (189.5°), α₂₁ = 180.6°, α₃₁ = 177.7° and m_ββ = 0.0004 eV. Asking the fit to also hit δ = 354.6°, α₃₁ = 123.7° or
   m_ββ = 0.0082 fails: the cost goes up by roughly 10³ to 10⁵ and the angles are lost.
3. Table I self-consistency (tab.py): its s12, s23, s13, Δm², m_ν1, δ, α₂₁ and α₃₁ in the PDG formula give m_ββ = 0.0007 eV.
   Other phase conventions (no ½, α without δ) give 0.0061 to 0.0071 eV. The maximum possible is 0.0084 eV.
   0.0082 eV needs nearly aligned phases, which α₂₁ = 181.8° rules out in any convention with the ½.
4. Phase-dropped U_ν (herm.py): U_ν from eigh(M_ν M_ν†), with any natural column normalisation, gives
   m_ββ = 0.0083 to 0.0084 eV (matching Table I and Fig. 3's 4 to 9 meV spread). δ is unchanged (it is rephasing
   invariant), and α₂₁, α₃₁ ≈ 0. This is the only route to 0.0082. It is probably how the paper got m_ββ, but then
   the α's in Table I came from somewhere else.
5. Type-II term: excluded by the paper itself (footnote 2), so it was not fitted. A free complex type-II coefficient
   could be tuned to match anything, so testing it would show nothing.

## Match quality of the adopted convention (Y = U_e† Y_ν W*, PMNS = U_e† U_ν, M_ν = U_ν m U_νᵀ)

| quantity | ours (Eq. B1) | Table I |
|---|---|---|
| s²12, s²23, s²13 | 0.3132, 0.5519, 0.02250 | 0.311, 0.554, 0.02229 |
| Δm²21, Δm²31 [eV²] | 7.446e-5, 2.544e-3 | 7.48e-5, 2.517e-3 |
| m_ν1, m_β [eV] | 0.00600, 0.0108 | 0.0060, 0.0108 |
| y_e, y_μ, y_τ | 2.165e-6, 4.678e-4, 7.750e-3 | 2.18e-6, 4.68e-4, 7.75e-3 |
| M_N1,2,3 [GeV] | 4.357e9, 1.970e11, 8.859e11 | 4.36e9, 1.97e11, 8.86e11 |
| η_B from Eq. 45 (g* = 106.75, M_P = 1.22e19) | **+6.103e-10** | 6.10e-10 |
| δ, α₂₁, α₃₁ | 176.9°, 176.9°, 168.4° | 354.6°, 181.8°, 123.7° |
| m_ββ [eV] | 0.00043 (0.0083 if Majorana phases dropped) | 0.0082 |

Eq. 45 also picks out the conjugation. The overall CP conjugate of Y gives −6.10e-10, Y = U_e† Y_ν W gives +1.26e-10,
and the U_e* variants give −2.4e-11 and −6.5e-12. So the sign and the factor both pick the Y below.

## Leptogenesis Yukawa (charged-lepton mass basis; rows e, μ, τ; columns N1, N2, N3 ascending)

```
e   -1.88997e-04 +5.20318e-04i | +4.80057e-04 -2.67672e-03i | +8.51695e-03 +3.31317e-03i
mu  +7.88111e-05 +3.42214e-03i | +1.60398e-04 +4.19507e-03i | +3.45802e-02 +2.72104e-03i
tau -2.46040e-02 -1.20840e-02i | +1.16983e-01 +4.12030e-02i | -1.92501e-01 +4.28570e-01i
M = 4.35744e9, 1.97019e11, 8.85872e11 GeV
```
(U_e is fixed by Takagi of Y_e, Y_e = U_e diag(y) U_eᵀ, so its column phases make U_e† Y_e U_e* real and positive.
Rephasing the rows of Y does not change K or the diagonal ε.) For reference, Eq. 23 gives ε₂τ = −4.99e-4,
ε₂μ = +1.44e-6, ε₂e = −3.29e-7, and K₁α = (1.99, 76.1, 4880), K₂α = (1.06, 2.53, 2210), with p₁₂ = 0.552.

## The η_B gap is not a convention problem (outside the brief, offered as a lead)

My own Python solve of their Eq. 17 to 27 as printed (three states, thermal start, Eq. 27 damping, flavours ordered
e, μ, τ with damping applied to the τ and μ indices; dme.py) gives η_B = +5.3e-12 (thermal) and +1.6e-13 (zero
abundance), close to ULYSSES. The paper's footnote 3 says thermal and zero give the same result, so the large
thermal/zero spread is itself a disagreement. The reason: N1's τ washout rate (K₁τ ≈ 4900) far exceeds the τ
decoherence rate (Im Λ_τ/Hz ≈ 130 at M1), so N1 washes out coherently along ℓ₁. The two-flavour assumption behind
Eq. 45 then fails. Scaling the damping up by 10 to 10⁴ gives about −1×10⁻¹⁰ (the wrong sign). With no damping at all
the result is +1.1×10⁻⁹. Nothing I tried gives +4.2×10⁻¹⁰. The paper's numerical result therefore appears to rest on
something not printed (damping constants, terms, or the code). It does not rest on Y.

## Possible memory note
None from memory was used.
