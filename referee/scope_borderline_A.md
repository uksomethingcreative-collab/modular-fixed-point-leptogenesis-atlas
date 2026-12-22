# Referee report A: five borderline scope calls

Referee: independent (did not read models/CENSUS.md or other referee/ files).
Basis: docs/SCOPE.md (draft) plus the full text of each paper. 2512.24804 and 2604.04585 were downloaded from arXiv to /tmp for this review. The other four were read from papers/.

## Summary

| # | Paper | Call | Condition | Confidence |
|---|-------|------|-----------|------------|
| 1a | 1812.05620 (de Anda, King, Perdomo; SU(5) A4, tau = omega) | IN | Flagged "hybrid modular + flavon" tier. Unflavoured epsilon vanishes by mu-tau reflection, so it must be run in the flavoured regime | high |
| 1b | 2511.16348 Model B (S4, tau_l = tau_T) | IN | Hybrid tier. Structural result: epsilon = 0 at leading order (M_D proportional to a unitary matrix) | medium |
| 1c | 2511.16348 Model A (S4, tau_nu = tau_SU) | IN (census only) | Record it as already excluded by oscillation data in the source paper. No leptogenesis run is needed. Also epsilon = 0 structurally | medium |
| 2 | 2512.24804 (Tavartkiladze, non-holomorphic S3) | OUT | Reason: near a fixed point. The displacement feeds the neutrino sector | high |
| 3 | 2604.04585 (Priya et al., type-III) | OUT | Reason: type-III seesaw. Optional external cross-check only | high |
| 4a | 2212.10666, k_N = 0 model | IN | Flagged: validation against an allowed region only, and exactly degenerate RHN masses | medium |
| 4b | 2212.10666, k_N = 1 model | OUT | Reason: requires a deviation of a few per cent from the fixed points | high |
| 5 | 2111.05674 (Kobayashi, Okada, Orikasa; DM at tau = i) | IN | Flagged "low-predictivity" tier: benchmark-only, not counted as a sharp test | medium |

## 1. 1812.05620 and 2511.16348 (Models A, B): exact fixed points plus flavon alignments

**General point.** The scope rule restricts the *moduli* and says nothing about flavons. What makes the atlas a fair test is that no continuous vacuum quantity is tuned to the data. A flavon alignment that is a discrete symmetry-preserving direction, such as (1,0,0), (1,1,1) or (0,1,-1), is not fitted. Its magnitude is a coupling like any other. So these models meet the rule as written. They should still sit in a separate tier, because the alignment is an extra assumption the atlas cannot check.

**1812.05620: IN, hybrid tier, high confidence.** tau = omega is fixed by the orbifold geometry. The flavon alignments <phi1> ~ (1,0,0) and <phi2> ~ (0,1,0) come from orbifold boundary conditions (Eq. 29) rather than being put in by hand, which makes this one of the cleaner hybrids. The model is a type-I seesaw with 2 RHNs, a diagonal M_R (Eq. 41) and an explicit M_D (Eq. 40). Table V gives fit points (y, y1, y2, y3 with |xi~|, |v~2|), so it can be rebuilt. The neutrino sector has 4 real parameters for 4 observables, plus the M1 scale. That makes it a reasonably sharp test.

Two points the atlas must handle:
- **mu-tau reflection.** y, y1 and y2 are real and y3 is imaginary. Y_e,i is then real and Y_mu,i = (Y_tau,i)*, so (Y^dag Y) is real. The unflavoured asymmetry vanishes, and flavoured asymmetries satisfy eps^e = 0 and eps^mu = -eps^tau. Any nonzero Y_B comes only from flavour-dependent washout. The run must therefore be flavoured: with SUSY tan beta = 5 and M1 ~ 1e10 GeV it is in the two- or three-flavour regime. The paper's claim that leptogenesis works "naturally" was never computed and should not be relied on.
- **SUSY.** The gravitino bound applies.

**2511.16348 Model B: IN, hybrid tier, medium confidence.** tau_l = tau_T makes the charged leptons diagonal (Eq. 39). The neutrino-sector flavons are aligned as (1,1,1) and (0,1,-1) (Eq. 40), with a sketched realisation in Appendix A. The Dirac term is a single renormalisable coupling y_D (L nu^c)_1 H_u (Eq. 38), so M_D = y_D v_u x (permutation matrix), which is proportional to a unitary matrix. In the RHN mass basis this gives Y^dag Y = |y_D|^2 x identity. Every CP asymmetry eps_i^alpha is proportional to (Y^dag Y)_ij with i != j, so all of them vanish identically.

Thermal leptogenesis therefore gives Y_B = 0 at leading order for any values of the parameters. The atlas should still include Model B, because "fails the baryon-asymmetry cut by construction" is a sharp and publishable atlas outcome. It should be reported as a structural zero, and it should be noted that only unspecified higher-order or RG corrections could change it.

**2511.16348 Model A: IN to the census, recorded as pre-excluded, medium confidence.** Model A meets the rule: tau_nu = tau_SU, the charged-lepton flavon is aligned along (1,0,0), it is type-I, and the matrices are explicit (Eqs. 32-37). However, the paper itself shows that it cannot fit theta13 together with both mass splittings at weight 2 ("over-constrained and excluded", Sec. IV). Its M_D also has the same unitary-times-permutation form, so epsilon = 0 as well. List it with the exclusion reason and spend no compute on it. A higher-weight variant is not in the paper and should not be invented.

## 2. 2512.24804 (Tavartkiladze): OUT, high confidence

The paper sets tau = i + eps_e or omega + eps_e. In Appendix B the shift is about 1e-5, obtained by choosing the potential parameters. The third model is at tau = 4.5i, which is not a fixed point at all. The shift is not only there for m_e. The text says that in the limit eps_0 -> 0, theta_e -> 0 the texture gives Delta m^2_sol = 0, theta13 = 0 and theta12 = pi/4. Here eps_0 ~ (M'/M) eps_e and theta_e ~ eps_e / lambda_mu.

So the observed neutrino mixing is generated by the displacement, amplified by a free ratio of couplings. That is exactly the "near a fixed point" class the rule excludes. Record it as excluded: "modulus displaced; residual-symmetry breaking drives theta13 and Delta m^2_sol".

It could be worth a footnote as a contrast case. It is non-SUSY, with two quasi-degenerate RHNs at M1,2 ~ 2.3 and 2.6 x 1e14 GeV. It does not belong in the main sample.

## 3. 2604.04585 (Priya et al.): OUT, high confidence

The paper uses a fermion-triplet (Sigma) type-III seesaw, which the rule excludes explicitly. The exclusion is also needed on physical grounds. Triplet leptogenesis is dominated by SU(2) gauge scatterings (the paper's gamma_A), which keep Sigma_1 near equilibrium, so the efficiency and the minimum mass differ from type-I. It cannot be put "on one footing" without a separate Boltzmann module.

It can be used at most as an external comparison. Note a red flag if that happens: the paper treats tau = 1 and tau = -1 as fixed points and evaluates the model there, including a leptogenesis history "at tau = 1". These points lie on the real axis, outside the upper half-plane. They are cusp images, not interior fixed points, so the (non-holomorphic) modular forms are not defined there in the usual sense. Its tau = (1+i)/2 and (3+i)/2 are genuine images of i.

## 4. 2212.10666 (Abbas, Khalil): k_N = 0 model IN (flagged); k_N = 1 model OUT

**k_N = 0: IN, medium confidence.** The moduli sit exactly at fixed points: tau_l in {omega, i inf} and tau_nu in {i, (1+i)/2, ...}, and the authors stress that this case works "at exact fixed points". It is a type-I seesaw with 3 RHNs and explicit M_R and m_D (Eq. 5.8). The neutrino sector has only g = |g2/g1|, phi and a scale, and the charged-lepton ratios are fixed by benchmark. This is very few parameters, so it would be a sharp test if it can be computed.

**Can a rebuild be validated?** Only partly. The paper gives allowed bands in (g, phi) for each tau pairing (Figs. 1-2 and the bullet benchmarks, e.g. g in [2.35, 2.68], phi in [-0.07pi, 0.07pi]), not a best-fit point. The validation test is: does the rebuild reproduce those bands to within plotting precision under the paper's NuFIT inputs (Table 2)? That is a necessary condition but weaker than matching a point.

The statement that they "consider the real values of the PMNS mixing matrix entries" means CP phases were not reported. delta and the Majorana phases will be our own output, with nothing in the paper to check them against.

**Leptogenesis caveat.** M_R = Lambda x [[1,0,0],[0,0,1],[0,1,0]] has eigenvalues of modulus Lambda, Lambda, Lambda: all three RHNs are exactly degenerate. Hierarchical thermal leptogenesis does not apply. In the exact-degeneracy limit the resonant asymmetry goes to zero, and any nonzero result depends on a mass splitting the model does not specify, such as an RG-induced one. Tag it "degenerate spectrum: requires a splitting prescription". Report Y_B = 0 at tree level unless PLAN.md fixes a single uniform splitting prescription before computing. The model is SUSY, so the gravitino bound applies.

**k_N = 1: OUT, high confidence.** The abstract and Sec. 5 state that "a small deviation from their fixed point is required" (eps_i of a few per cent). The quark sector is also near, not at, tau = i, but that is irrelevant to the lepton atlas.

## 5. 2111.05674 (Kobayashi, Okada, Orikasa): IN as low-predictivity tier, medium confidence

The model meets the rule as written. tau = i exactly, and exactness is essential, because it is what stabilises the DM. It is a type-I seesaw: N_R1 has no Dirac coupling at tau = i (Y1^(6)(i) = 0) and is the DM, so light masses come from an effective 2-RHN seesaw with N_R2,3. Table IV/V gives explicit numerical m~_D, M~_N and kappa, so it can be rebuilt. It is non-SUSY, so the gravitino bound is not relevant.

It is not a sharp test. The neutrino sector has 6 complex Dirac couplings and 3 complex Majorana couplings (~15 real parameters after rephasing), the paper says the data are reproduced "due to enough free parameters", and only one benchmark is given. Compute leptogenesis at the published benchmarks and report it in a separate tier that does not count towards "leptogenesis as a test". The DM state does not take part in leptogenesis, because a residual Z2 forbids its decay.

**Unverified concern for whoever rebuilds it.** kappa^2 = 1.25e-22 GeV^2 with kappa = v_H^2/(sqrt2 v') implies a B-L breaking scale v' ~ 4e15 GeV. But the relic-density mechanism uses an X-r coupling Y ~ 0.07-0.3 with M_X near an s-channel resonance, and M_X = Y v'/sqrt2 would then be ~1e14 GeV. The DM and neutrino sectors may not be mutually consistent. This does not affect the scope call, but the rebuild should note the RHN mass scale it actually uses. The gauged U(1)_{B-L} adds Z' scatterings for N_2,3, which are negligible if v' really is ~1e15 GeV.

## Proposed change to the scope rule

1. Add that discrete (non-fitted) flavon alignments are allowed only as a flagged "hybrid modular + flavon" tier. Every modulus must lie strictly in the upper half-plane at an interior fixed point or its image, or at i inf. Any displacement that enters the neutrino observables makes a model "near a fixed point" and OUT, however small it is.
2. Record a free-parameter count for each model. Models with more real neutrino-sector parameters than about observables + 1 are computed at published benchmarks only, in a non-test tier.
3. Pre-register "structurally zero CP asymmetry" as a reportable outcome class, covering M_D proportional to a unitary matrix and exactly degenerate RHNs, together with how degeneracy is handled.
