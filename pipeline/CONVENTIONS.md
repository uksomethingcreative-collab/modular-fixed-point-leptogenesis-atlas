# Conventions (frozen with `prereg-v1`; changes only as described in `docs/PLAN.md` Section 2)

These follow the validated A5 analysis (a5-modular-leptogenesis, `code/a5_lepto.py`), so that validation
gate 1 tests the same pipeline the atlas uses.

## Fields, bases and units
- Energies in GeV. Electroweak vev v = 174 GeV (so m_D = v Y). Supersymmetric models: v_u = v sin β.
- Yukawa matrix Y: rows are lepton flavours (e, μ, τ) in the **charged-lepton mass basis**; columns are heavy
  neutrinos N_i in their **mass basis**, ordered as named states (Section "Heavy states").
- Light-neutrino mass matrix: m_ν = v² Y M⁻¹ Yᵀ (overall sign absorbed into phases), with M = diag(M_i) > 0.
- Where the paper's right-handed mass matrix M_R is not diagonal, it is brought to diagonal, real, positive
  form by Takagi factorisation M_R = V* diag(M_i) V†, and Y → Y V*. Within an exactly degenerate subspace
  the basis is left arbitrary and handled as in PLAN Section 5.

## Mixing parameters
- PMNS from diagonalising m_ν m_ν† in the charged-lepton mass basis; PDG parametrisation; angles in the
  first quadrant; δ in [0°, 360°).
- Jarlskog sign convention as in `a5_lepto.py`:
  J = Im(U_μ3 U_e2 U*_μ2 U*_e3).

## Matching the paper (admission)
- The charged-lepton basis transformation is B = P U_ℓ†, with U_ℓ the paper's charged-lepton mixing and P one
  of the six permutation matrices.
- The pre-listed convention set (PLAN Section 2) is: the six P; overall complex conjugation of m_ν;
  Y versus Yᵀ; the paper's stated rephasing. Every element of the set is tried automatically, and every
  passing element is recorded.
- The chosen element must reproduce the paper's δ itself, not its CP conjugate.

## ULYSSES and the sign of the asymmetry
- ULYSSES 3.0.2 with the A5 fix for the 2BE2F solver (`code/uls_fix.py` in the A5 repository), or the
  upstream fixed release. The version is recorded with every run.
- The paper's δ corresponds to the complex conjugate of ULYSSES's convention. The Yukawa matrix passed to
  ULYSSES is therefore conjugated, exactly as in the A5 analysis. This fixes the sign of η_B.
- η_B > 0 means an excess of baryons. Target: η_B = 6.1×10⁻¹⁰ (Planck). The T_RH,min calculation uses
  6.12×10⁻¹⁰, as in A5.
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
