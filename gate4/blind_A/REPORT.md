# Gate 4 blind cross-check, shard A: arXiv:2607.07865 (34 cases)

## Method
- **Encoder** (`scripts/encoder.py`): Table 10 generators (3, 3̄, 3̂; m=1 flips the sign of each generator), Table 3 alignments,
  Table 4 U_ℓ, Eq. 4.12 permutations, Table 6 assignments, Table 7 best fits, Table 11 singlet contractions (3⊗3̄: α·β; 3̂⊗3̂:
  α1β1+α3β2+α2β3). M_ν = m_a(v_a v_aᵀ + r e^{iη} v_s v_sᵀ) (Eq. 4.5).
- **Hand checks before any run:** the group relations (S²=1, (ST)³=1, T⁸=1, unitarity) hold; every Table 3 vector is an
  eigenvector of its stabiliser; Table 4 diagonalises ρ(ST); the fixed PMNS column |P U_ℓ† v̂_fix| reproduces Table 6
  for **all 35** patterns. Then N1, N9, N16 and I1 were checked observable by observable.
- **Admission** (`scripts/admission.py`): the pre-listed set is 6 P × {U_ℓ, U_ℓ*} × {no conjugation, overall conjugation} = 24
  elements. Y vs Yᵀ does not apply to a 3×2 Y, and the paper states no rephasing. The gated observables are sin²θ13, sin²θ12,
  sin²θ23, δ, m2 and m3 (NO) or m1 and m2 (IO), and m_ee. Tolerance = max((a)+(c), (b)): (a) is the largest shift over a 3³ box
  with each input (η/π, m_a, r) moved ±½ unit of its last printed digit; angles are compared as angles. An element whose δ lies
  nearer the CP conjugate is rejected. β is checked but not gated, and it passes in every case.
- **A7:** m_ee is recomputed from the paper's own angles, β, δ and masses, with ±½-digit spread.
- **CP pre-screen:** the MSSM ε^(i)_αβ from `mssm_dme.eps_matrix`, compared with 10⁻¹² ε_DI.
- **Leptogenesis:** the paper is supersymmetric (superpotential, H_u/H_d) and states no tan β, so tan β = 10. There are two
  heavy states, so `mssm_dme.solve` is used (susy=True, zero initial abundance, h = m_D/174 GeV). The Yukawa columns are
  √(m_a M_atm) v_a and √(m_a r M_sol) e^{iη/2} v_s over 174 GeV, then B (and conjugation) are applied. Perturbativity uses
  |Y|/sin β. The grid and success rules follow the brief, with the free ratio M_heavy/M_light from 10^0.25 to 10^3.

## Results (min log10 M1 in GeV; x = heavy/light ratio at the minimum)
| case | admission | passing element | A7 dropped | tree CP | M_atm<M_sol: min log10 M1 | M_sol<M_atm: min log10 M1 |
|---|---|---|---|---|---|---|
| N1 | Admitted (1 elem.; 1 distinct) | P321, U_l*, conj=1 | - | normal | 10.41 (log x=1.00) | fail |
| N2 | Admitted (1 elem.; 1 distinct) | P321, U_l*, conj=1 | - | normal | fail | 10.81 (log x=1.25) |
| N3 | Admitted (1 elem.; 1 distinct) | P312, U_l*, conj=1 | - | normal | fail | 10.03 (log x=1.00) |
| N4 | Admitted (1 elem.; 1 distinct) | P312, U_l*, conj=1 | - | normal | 10.81 (log x=1.25) | fail |
| N5 | Admitted (1 elem.; 1 distinct) | P321, U_l*, conj=1 | - | normal | 10.75 (log x=0.25) | fail |
| N6 | Admitted (1 elem.; 1 distinct) | P321, U_l*, conj=1 | - | normal | fail | 10.53 (log x=0.25) |
| N7 | Admitted (2 elem.; 1 distinct) | P321, U_l, conj=1 | - | normal | fail | 10.94 (log x=1.25) |
| N8 | Admitted (1 elem.; 1 distinct) | P321, U_l*, conj=1 | - | normal | 10.41 (log x=0.50) | fail |
| N9 | Admitted (2 elem.; 1 distinct) | P132, U_l, conj=1 | - | normal | fail | 9.88 (log x=1.00) |
| N10 | Admitted (2 elem.; 1 distinct) | P312, U_l, conj=1 | - | normal | 10.88 (log x=1.00) | fail |
| N11 | Admitted (2 elem.; 1 distinct) | P312, U_l, conj=1 | - | normal | fail | 10.06 (log x=0.75) |
| N12 | Admitted (1 elem.; 1 distinct) | P231, U_l*, conj=1 | - | normal | 11.50 (log x=0.25) | 10.25 (log x=1.00) |
| N13 | Admitted (1 elem.; 1 distinct) | P231, U_l*, conj=1 | - | normal | 11.72 (log x=1.25) | fail |
| N14 | Admitted (1 elem.; 1 distinct) | P231, U_l*, conj=1 | - | normal | 11.06 (log x=1.25) | fail |
| N15 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | - | normal | fail | 10.59 (log x=0.75) |
| N16 | Admitted (2 elem.; 1 distinct) | P132, U_l, conj=1 | - | normal | fail | 11.06 (log x=1.25) |
| N17 | Admitted (2 elem.; 1 distinct) | P132, U_l, conj=1 | - | normal | 10.44 (log x=0.25) | fail |
| N18 | Admitted (2 elem.; 1 distinct) | P123, U_l, conj=1 | - | normal | 10.66 (log x=1.00) | fail |
| N19 | Admitted (2 elem.; 1 distinct) | P312, U_l, conj=1 | - | normal | 12.56 (log x=0.38) | 11.16 (log x=1.25) |
| N20 | Admitted (2 elem.; 1 distinct) | P312, U_l, conj=1 | - | normal | fail | 10.69 (log x=1.25) |
| N21 | Admitted (2 elem.; 1 distinct) | P123, U_l, conj=1 | - | normal | 10.81 (log x=0.25) | fail |
| I1 | Admitted (1 elem.; 1 distinct) | P132, U_l*, conj=1 | mee | normal | 11.81 (log x=1.25) | 10.88 (log x=2.00) |
| I2 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | mee | normal | 11.50 (log x=0.75) | 11.56 (log x=1.38) |
| I3 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | mee | normal | 10.88 (log x=1.00) | 11.62 (log x=1.25) |
| I4 | Admitted (1 elem.; 1 distinct) | P132, U_l*, conj=1 | mee | normal | 11.84 (log x=2.25) | 11.62 (log x=1.25) |
| I5 | Admitted (1 elem.; 1 distinct) | P123, U_l*, conj=1 | mee | normal | 11.47 (log x=1.25) | 11.56 (log x=2.25) |
| I6 | Admitted (1 elem.; 1 distinct) | P231, U_l*, conj=1 | mee | normal | 11.38 (log x=2.25) | 11.44 (log x=1.50) |
| I7 | Admitted (1 elem.; 1 distinct) | P132, U_l*, conj=1 | mee | normal | 10.84 (log x=1.00) | 10.84 (log x=1.00) |
| I8 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | mee | normal | 10.84 (log x=1.00) | 10.91 (log x=1.00) |
| I9 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | mee | normal | 11.53 (log x=2.25) | fail |
| I11 | Admitted (1 elem.; 1 distinct) | P213, U_l*, conj=1 | mee | normal | 11.38 (log x=2.00) | fail |
| I12 | Admitted (2 elem.; 1 distinct) | P312, U_l, conj=1 | mee | normal | fail | 12.44 (log x=1.75) |
| I13 | Admitted (2 elem.; 1 distinct) | P132, U_l, conj=1 | mee | normal | 11.75 (log x=1.25) | 11.62 (log x=0.75) |
| I14 | Admitted (2 elem.; 1 distinct) | P321, U_l, conj=1 | mee | normal | 11.59 (log x=0.75) | 11.66 (log x=1.25) |

**Counts:**
- Admission: 34/34 Admitted, 0 Convention-ambiguous, 0 Not reproducible.
- Tree-level CP: 34/34 normal; none zero, none flavoured only.
- Orderings: 21 NO cases, of which 19 succeed in exactly one ordering and 2 (N12, N19) in both. 13 IO cases, of which 10
  succeed in both orderings and 3 (I9, I11, I12) in one.
- No minimum lies at the 10⁸ GeV edge. The minima span 10^9.9–10^12.6 GeV.

## Choices and ambiguities
1. **Passing elements.** In every case the passing element is the paper's own P with overall conjugation (conj=1). This follows
   from the paper's convention U_νᵀ M_ν U_ν = diag, against the atlas's m = U D Uᵀ. For Z8^T cases U_ℓ = 1, so the U_ℓ and
   U_ℓ* elements are the same matrix. In N7 (3̂₀), U_ℓ and U_ℓ* give rephasing-equivalent Yukawas (equal |Y| and
   Y*_α1 Y_α2). The run used one physically distinct element per case.
2. **A7 paper inconsistency: m_ee dropped in all 13 IO cases.** The quoted m_ee (13.8–16.8 meV) is below the IO minimum allowed
   by the paper's own angles and masses (about 18 meV). Recomputed from its own numbers it is 16–48 meV.
3. **IO best-fit inputs are printed too coarsely.** For example, I1's η/π = 1.86, while Table 9 gives [1.864, 1.865]. At the
   printed point, sin²θ12 is off (I1 gives 0.080 against 0.3089). The case passes only through tolerance (a), the input
   rounding. Leptogenesis was run at the printed point, as the inputs are never changed. This affects I1–I9 and I11, and to
   a lesser degree I12–I14.
4. **Tolerance (a)** used ±½ of the last digit. A ±1 reading would only widen it.
5. **Search shortcut**, because of CPU sharing (about 10 s per solve). For each ratio point the M1 search starts from the
   neighbour's first success and walks down or up on the 0.25 grid, assuming no success below a failing grid value. η_B ∝ M1
   was seen across four decades. Wherever a negative η_B or no success appeared, every integer log10 M1 from 8 upward was also
   checked. Only the ratio points with the lowest first success were bisected, which is exact for the minimum.
6. **Sign-change rule, applied literally:** a ratio point fails if its bisection bracket straddles a sign change. This occurs
   often near small ratios, and in the IO cases near x ≈ 10^1–10^2 (listed in each JSON). The ratio grid was refined by
   halving between neighbours that differ in sign or in success. Refined points count for adjacency, at the halved step. N19
   (M_atm < M_sol) reaches its minimum at a refined point, log x = 0.375.
7. **Reading outside the allowed list:** printing PLAN's amendment section also showed A1, A2, A4, A8 and A9 (not used).
   `mydme.py` was imported by `mssm_dme.py` but not read.

Files: `scripts/` (encoder, admission, solver driver, summarizer), `results/2607.07865_*.json` (one per case: the full
convention-set table, CP invariants, every evaluated (M1, ratio, η_B, max|Y/sinβ|)), `run.log`.
