# Gate 4 blind cross-check, shard B (arXiv:2601.09598, 14 cases)

Scripts: `models.py` (transcribed alignments, U_l, best fits), `admit.py` (admission), `lepto.py` (tree CP + scan),
`summarize.py`. One JSON per case in `results/`; per-solve cache in `cache/` (resumable). `old/` holds a superseded
S4'_A run made before the sign-change rule was fixed (see choice 6); not used.

## Results
| case | admission | passing element | worst dev/tol | tree CP | M_atm<M_sol: log10 M1,min | M_sol<M_atm: log10 M1,min |
|---|---|---|---|---|---|---|
| A5_I | Admitted | P=321 Ul* conj=True | 0.31 | normal | yes, 11.31 (x=10^0.25) | no |
| A5_II | Admitted | P=312 Ul* conj=True | 0.04 | normal | yes, 11.44 (x=10^1.25) (sign-change bracket at 3 ratio pts) | yes, 10.50 (x=10^-0.75) |
| A5_III | Admitted | P=312 Ul* conj=True | 0.09 | normal | yes, 11.41 (x=10^1.25) | no |
| A5_IV | Admitted | P=321 Ul* conj=True | 0.12 | normal | yes, 11.56 (x=10^1.0) (sign-change bracket at 1 ratio pts) | no (sign-change bracket at 4 ratio pts) |
| A5_IX | Admitted | P=321 Ul* conj=True | 0.03 | normal | yes, 11.81 (x=10^1.0) (sign-change bracket at 2 ratio pts) | no (sign-change bracket at 3 ratio pts) |
| A5_V | Admitted | P=312 Ul* conj=True | 0.08 | normal | yes, 11.47 (x=10^0.25) (sign-change bracket at 1 ratio pts) | yes, 10.59 (x=10^-1.25) |
| A5_VI | Admitted | P=312 Ul* conj=True | 0.12 | normal | yes, 11.41 (x=10^2.25) (sign-change bracket at 4 ratio pts) | yes, 10.09 (x=10^-1.0) |
| A5_VII | Admitted | P=231 Ul* conj=True | 0.21 | normal | no (sign-change bracket at 3 ratio pts) | yes, 10.06 (x=10^-1.0) |
| A5_VIII | Admitted | P=321 Ul* conj=True | 0.25 | normal | no (sign-change bracket at 3 ratio pts) | yes, 9.91 (x=10^-1.0) |
| A5_XI | Admitted | P=132 Ul conj=True | 0.17 | normal | no (sign-change bracket at 3 ratio pts) | yes, 10.06 (x=10^-1.0) |
| A5_XII | Admitted | P=123 Ul conj=True | 0.11 | normal | yes, 11.00 (x=10^1.25) (sign-change bracket at 1 ratio pts) | no (sign-change bracket at 3 ratio pts) |
| A5_XIV | Admitted | P=123 Ul conj=True | 0.03 | normal | yes, 11.22 (x=10^1.25) (sign-change bracket at 1 ratio pts) | yes, 10.31 (x=10^-0.75) |
| S4p_A | Admitted | P=123 Ul conj=True | 0.71 | normal | no (sign-change bracket at 2 ratio pts) | yes, 10.41 (x=10^-3.0) |
| S4p_B | Admitted | P=123 Ul conj=True | 0.22 | normal | yes, 10.94 (x=10^1.25) | no |

Columns: passing element = P in B = P U_l^dagger, whether U_l* is used, and overall conjugation; "worst" = max over tested
observables of |dev|/tol. Minimum M1 in log10 GeV (bisected to 0.03), x = M_sol/M_atm at the minimum.

**Counts.** Admitted 14/14 (each with exactly one passing element out of 24, or 12 where U_l is real); Convention-ambiguous 0;
Not reproducible 0. Tree-level CP: normal 14/14 (no zero, no flavoured-only). Ordering successes: both orderings 4
(A5 II, V, VI, XIV), M_atm<M_sol only 6 (A5 I, III, IV, IX, XII, S4' B),
M_sol<M_atm only 4 (A5 VII, VIII, XI, S4' A). Every case succeeds in at least one ordering; overall minimum M1 between
10^9.91 (A5 VIII) and 10^11.31 (A5 I). No minimum at the scan edge.

## Choices
1. Rebuild: M_nu = ma A A^T + ms e^{i eta} S S^T (paper Eq. 3.11) with the closed-form alignments of Eqs. 5.17-5.43 normalised
   to first component 1 in the working basis, the CG rearrangement P132 (paper Sec. 3; confirmed by Eq. 4.15 vs 4.13), and
   U_l from Eqs. 5.12/5.13 (checked to diagonalise rho(ST) of Eq. B.2 to 1e-16). S4' A/B use the flavour-basis vectors of
   Eqs. 4.15/4.16 (U_l = 1). The normalisation is confirmed by m2, m3 agreeing to <1%.
2. Admission observables: sin^2 theta_ij, delta, m2, m3, m_bb (beta recorded, not tested; it also matches in every case).
   Tolerance (a): corners of ma, r, eta/pi each varied by +-half a unit of the last quoted digit; (c) half unit of the
   output's last digit; (b) 0.5 deg converted to sin^2 at the paper's value, 0.5 deg for delta, 1% for masses.
   The passing P is always the transpose of the paper's P_l (paper's U_PMNS = P_l^dagger U_l^dagger U_nu), and overall
   conjugation is always required (paper's M_nu is the conjugate of the atlas convention); for gamma_l = ST U_l* is the
   passing choice.
3. SUSY (modular superpotential), two heavy states: A5 MSSM DME solver, tan beta = 10 (paper states none), vanishing initial
   abundance, h = iY passed, no extra conjugation. Perturbativity on |Y|/sin beta <= 1; cap max M_i <= 2e16 GeV.
4. Free ratio x = M_sol/M_atm (paper fixes no mass): |log10 x| = 0.25..3, x = 1 excluded. Orderings named by states.
5. M1 scanned upward from 1e8 to first success; ordering success = two adjacent ratio points succeed; minimum taken over
   ratio points in a succeeding pair having the minimum coarse M1, bisected between last failing and first succeeding value.
   Ratio grid refined once (midpoint) where adjacent ratio points end with opposite eta sign; refined points count as
   adjacent at the 0.125 step. Every success also holds on the original 0.25 grid alone, with the same coarse minimum.
6. **Sign-change rule (main ambiguity).** I read "the M1 bracket used for bisection contains no sign change" strictly: if the
   first M1 grid value with eta >= 6.1e-10 has a negative-eta predecessor, that ratio point fails. This matters only in the
   wrong-sign ordering, where eta is negative at low M1 and flips positive near 10^13-10^14.5 GeV. Under a lenient reading
   (take a later success whose bracket has no sign change) six failing orderings would instead succeed at coarse M1:
   A5 IX M_sol<M_atm 13.25, A5 VII M_atm<M_sol 14.75, A5 VIII M_atm<M_sol 13.5, A5 XI M_atm<M_sol 13.0,
   A5 XII M_sol<M_atm 14.25, S4' A M_atm<M_sol 13.75 (13.5 if the first success is accepted outright). The per-case
   overall minimum M1 is unaffected.
7. Tree-level CP pre-screen at M = (1e10, 1e11) GeV: max |eps_ab| / eps_DI is 0.19-0.55 in every case, far above 1e-12.
8. Gravitino / T_RH,min not computed (not asked for in BRIEF step 3).
