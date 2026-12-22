# Gate 2, B1′ (Fong & Patel, arXiv:2505.06391): investigation of the factor 0.40

Independent investigator, 2026-12-22. No repository file other than this report was changed. Scratch code is in
`/tmp/b1p/scripts/` (not kept): `common.py` (inputs), `task1.py` (ULYSSES), `dme.py` (independent solver),
`check_E.py`, `chain.py`, `extra.py`. Python 3 with numpy/scipy; ULYSSES 3.0.2 from the cached source.

## Verdict

The factor 0.40 comes from **legitimate differences of treatment**. There is no evidence of an error on either side.

- My own solver of the paper's printed equations (Eqs. 42–63, N only) gives Y_B−L = 9.51e-11 from a zero start
  and 9.86e-11 from a thermal start. The paper gives 9.84e-11 (Y_B = 3.1e-11 / 0.315). So the paper's number
  is reproduced to 3.4% (zero start) and 0.2% (thermal start).
- The same solver, with each feature switched to ULYSSES's treatment, gives 3.927e-11. ULYSSES 3DME itself gives
  3.933e-11 (η_B = 9.813e-11). That is an agreement of 0.2%.
- Most of the deficit comes from one thing: the paper's explicit charged-lepton Yukawa interactions. They put part
  of the τ asymmetry into right-handed τ_R, where N₁'s very strong washout (K₁τ ≈ 3800) cannot reach it.
  ULYSSES's commutator damping has no such reservoir. Its τ decoherence rate is also 3.4 times the rate implied by
  the paper's γ_E.

## 1. Reproduction of our number

The atlas Yukawa was built as in BENCHMARKS B1′:
- Y_ν = r(H − 3sF), M = v_R F, Y_e = H − 3F;
- Takagi with `atlas.conventions`;
- Y = U_e† Y_m, the gate-2 choice ('U', no conjugation).

Results:
- Masses: 7.1476e9, 2.7909e11, 1.4337e12 GeV.
- Type-I angles: s²₁₂ = 0.3035, s²₁₃ = 0.02187, s²₂₃ = 0.5489, δ = 219.0°, so sin δ = −0.629.
- ULYSSES 3DME: η_B = 9.813e-11 from a zero start and 9.868e-11 from a thermal start. That is Y_B−L = 3.933e-11,
  ratio 0.399. This reproduces `gate2/B1prime.json`; the last digit differs because odeintw was installed
  separately here.

Consistency between the two sides:
- The paper's basis y = U_M r(H − 3sF)* satisfies y† = Y_m exactly.
- Rotating to the y_E mass basis gives (y U_e)† = atlas Y.
- **ULYSSES's full CP matrices ε_j,ab equal −E_j of the paper's Eq. 28 entry by entry**: relative difference 2e-6
  for N₁ and below 1e-13 for N₂ and N₃. The minus sign is ULYSSES's B−L convention.
- ULYSSES's projector c cᵀ* equals the paper's P₁ to 2e-16.
- So both codes see the same CP sources and projectors, including the off-diagonal entries.

## 2. Independent solver of the paper's equations

`dme.py` implements the following, as printed:
- Eq. 50, with the Maxwell–Boltzmann N_eq and γ_Nj of Eq. 53, and Γ_j = (yy†)_jj M_j/8π.
- Eqs. 45–46 for Y_Δ̃ and Y_ΔE, with the full y_E and γ_E = 5e-3 T⁴/6.
- The source and washout of Eq. 48, with the projectors P_j.
- Eqs. 57–60: c_B with T_B = 2.3e12 GeV; c_H stepwise 1, 2/3, 14/23, 2/5, 4/13, 3/10, 1/4, 2/11 at the
  printed thresholds, integrated piecewise between them.
- Eq. 61 for the output.
- Constants: Y^nor = 15/(8π²g*), g* = 106.75, M_Pl = 1.22e19 GeV.
- The equations are linear, so the integration uses Radau in ln z with the exact Jacobian, from T = 1e14 GeV to
  z = M₁/T = 1000.

**Frame.** The column positions of the conjugation stars in Eq. 28 put y* on the left index: E_ab ∋ y*_ja y_kb,
which is also what makes the diagonal of Eq. 28 equal Eq. 24. This frame is therefore used throughout, with
P_ab = y*_ja y_jb/(yy†)_jj and y_E†y_E on the doublet side. ULYSSES uses the same frame (section 1). A
deliberately inconsistent frame (E transposed) gives −2.4e-10, so the frame matters and the choice is not free.

Checks on the solver:
- It gives identical results in the original lepton basis and in the y_E mass basis (9.5062e-11 both), so it is
  flavour-covariant.
- Starting at T₀ = 1e13 GeV instead gives 9.524e-11.
- g* = 112.75 instead of 106.75 gives 9.565e-11.

| run | Y_B−L |
|---|---|
| Paper equations, zero start | 9.506e-11 (Y_B = 2.99e-11) |
| Paper equations, thermal start | 9.864e-11 (Y_B = 3.11e-11) |
| **Paper published** | **9.84e-11 (Y_B = 3.1e-11)** |

## 3. Decomposition, switching to ULYSSES's treatment one step at a time

| step | change | Y_B−L | factor |
|---|---|---|---|
| P0 | paper, all features (zero start) | 9.506e-11 | — |
| a | spectators off: Y_Δℓ = −Y_Δ̃, Y_Δh = 0 (explicit y_E and Y_ΔE kept) | 1.537e-10 | ×1.617 |
| | (a, part) c_B → 1 only | 9.507e-11 | ×1.000 |
| | (a, part) Y_Δh = 0 only | 1.981e-10 | ×2.08 |
| b-i | explicit y_E → commutator damping at the paper-equivalent rate Γ_α = 2.5e-3 y_α² T; no Y_ΔE reservoir | 5.698e-11 | ×0.371 |
| b-ii | ULYSSES damping widths (Γ_τ = 4.85e-8 M_Pl/M₁, Γ_μ = 1.7e-10 M_Pl/M₁: 3.4 times faster) | 3.652e-11 | ×0.641 |
| c-1 | ULYSSES K: default m* = 1.0e-3 eV, against 1.07e-3 for g* = 106.75, so K is 7% larger | 3.416e-11 | ×0.935 |
| c-2 | ULYSSES N_eq normalisation (3/4 n_γ/s, against MB 1/ζ(3)) | 3.432e-11 | ×1.005 |
| c-3 | ULYSSES washout normalisation (W = (2/3) D N_eq, against γ/(4Y^nor): weaker by 1/1.216) | 3.754e-11 | ×1.094 |
| c-4 | ULYSSES start z = 0.001 (T₀ = 7.1e12 GeV) | **3.927e-11** | ×1.046 |
| — | **ULYSSES 3DME** | **3.933e-11** | (0.2%) |

- Overall: 3.927/9.506 = 0.413. Against the rounded published 9.84e-11 it is 0.40.
- Grouped:
  - (a) spectators ×1.62;
  - (b) decoherence model ×0.238: ×0.371 from losing the Y_ΔE reservoir and ×0.641 from the faster ULYSSES rate;
  - (c) normalisation and setup ×1.075.
- The split depends on the order of the steps, because the effects interact. Taking (b) before (a):
  - paper spectators with commutator damping give 5.445e-11 (×0.573) at the paper-equivalent rate, and 3.452e-11
    at ULYSSES's rate;
  - turning spectators off then gives ×1.05.
- With ULYSSES's normalisations but the explicit y_E kept (no spectators), the result is 1.59e-10, four times
  ULYSSES.
- So in either order, **the dominant cause is the treatment of charged-lepton Yukawa decoherence**. It amounts to
  a factor of about 0.24–0.37, depending on order. It works through the τ_R reservoir that shields the τ
  asymmetry from N₁'s washout, and through the decoherence rate. The Higgs-asymmetry spectator effect partly
  offsets it.

## 4. Assessment

- **Paper side.** The printed equations and inputs reproduce the printed result to within 3.4% (0.2% from a
  thermal start; the paper says the start does not matter, and we find a 4% dependence). No error found.
  - Two inputs were read from the printed formulas without a stated check: γ_E = 5e-3 T⁴/6, and the c_H table as
    parsed.
  - g* is not stated, but changing it moves the result by less than 1%.
- **ULYSSES side.** It is reproduced to 0.2% by the same independent code with ULYSSES's choices. No error
  found. Its CP and projector matrices match the paper's Eq. 28 exactly.
  - One side observation for the atlas: the default m* = 1.0e-12 GeV is a rounding of the value 1.07e-12 that
    follows from g* = 106.75 and v = 174 GeV. It makes K 7% larger. It changes η_B by −6.5% here.
- **Conclusion.** The 0.40 is a physics-treatment difference, not a bug.
  - ULYSSES 3DME has no spectator or flavour-coupling effects and no right-handed charged-lepton asymmetry. Its
    decoherence-rate normalisation differs from the paper's γ_E.
  - At K₁τ ≈ 3800 these are O(1) effects, as the pre-registered justification anticipated.
  - Whether B1′ counts as passed under the pre-registered window remains a gate decision for the team. The
    window was 0.5–2, and the cause is now identified and quantified.
