# Conventions (frozen with `prereg-v1`; changes only as described in `docs/PLAN.md` Section 2)

These follow the validated A5 analysis (a5-modular-leptogenesis, `code/a5_lepto.py`), so that validation
gate 1 tests the same pipeline the atlas uses.

## Fields, bases and units
- Energies in GeV. Electroweak vev v = 174 GeV (so m_D = v Y). Supersymmetric models: v_u = v sin β.
- Yukawa matrix Y: rows are lepton flavours (e, μ, τ) in the **charged-lepton mass basis**; columns are heavy
  neutrinos N_i in their **mass basis**, ordered as named states (Section "Heavy states").
- Light-neutrino mass matrix: m_ν = v² Y M⁻¹ Yᵀ, with M = diag(M_i) > 0. ULYSSES and the A5 code use
  m_ν = −v² h M⁻¹ hᵀ with h = iY (`h_matrix` in `a5_lepto.py`), so the matrix passed to ULYSSES is iY, as in
  A5. A ±i per column leaves every CP invariant unchanged.
- **Takagi rule.** Write the paper's own seesaw formula as m_ν = v² Y M⁻¹ Yᵀ, where M is M_R or M_R*,
  whichever that formula contains. Takagi-factorise M = W diag(M_i) Wᵀ with W unitary; then the mass-basis
  Yukawa is Y_mass = Y W*. **Check:** m_ν rebuilt from (Y_mass, diag(M_i)) must equal the paper's m_ν; this is
  part of the gate-3 Takagi unit test. Within an exactly degenerate subspace the basis is left arbitrary and
  handled as in PLAN Section 5.
- **Two heavy states in ULYSSES:** the third column of Y is set to zero and M₃ = 10^18.5 GeV, as in A5.
- **SM-proxy runs:** Y = Ŷ diag(M_i)^(1/2)/v, with v (not v_u); tan β and washout labels read "n/a".

## Mixing parameters
- **PMNS convention:** U is defined by m_ν = U diag(m_i) Uᵀ (as `angles()` in `a5_lepto.py`), with U the
  eigenvectors of m_ν m_ν† in the charged-lepton mass basis; PDG parametrisation; angles in the first
  quadrant; δ in [0°, 360°).
- **Mass-state labels as in the PDG:** m₂ > m₁ with Δm²₂₁ the small splitting. For inverted ordering the
  ascending eigenvalue order is m₃, m₁, m₂, and the states are relabelled accordingly (A5's `angles()` assumed
  normal ordering).
- Jarlskog sign convention as in `a5_lepto.py`:
  J = Im(U_μ3 U_e2 U*_μ2 U*_e3).

## Matching the paper (admission)
- The charged-lepton basis transformation is B = P U_ℓ†, with U_ℓ the paper's charged-lepton mixing and P one
  of the six permutation matrices. B acts as Y → B Y and m_ν → B m_ν Bᵀ, as in the code. Where the paper gives
  a complex symmetric charged-lepton matrix, U_ℓ and U_ℓ* are both in the convention set.
- The pre-listed convention set (PLAN Section 2) is: the six P; overall complex conjugation of m_ν;
  Y versus Yᵀ; the paper's stated rephasing. Every element of the set is tried automatically, and every
  passing element is recorded.
- The chosen element must reproduce the paper's δ itself, not its CP conjugate.

## ULYSSES and the sign of the asymmetry
- ULYSSES 3.0.2 with the A5 fix for the 2BE2F solver (`code/uls_fix.py` in the A5 repository), or the
  upstream fixed release. The version is recorded with every run.
- **The conjugation is chosen once, at admission, and is final.** The admission search picks the element of
  the convention set (including overall conjugation) for which δ, computed in the PMNS convention above,
  equals the paper's δ. The Yukawa matrix passed to ULYSSES is the one so chosen (times i, as above). No
  further conjugation is applied anywhere. This is what `basis()` and `h_matrix()` in `a5_lepto.py` do, and
  it fixes the sign of η_B. (For example, B3 below ends up unconjugated.)
- η_B > 0 means an excess of baryons. Target: η_B = 6.1×10⁻¹⁰ (Planck), used everywhere, including
  T_RH,min (A5 used 6.12×10⁻¹⁰ there; the 0.3% difference is below every tolerance).
- Initial conditions: vanishing heavy-neutrino abundance (primary); thermal abundance (label).

## Heavy states
- Named states follow each paper's labels (for example N_atm and N_sol in Littlest Seesaw models). The
  ordering verdict is reported as a permutation of the named states, for example "M_sol < M_atm".
- M₁ always means the lightest heavy state.

## Supersymmetric models
- The A5 MSSM density-matrix solver (`susy_dme/mssm_dme.py`): decays and inverse decays, widths and
  flavour decoherence scaled by (1 + tan²β), sneutrino washout factor 2 (4/3 and 4 as systematics).
- tan β: the paper's own value, or 10 if none is stated.

## Numerical tolerances
- Admission: PLAN Section 2.
- CP zero threshold: 10⁻¹² of the Davidson–Ibarra value at the same M₁ (PLAN Section 5).
- Perturbativity: every |Y_ij| ≤ 1.
- De-duplication: 1% relative or 10⁻³ of the largest invariant (PLAN Section 4).
