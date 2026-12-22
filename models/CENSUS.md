# Census of source papers

Compiled by the Librarian on 2026-12-22, against the scope in `docs/SCOPE.md`. No physics was computed
and nobody judged whether a model is viable. "In scope" means that, as the paper states it, every
modulus VEV sits exactly at a fixed point (or a modular image of one), the light neutrino masses come
from a type-I seesaw with 2 or 3 right-handed neutrinos (RHN), and the lepton mass matrices are written
out. The PDFs are in `papers/<arXiv id>.pdf`. They are the latest arXiv versions on 2026-12-22, and each
was checked with `file` as a real PDF.

Column notes. **Cases** = the distinct models or cases the paper itself puts forward as viable. NO and IO
fits of the same texture count as one case unless the paper treats them separately. **sin²θ₁₂** is the
paper's own number. Where the paper quotes θ₁₂ in degrees, it is converted here and marked "≈". **Lepto?**
= whether the paper computes the baryon asymmetry. **Rebuild?** = whether the mass matrices look explicit
enough to rebuild, with the equations or tables to start from.

## 1. In-scope papers (17 papers, 81 cases as the papers count them)

| arXiv | Authors (short) | Year | Modular group(s) | Moduli and fixed points | RHN | SUSY | Holo. | Cases | sin²θ₁₂ (paper) | Lepto? | Rebuild? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1812.05620 | de Anda, King, Perdomo | 2018 | A4 (SU(5) GUT, 6d T²/Z2 orbifold) | 1 modulus, τ = ω, fixed by the orbifold | 2 | yes | holo. | 1 (two numerical fits, Table V) | not quoted. θ₂₃ = 45° and δ = −90° predicted, the other angles fitted with 4 parameters | no (qualitative remark only) | partly. Eqs. (39)–(43), Table V. Uses two bulk triplet flavons whose alignments come from orbifold boundary conditions |
| 1906.02208 | de Medeiros Varzielas, King, Zhou | 2019 | S4A × S4B × S4C → S4 | 3 moduli: τA = τTS-type, τB = τU, τC = τT (Sec. 4) | 2 | yes | holo. | 1 (best fit plus 2 benchmarks, Table 3) | θ₁₂ = 34.33° (≈ 0.318), TM1 | no | yes. Eqs. (60)–(63), Table 3 |
| 1908.02770 | King, Zhou | 2019 | S4l × S4ν | 2 moduli: τl = ω, τν = τSU = −1/2 + i/2 | 3 | yes | holo. | 1 | TM1, θ₁₂ ≈ 34° (scan only, no best-fit table) | no | partly. Eqs. (38)–(42) and (44)–(52). Dirac matrix ∝ P23 from a bi-triplet effective operator; no numerical best fit given |
| 1910.03460 | Ding, King, Liu, Lu | 2019 | S4 (N=4) and A4 (N=3) | 3 moduli (τe, τatm, τsol); 4 in the 3RHN examples (τdec added). Table 3 lists the fixed points | 2 or 3 | yes | holo. | 7: S4 2RHN cases A, B, C (Tables 3–4); S4 weight-6 example (Eqs. 87–90); S4 3RHN example (Eqs. 91–95); A4 2RHN (Eqs. 100–101); A4 3RHN (Eqs. 102–105) | A, B: 0.318; C: 0.346; the other examples: 0.310 (benchmarks) | no | yes. Eqs. (74)–(79), Tables 2–4, Eqs. (87)–(105) |
| 2103.02633 | King, Zhou | 2021 | S4F × S4N, SU(5) GUT | 2 moduli: τF = ω, τN = τSU = −1/2 + i/2 | 3 | yes | holo. | 1 | θ₁₂ = 34.353° (≈ 0.318), Eq. (41), TM1 | no | yes. Eqs. (20)–(25), (41). Weightons are used for the charged-fermion hierarchies |
| 2103.16311 | Ding, King, Yao | 2021 | S4, SU(5) GUT | several moduli, each at a fixed point (τTS = −ω², τST, …). Neutrino sector CSD(1+√6) | 2 | yes | holo. | 1 (best fit, Table 5, plus 2 local minima, Table 6) | 0.304 (GUT-scale fit with charged-lepton corrections); 0.307, 0.313 at the local minima | no | yes. Eqs. (37)–(41), Tables 5–6. Weighton φ̃ enters the RHN masses |
| 2107.04042 | de Medeiros Varzielas, Lourenço | 2021 | A4l × A4ν → A4 | 2 moduli: τl = 3/2 + i/(2√3) (the paper's "τT", preserving Z3T; value read from extracted text, confirm in PDF), τν = i | 3 | yes | holo. | 1 (NO and IO fits, Table V) | ≈ 0.342 (TM2, Eq. 63) | no | yes. Eqs. (50)–(54), Table V |
| 2111.05674 | Kobayashi, Okada, Orikasa | 2021 | A4 | 1 modulus, τ = i (the τ = ω version fails) | 3 heavy Majorana fermions, one of them the dark matter; effectively rank 2 | no | holo. | 1 (NH benchmark) | benchmark value in the paper | no | yes. Eqs. (II.16)–(II.19) and benchmark. Many free couplings |
| 2211.00654 | de Medeiros Varzielas, King, Levy (JHEP 02 (2023) 143, the "complete" Littlest Modular Seesaw) | 2022 | S4A × S4B × S4C | 3 moduli. Table 2: τC = ω, τA = (1+i)/2, τB = (−3+i)/2 or (3+i)/2, etc. | 2 | yes | holo. | 2: CSD(1+√6) and CSD(1−√6) (Table 4). Weighton variants in App. B keep the same matrices | θ₁₂ = 34.28°–34.34° (≈ 0.317–0.318) | no | yes. Eqs. (14)–(25), Tables 2 and 4 |
| 2212.10666 | Abbas, Khalil | 2022 | A4 (three moduli: leptons, neutrinos, quarks) | τℓ ∈ {ω, i∞}, τν ∈ {i, (1+i)/2, …}, all exact (Sec. 5.1) | 3 (A4 singlets) | yes | holo. | 2 (NO and IO; several equivalent fixed-point pairs). The paper's second case (kN = 1) needs a deviation from the fixed point and is out of scope | ranges only (Figs. 1–2); no single prediction | no | partly. Eqs. (5.6)–(5.14), Figs. 1–2, benchmark ranges. The PMNS matrix is taken real; non-standard treatment |
| 2304.05958 | de Anda, King | 2023 | S4³ from the 10d orbifold (T²)³/(Z4×Z2) | 3 moduli fixed by the orbifold (i, i+2, ω type) | 2 | yes | holo. | 1: CSD(1−√6). Same texture as 2211.00654 | θ₁₂ = 34.34° / 34.30° (≈ 0.318), Table 5 | no | yes. Eqs. (35)–(40), Table 5 |
| 2309.15901 | de Medeiros Varzielas, King, Levy | 2023 | S4³, SU(5) GUT | 3 moduli: Eqs. (20a)–(20d), e.g. τA = 2+i, τB = i, τC = ω | 2 | yes | holo. | 2: CSD(1±√6). Benchmark given for 1+√6 only, Eq. (35) | not re-quoted. "Very close to the LMS best fit" (χ² ≈ 1.9) | no | yes. Eqs. (20), (31)–(33), (35). Weightons |
| 2312.09010 | de Anda, King | 2023 | S4³, SU(5) GUT on the orbifold (T²)³/(Z4×Z2) | 3 moduli: i, i+2, ω | 2 | yes | holo. | 1 (natural and unrestricted fits, Table 2) | θ₁₂ = 34.34° / 34.32° (≈ 0.318) | no | yes. Table 2 and the neutrino section. Charged-lepton mixing is non-diagonal (lower triangular) |
| 2401.17810 | Zhang, Zhou | 2024 | A4l × A4ν | 2 moduli at stabilisers: τl Z3-type, τν Z2-type (Table 2) | 3 | yes | holo. | 3: cases A, B, C (each fitted for NO and IO, Table 3) | θ₁₂ = 35.72° (≈ 0.341), TM2 | no | yes. Eqs. (30)–(33), Table 3 |
| 2511.16348 | Jiang, Ouyang, Zhou | 2025 | S4 (Models A, B), S4l × S4ν (Model C) | A: τν = τSU plus a charged-lepton flavon. B: τl = ω plus neutrino flavons. C: 2 moduli, ω and −1/2 + i/2 | 3 | yes | holo. | 3 (Models A, B, C) | TM1 sum rule, ≈ 0.318. Confronted with JUNO 0.3092 ± 0.0087 | no | partly. Model A Eqs. (31)–(37), Model B Eqs. (38)–(41)ff, Model C in its own section. Models A and B rely on flavon alignments |
| 2601.09598 | Shang, Lu, Ding, King | 2026 | S4′ and A5 (A′5); GL(2,3), 2O and A4×Z2 also checked, nothing new | 3 moduli (τℓ, τatm, τsol) at fixed points (Tables 2 and 4) | 2 | yes | holo. | 18: S4′ cases A–D (Table 3; A and B are the S4 LMS textures); A5 cases I–XIV (Table 5) | S4′: 0.318–0.333. A5: 0.269–0.334 | no | yes. Tables 2–6, Eqs. (4.x) and (5.11)–(5.15) |
| 2607.07865 | Hao, Yan, Liu, Li | 2026 | Δ(96) as a modular group (vector-valued modular forms) | 3 moduli (τℓ, τatm, τsol) at fixed points: 92 inequivalent ones, Table 2 | 2 | yes (superpotential Eq. 4.1) | holo. | 35 breaking patterns: 21 NO (N1–N21) and 14 IO (I1–I14) | NO: 0.2925–0.3134; IO: 0.289–0.330 (Tables 7–9) | no | yes. Eq. (4.1), Tables 2–4, 6–9 |

Duplication warning. Many cases share the same light-neutrino texture. CSD(1±√6) appears in 1910.03460
(case B), 2103.16311, 2211.00654, 2304.05958, 2309.15901, 2312.09010 and 2601.09598 (cases A and B). The
TM1 two-moduli S4 texture appears in 1908.02770, 2103.02633 and 2511.16348 (Model C). The TM2 two-A4
texture appears in 2107.04042 and 2401.17810. The number of distinct mass-matrix textures is therefore
well below 81. The lead should de-duplicate before the reproducers are assigned.

None of the in-scope papers computes leptogenesis. 1812.05620 has only a qualitative remark.

## 2. Papers examined and excluded

| arXiv | Authors (short) | Reason |
|---|---|---|
| 2512.24804 | Tavartkiladze | Modulus near the fixed point: τ = i∞ / i / ω + ε, needed for the electron mass. Non-holomorphic S3, 2 RHN. **Borderline** |
| 2604.04585 | Priya, Chauhan, Kumar, Nomura | Type-III seesaw (non-holomorphic, exact fixed points, computes leptogenesis) |
| 2612.06129 | Dutta, Priya, Chauhan | Type-III seesaw |
| 2508.05047 | Priya, Singh, Chauhan, Verma | Type-III seesaw |
| 2606.22642 | Priya, Singh, Chauhan, Verma | Type-III seesaw, domain walls; no modular fixed-point lepton model |
| 2410.00565 | Kashav, Patel | Weinberg operator (residual symmetries at τ = i) |
| (INSPIRE 3116544) | Kashav | Weinberg operator (proceedings version of the above) |
| 1812.11289 | Novichkov, Petcov, Tanimoto | Weinberg operator |
| 2206.14869 | de Medeiros Varzielas, Lourenço | Weinberg operator (two A5 moduli, GR2) |
| 2402.14915 | Ding, Feruglio, Liu | Weinberg operator, moduli near fixed points |
| 2102.04358 | Wang, Zhou | Modulus fitted near τ = i (best fit τ = −0.07 + 1.009i; the seesaw is singular at exactly τ = i) |
| 2009.14242, 2101.08718, 2102.07488, 2211.00659, 2206.04313 | Okada–Tanimoto; Feruglio et al.; Novichkov–Penedo–Petcov; Feruglio; Ishiguro et al. | Modulus near the fixed point |
| 2310.17068 | Ishiguro, Nomura, Okada, Orikasa | Modulus near the fixed points (T′ seesaw with hidden SU(2)) |
| 2604.16130 | Abbas | Modulus fitted near fixed points (non-holomorphic A4) |
| (INSPIRE 2918420) | Abbas | Two moduli near fixed points (non-holomorphic A4); no arXiv id |
| 2409.10912, 2410.21843, 2503.19251 | Nomura, Okada | Inverse / linear / new-type seesaw, near fixed points |
| 2407.13167 | Nomura, Okada | Type-II seesaw |
| 2007.15459, 2310.10091 | Nomura, Okada (et al.) | Inverse / linear seesaw |
| 2209.08796 | Du, Wang | Inverse seesaw (flipped SU(5)) |
| 2003.13219, 2010.03348, 2202.10089, 2109.13779 | Okada et al. | Radiative neutrino mass |
| 2505.21405 | Granelli, Meloni, Parriciatu, Penedo | Symmetry-protected low-scale (pseudo-Dirac) seesaw, near the point |
| 2503.14610 | Cárcamo Hernández, de Medeiros Varzielas, King, K.N. | Modulus fitted (Im τ ≈ 2); double seesaw |
| 2402.18547 | Marciano, Meloni, Parriciatu | Modulus fitted (S3 minimal seesaw with leptogenesis) |
| 1910.09473, 2010.10159 | Wang, Zhou (et al.) | Modulus fitted (minimal seesaw S4, A′5) |
| 2604.18070, 2509.22108, 2606.24277, 2611.11241, 2408.15988, 2410.24103, 2509.15183, 2406.02527 | non-holomorphic model papers | Modulus fitted |
| 2607.18803 | Behera, Das, Mondal | Modulus fitted (non-holomorphic A4, resonant leptogenesis) |
| 2404.06520, 2108.09655, 2206.14675, 2101.12724, 2109.11379 | Ding/King et al.; Charalampous et al. | Modulus fitted (GUT models) |
| 2407.06618 | Basiouris, Crispim Romão, King, Leontaris | Moduli fitted (fluxed GUT) |
| 2303.02071, 2308.16901, 2405.13460 | Ding, King, Li, Lu et al. | Eclectic models: modulus fitted, or Weinberg operator |
| 2505.12916 | Ding, King, Lu, Weng | Single modulus fitted (weighton) |
| 2302.11183, 2307.01419 | Abe, Higaki, Kawamura, Kobayashi | Modulus near i∞ (Froggatt–Nielsen-like hierarchy) |
| 2401.16257 | Ricky Devi | Modulus fitted (Siegel) |
| 2611.41339 | Kang, Kumar | Uses the fitted-τ A4 model of 2205.02796 |
| 2008.05329 | de Medeiros Varzielas, Levy, Zhou | Formalism for stabilisers; no neutrino model |
| 2012.01397 | Du, Wang | No seesaw model (SUSY-breaking constraints) |
| 2310.10369, 2411.04900, 2405.08316, 2611.37441 | stabilisation / domain walls / inflation | No flavour mass matrices |
| 2311.09282, 2402.16963, 2307.03384, 2502.07877 | reviews | No new model (reviews of earlier models) |
| 2601.18397, 2203.06219, 2012.04131 | phenomenology | No new model (tests of existing patterns) |
| 1906.11414, 2507.02840 | Chen, Ding, King, Li; Yan et al. | Not modular (traditional flavour symmetry) |
| 1908.11867 | Criado, Feruglio, King | Modulus fitted; charged leptons from flavons |
| 2207.04609, 2307.14410, 2604.01422 | various | Quark sector only |

About 980 further records were screened by abstract only (mainly the citers of Feruglio 1706.08749 and
of the seed papers). They were dropped because the modulus is fitted, or the mechanism is not a type-I
seesaw, or they are not lepton-flavour model papers. They are not listed one by one. The screening
database is kept at `/tmp/lib/data/all.json` in the Librarian's workspace (not committed).

## 3. Searches run (all on 2026-12-22)

INSPIRE (`https://inspirehep.net/api/literature`, `sort=mostrecent`, `size=250`, paged where needed):
- Citations (`refersto:recid:N`) of: 2601.09598, 2211.00654, 2008.05329, 2511.16348, 2512.24804,
  2309.15901, 2607.07865, 1910.03460, 1908.02770, 1906.02208, 2103.02633, 2107.04042, 2206.14869,
  2401.17810, 2304.05958, 2312.09010, 2604.04585, 2410.00565, 2102.04358, 2404.06520, 2212.10666,
  2103.16311, 2111.05674, 1812.05620, 1706.08749 (Feruglio, all citers), 1803.10391, 1806.11040,
  1807.01125, 2311.09282, 1811.04933, 1812.11289. (Note: `refersto:arxiv:` returns garbage on INSPIRE;
  use `refersto:recid:`.)
- References (`citedby:recid:N`) of: 2601.09598, 2604.04585, 1910.03460, 2211.00654, 2511.16348,
  2410.00565, 2512.24804.
- Title searches: `t modular and t "fixed point(s)"`, `… t stabiliser/stabilizer`, `… t "self-dual"`,
  `… t cusp`, `… t residual`, `t "non-holomorphic modular"` (and with `t seesaw`), `t "nonholomorphic modular"`,
  `t "littlest" and t modular`, `t modular and t "golden ratio" / "trimaximal" / "TM1" / "TM2" /
  "tri-bimaximal" / "minimal seesaw" / leptogenesis`, and
  `t modular and (t neutrino or t lepton or t flavor or t flavour or t seesaw or t leptogenesis) and date > 2017`.
- Full-text: `fulltext:"fixed point" and t modular and fulltext:"right-handed neutrino" and t neutrino`,
  `fulltext:"stabiliser" and t modular`, `fulltext:"two modular symmetries"`,
  `fulltext:"multiple modular symmetries" and fulltext:seesaw`, `fulltext:"littlest modular seesaw"`.
- Authors: Levy M., Lourenço J., de Anda F.J., Zhou Ye-Ling, de Medeiros Varzielas I., King S.F.
  (after 2022), Lu Jun-Nan, Shang Er-Hao (each combined with `t modular`).

arXiv API (`export.arxiv.org/api/query`, max 300): `abs:modular AND abs:"fixed point" AND abs:seesaw`;
`abs:modular AND abs:"fixed points" AND abs:neutrino`; `abs:modular AND abs:stabiliser`;
`abs:modular AND abs:stabilizer AND abs:neutrino`; `abs:"multiple modular"`;
`abs:modular AND abs:"two moduli"`; `abs:modular AND abs:"three moduli"`;
`abs:"littlest seesaw" AND abs:modular`; `abs:modular AND abs:"residual symmetry" AND abs:neutrino`;
`abs:"modular symmetries" AND abs:seesaw`.

The search reached saturation. The last rounds of citation-chasing (citers of 2103.16311, 2111.05674,
2212.10666, 1812.05620) produced no new in-scope candidates.

## 4. Doubts and borderline calls (for the lead to rule on)

1. **Flavons.** The scope does not mention flavons. 1812.05620 (bulk flavons aligned by the orbifold)
   and 2511.16348 Models A and B (flavon alignments in one sector) have all moduli exactly at fixed
   points, but part of the flavour structure comes from assumed flavon VEVs. They are included and
   flagged. Exclude them if the atlas should be "moduli only".
2. **2512.24804 (Tavartkiladze)** is excluded because τ = fixed point + ε (ε is needed for mₑ). Its
   neutrino textures are set by the fixed-point residual symmetry, and the brief named it as a starting
   point. If the lead accepts "ε affects only the charged leptons", it could come back in.
3. **2212.10666** takes a real PMNS matrix and quotes only allowed ranges, not a best fit. Reproducing
   its "published fit" may not be well-defined.
4. **2111.05674.** One of the three heavy fermions is dark matter and decouples, and the model has many
   free couplings. It is a type-I seesaw at τ = i, but not a "predictive" LMS-type model.
5. **2103.16311 and 2309.15901** report fits at the GUT scale, including charged-lepton corrections and
   weighton factors. The reproducers need the RG and threshold conventions from the papers.
6. **Δ(96) (2607.07865)** is not one of the usual Γ_N. It is built from vector-valued modular forms. It
   is included because the moduli sit exactly at fixed points with a type-I 2RHN seesaw.
7. **Non-holomorphic models exactly at fixed points with a type-I seesaw.** I found none. The only
   exact-fixed-point non-holomorphic papers use a type-III seesaw (2604.04585) or near-fixed-point
   moduli (2512.24804). The "separate family" in SCOPE.md is currently empty.
8. **Abstract-level exclusions.** Most exclusions of the form "modulus fitted" rest on abstracts plus
   (for the papers in Table 2) a check of the text for the quoted τ value. A paper whose abstract hides an
   exact-fixed-point appendix model could have been missed.
