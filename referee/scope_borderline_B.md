# Referee B: scope calls on five borderline papers

Referee stance: a sceptical JHEP referee checking that inclusions and exclusions follow the
stated rule in `docs/SCOPE.md`, not case-by-case taste. Each call is based on the paper's own
text (read in full with `pdftotext`; 2512.24804 and 2604.04585 downloaded from arXiv to /tmp)
and on the scope rule as written. I did not read `models/CENSUS.md` or other referee files.

## Summary

| # | Paper | Call | Condition | Confidence |
|---|-------|------|-----------|------------|
| 1a | 1812.05620 (de Anda, King, Perdomo; SU(5) x A4, tau = omega) | IN | Flagged "modulus + flavon" tier; SUSY (gravitino cut applies); the leptogenesis inputs not fixed by the low-energy fit must be scanned and that scan must be declared | high |
| 1b | 2511.16348 Model A (tau_nu = tau_SU, flavon in charged-lepton sector) | IN (census), fails at oscillation stage | Same flavon tier; the paper itself shows Model A cannot fit theta13 and both Delta m^2 at once, so record it as non-viable and do no leptogenesis | high (in), high (non-viable) |
| 1b | 2511.16348 Model B (tau_l = tau_T, flavons in the neutrino sector) | IN | Flavon tier; SUSY; M_D is proportional to the permutation P23, so the tree-level CP asymmetry is identically zero. Report eta_B ~ 0 as the result; do not quietly drop or "fix" it | high |
| 2 | 2512.24804 (Tavartkiladze, S3, non-holomorphic) | OUT | Modulus is shifted off the fixed point (tau = i + eps_e, omega + eps_e, Im tau ~ 2), and the shift enters the fit. "Near a fixed point" is excluded by the rule | high |
| 3 | 2604.04585 (Priya et al., type-III) | OUT | Type-III seesaw is explicitly excluded; its leptogenesis (SU(2)-triplet gauge scatterings) is not on the atlas's type-I footing. Optional cross-check appendix only | high |
| 4 | 2212.10666 (Abbas, Khalil, three moduli) | IN, only the k_N = 0 type-I variant | Validate against the paper's allowed (g, phi) regions, not a best fit (flag as "region-validated"). Exactly degenerate heavy neutrinos give no hierarchical leptogenesis, so report that as the result. The k_N = 1 variant is OUT (the authors need a moduli shift) | medium |
| 5 | 2111.05674 (Kobayashi, Okada, Orikasa; A4 at tau = i, N_R1 = DM) | IN | Flag as "extended sector" (gauged B-L, DM). Effectively 2-RHN type-I; validate against the Table IV/V benchmarks; label the leptogenesis outcome "non-predictive" because of the parameter freedom | medium-high |

## 1. Flavon-assisted models: 1812.05620 and 2511.16348 (Models A, B)

**Call: IN, as a flagged "modulus + flavon" tier.** The scope rule's anti-fitting test is on
the *modulus*. Every modulus in these models is exactly at a fixed point: tau = omega in 1812.05620,
fixed by the T^2/Z3 orbifold twist; tau_SU = -1/2 + i/2 and tau_T = omega in 2511.16348. Both
papers have a type-I seesaw with explicit, rebuildable mass matrices (1812.05620 eqs. 41-43 and
Table V; 2511.16348 eqs. 34-36, 41 and 48). A flavon alignment such as (1,0,0) or (1,1,1) is a
discrete choice, like choosing a fixed point. It is not a continuous fit, and the flavon VEV
magnitudes act as ordinary couplings. Excluding these models would add a criterion that is not
in the stated rule. There is also a consistency point: 2511.16348's own Model C uses a
bi-triplet flavon Phi, so if Model C is in the atlas, Models A and B cannot be excluded for
having flavons. Confidence: high.

Conditions and referee notes:
- **1812.05620:** here the alignments are fixed by orbifold boundary conditions (eq. 29), not put
  in by hand, so this is the stronger of the flavon cases. The paper does not compute leptogenesis
  (it only argues it "naturally" works). The low-energy fit fixes only {y, y1, y2, y3}, while
  the separate RH-neutrino inputs (y_Ns, y_Na, xi-tilde, <xi>) are illustrative. The atlas must
  state how those leptogenesis-relevant but oscillation-blind parameters are scanned, and use
  the same protocol for every model. The model is SUSY, so the gravitino cut applies. Its
  predictions theta23 = 45 deg and delta = 90 deg follow from the mu-tau reflection symmetry.
- **2511.16348 Model A:** the authors show it cannot fit theta13, Delta m^2_31 and Delta m^2_32
  together ("over-constrained and excluded"). Under the census rule, predictions are not
  grounds for exclusion. So keep it in the census and record it as failing at the oscillation
  stage, with no leptogenesis run. Its flavon doublet <eta> = (v_eta1, v_eta2) has a free
  direction, which weakens the "discrete alignment" argument for this model; one more reason it
  stays in only as a recorded failure.
- **2511.16348 Model B (important for the leptogenesis stage):** M_D = y_D v_u P23 (eq. 34,
  "same form" for Model B), so M_D^dagger M_D is proportional to the identity in any
  heavy-neutrino mass basis. Then both the unflavoured asymmetry Im[(Y^dagger Y)_1j^2] and the
  flavoured asymmetry Im[Y*_alpha1 Y_alphaj (Y^dagger Y)_1j or j1] vanish identically at tree
  level (the known "form-dominance" zero). On the atlas's one footing, eta_B should come out
  zero, or tiny if RG running is included. That is a legitimate, publishable result for this
  model and should be reported, not treated as a pipeline bug. The pipeline must also apply
  the same RG treatment, if any, to every model. (Model C has the same P23 Dirac structure, so the
  same applies to it.) The model is SUSY (H_u, H_d, superfields, driving fields in App. A), so
  the gravitino cut applies.

## 2. 2512.24804 (Tavartkiladze): fixed point plus shift

**Call: OUT.** Confidence: high. The title says the models are "Near Fixed Points". The electron
mass comes from tau = i -> i + eps_e (Sec. 4) and tau = omega -> omega + eps_e (Sec. 5), and in
the i-infinity model Im tau is only ~2 with eps ~ e^{-pi y} as an expansion parameter (eqs. 16-17).
The same breaking feeds the neutrino sector: eps_0 ~ (M'/M) eps_e = 0.145 e^{0.63i} in the
tau ~ i fit (eq. 61), so a symmetry-breaking parameter is tuned to the data. This is exactly
the "near a fixed point" case the rule excludes. An exact-fixed-point limit of these models is
not viable: eps -> 0 gives a massless electron and, in Model A, Delta m^2_sol = 0, theta13 = 0.
So there is no exact-fixed-point variant to rescue. Record it as excluded with the reason
"modulus displaced from the fixed point; the displacement is fitted".

## 3. 2604.04585 (Priya et al.): exact fixed points, type-III

**Call: OUT.** Confidence: high. The abstract and Sec. 3 state a type-III seesaw (hyperchargeless
fermion triplets Sigma_i), and type-III is on the explicit exclusion list. This is not a
technicality. The light-neutrino formula has the same form as type-I, but triplet leptogenesis
is governed by SU(2) gauge scatterings and annihilations that dominate the efficiency at the
relevant scales. So the atlas's type-I thermal calculation would not be "one footing". The
paper already computes leptogenesis, which does not change the rule; it can at most go into
an optional external-comparison appendix. Side notes for the census record:
- the paper also scans shifted points tau_fixed(1 + eps e^{i phi}) with eps up to 0.1;
- its list of "fixed points" includes tau = +/-1 on the real axis, which are cusps (parabolic
  stabilisers T^2 S, S T^2), not points of the upper half-plane. Any reuse should be treated
  with care.

## 4. 2212.10666 (Abbas, Khalil): real mixing, ranges only

**Call: IN for the k_N = 0 type-I variant only; OUT for the k_N = 1 variant.** Confidence: medium.
In the k_N = 0 variant both lepton moduli are exactly at fixed points
(tau_l in {omega, i-infinity}; tau_nu in {i, (1+i)/2, ...}, where (1+i)/2 is an image of i).
It is type-I, and M_R and m_D are explicit (eq. 5.8). By the rule this variant is in. The
k_N = 1 variant needs a "small deviation from the fixed points" (abstract; Sec. 5, eps_i of a
few percent), so it is out on the same ground as 2512.24804.

*Can a rebuild be validated?* Yes, but only weakly, and the atlas should label it
"region-validated". The paper gives benchmark ratios (lambda_1/lambda_3 = 0.0003,
lambda_2/lambda_3 = 0.06) and allowed ranges, e.g. g in [2.35, 2.68] and phi in
[-0.07 pi, 0.07 pi] (NH, Figs. 1-2). The validation test is that the rebuild reproduces those
regions: points inside them must give the oscillation data within the paper's 3 sigma table,
and points outside must not. "Taking PMNS entries real" is an analysis choice (CP phases left
"for further analysis"), not a property of the Lagrangian, because g2/g1 = g e^{i phi} is complex.
The rebuild should keep the phases and report delta. A mismatch with the paper's CP-blind
analysis is then information, not a validation failure.

*Should it be in?* Yes, because the rule does not require a best fit. There is one physics flag
the atlas must handle the same way for every model: M_R = Lambda x [[1,0,0],[0,0,1],[0,1,0]]
has three exactly degenerate heavy masses |M_i| = Lambda. Hierarchical thermal leptogenesis
does not apply. The resonant CP asymmetry goes as the mass splitting, which is zero at tree
level, so the atlas result is "no tree-level asymmetry". Radiative splitting is beyond one
footing. Record that as the outcome rather than excluding the model. The model is SUSY
(H_u in W), so the gravitino cut applies.

## 5. 2111.05674 (Kobayashi, Okada, Orikasa): DM as one heavy fermion

**Call: IN, flagged "extended sector (gauged B-L + DM)".** Confidence: medium-high. tau = i is
required to be exact: the residual Z2 that stabilises N_R1 is lost for any shift (their Sec.
"exactness of fixed points"), which is the cleanest kind of fixed-point model. Neutrino masses
are type-I. N_R1 decouples (the first column of m_D vanishes at tau = i, eq. II.18), so the
active seesaw has two RH neutrinos, N_R2 and N_R3, which the rule allows. The paper gives
explicit benchmark input tables (Tables IV and V, NH and IH), which are a good validation
target. The number of free couplings is not a criterion in the rule, and excluding the model
on that ground would be case-by-case taste. The model is non-SUSY.

Conditions:
- Leptogenesis comes from N_R2 and N_R3 only. From the NH benchmark, kappa^2 = 1.25e-22 GeV^2
  gives v' ~ 4e15 GeV (my estimate), so M_2,3 ~ 1e14 GeV, which is a standard thermal regime.
  The scalar r is light (~TeV, needed for the DM resonance) and couples to N_R2,3 via y_M. That
  coupling adds NN <-> rr processes that the generic pipeline ignores. Note it as a stated
  approximation, applied the same way to any model with an extra scalar.
- With two effective RH neutrinos and about ten free real parameters in m_D-tilde and M_N-tilde,
  eta_B is not a prediction. Report the outcome as "allowed / not allowed somewhere in the
  oscillation-compatible region" and label it non-predictive, as for any similarly
  under-constrained model.

## Proposed rewording of the scope rule (3 sentences)

> "A model is in scope only if every modulus is set exactly at a fixed point in the fit the
> paper reports; any displacement of a modulus (including a small symmetry-breaking shift
> epsilon) excludes that variant, and papers containing both exact and shifted variants
> contribute only the exact ones. Additional flavon fields are allowed when their vacuum
> alignments are fixed discrete directions rather than fitted continuous ones, and such models
> form a separately flagged tier, as do models with extra non-seesaw sectors (e.g. dark matter,
> gauged B-L). A model is rebuildable if the paper gives either a benchmark/best-fit point or an
> allowed region that the rebuild can reproduce (flagged 'region-validated'); a model the paper
> itself shows to be non-viable, or whose structure gives a vanishing tree-level CP asymmetry,
> is kept in the census and reported with that outcome, not removed."

## Points the atlas team should check (not scope calls)
- Apply one protocol to leptogenesis inputs that the oscillation fit leaves free (heavy masses,
  R-matrix phases). Without it, 1812.05620 and 2111.05674 will pass trivially and that will look
  like favouritism.
- Two of these models (2511.16348 B and C, and 2212.10666 k_N = 0) give a zero tree-level
  asymmetry for structural reasons (unitary Dirac matrix, or degenerate M_R). The pipeline should
  detect this analytically and report it as a result, not as a numerical failure.
