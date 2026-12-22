# Source papers

PDFs are kept locally, not committed: most arXiv papers are not licensed for redistribution. Fetch each one from https://arxiv.org/pdf/<id> and check its SHA-256 below. Downloaded 2026-12-22 (latest versions on that date).

| arXiv id | SHA-256 |
|---|---|
| 1812.05620 | `c49c8b8351796a402764cdb99571d521aaeda9cdf2eb09a134379f8a2172045a` |
| 1906.02208 | `4ccf103e02ca84ca6b5224f84447765a9f2fc9b0835f30a0c87d79bcc649332d` |
| 1908.02770 | `8840595ccf27952b71c2152709d78c4dbfbc8c6334a314a7094597ded4410a4a` |
| 1910.03460 | `c331a5fce941dea5ab299357c17a349ca9e867f6494f8d85cee553c446a51e13` |
| 2103.02633 | `efa2ce6514f2b0e3b7725e1d42d46c11fecdb30ed087e2a90535eef41c289ffe` |
| 2103.16311 | `c7cdae7be59f19a0915ea880bc1bf25b6024d369b8d2d0062f159f1ca8c11653` |
| 2107.04042 | `f37a05421bdae50778d79bdf067b66a4c32a866fdbde660d0c52629f480d887d` |
| 2111.05674 | `f5fba10c5d0cbcc3753027ee04577d0e3c17e264ff7f67b352a702e0036f8f46` |
| 2211.00654 | `f021e63ce1b2d18776bf5a95d7c587c93ce9e2c8080a7f2bf0e7b2400959b262` |
| 2212.10666 | `6a584fb07c1ae6f5c9ba845494fddbb80173bb99ad5358e6ba5f68964646c42d` |
| 2304.05958 | `465bf11bfc0cfa2e2f4883630fde8106458bf6e00aa92ecae8a897fbf1e80349` |
| 2309.15901 | `87e411ed9fb8fe091092aa782a46ce0f92b4bb31c587769d0ff3e9606b62a2d2` |
| 2312.09010 | `357636db1ddfe1f2d0aa62df4651a953bff765161ea004972f850db3df697581` |
| 2401.17810 | `62ed394cd9e7dc325f3a3e8367657b63753d35493a0cd995fb251ed9c0f14032` |
| 2511.16348 | `cc78cbb281cae9e9e25635d1533647cc80b0544fc1431ae5fe758e2eca8f4e00` |
| 2601.09598 | `9e63fb338165018cb79cf1c31a27f88b7ec9466d00d82a45a7aa145e2922e6bc` |
| 2607.07865 | `0077919af1e44300cc503ff7a32b43b81e4d78b66d2f909c8b8e69c8ecfc160b` |

## NuFIT tables (P3, G2 region validation; added by the admissions registrar, 22 December 2026)

Downloaded 2026-12-22 into `papers/nufit/` (not committed, like the papers above). Used: Table 1 (3σ ranges, with and
without Super-Kamiokande atmospheric data) of each.

| File | Source URL | Used for | SHA-256 |
|---|---|---|---|
| `nufit/1811.05487.pdf` | https://arxiv.org/pdf/1811.05487 | NuFIT 4.0 (cited by 1908.02770 as [63, 64]) | `e7a334e95e237787817c8d69ac678bd162f9dfdcdec58ed6e88b628bbbbcb96e` |
| `nufit/2410.05380.pdf` | https://arxiv.org/pdf/2410.05380 | NuFIT 6.0 (cited by 2511.16348 as [6]) | `66ff020fea48d04fe703e99559d625ed3d0bacfc36cbf619b8df16652d54194f` |

## NuFIT 6.1 (PLAN Section 3; added by the fitter, 22 December 2026)

**Does NuFIT 6.1 already include JUNO? Yes.** Esteban, Gonzalez-Garcia, Maltoni, Martinez-Soler, Pinheiro, Schwetz,
"Lessons from the first JUNO results", arXiv:2601.09791 (v1, 14 Jan 2026), Sec. 1 and Sec. 3: JUNO's first-data
determinations of Δm²₂₁ and θ₁₂ (their re-analysis "cnf 2", χ² marginalised over Δm²₃ℓ, so no JUNO Δm²₃ℓ information)
are incorporated in NuFIT 6.1, which also adds SNO+ and new IceCube data. So NuFIT 6.1's sin²θ₁₂ and Δm²₂₁ profiles
contain JUNO; sin²θ₁₂ is not in the atlas χ² (PLAN Section 3), but the Δm²₂₁ profile is. The same paper quotes, for
NuFIT 6.1 itself, Δχ²(IO−NO) = 1.49 (without SK-atm) and 5.91 (with SK-atm), and Δm²₃₁ = 2.511 +0.021/−0.020,
Δm²₃₂ = −2.484 ± 0.020 (10⁻³ eV², with SK-atm).

| File | Source URL | Used for | SHA-256 |
|---|---|---|---|
| `nufit/2601.09791.pdf` | https://arxiv.org/pdf/2601.09791 | Whether NuFIT 6.1 includes JUNO (it does) | `0608f4eca5af9373486aebd8d50f52f610f212aa0ff1a75c7acf386e82dca6d1` |

**NuFIT 6.1 one-dimensional Δχ² tables: not obtained.** They are published only at http://www.nu-fit.org (ref. [13] of
2601.09791); that host is refused by this session's network policy (shell and web fetch, 22 December 2026). No other
NuFIT version has been substituted. The fit stage (PLAN Section 3) waits until the tables are placed in `papers/nufit/`.
*Retry after the host was allowed (22 December 2026):* the proxy now connects, but https://www.nu-fit.org presents a
self-signed certificate (CN = www.nu-fit.org, O = IFT Projects, issuer = itself), so TLS verification fails; the proxy
does not carry plain HTTP, and the web-fetch tool cannot read the site either. TLS verification was not disabled. Tables
still not obtained; nothing substituted.

## NuFIT 7.0 tables (amendment A8)
Downloaded from www.nu-fit.org by Josh Butler on 2026-12-22, because the site's self-signed certificate blocks automated
fetching. Copied into `papers/nufit/v70/`. "TByes" means with tabulated SK atmospheric data, which is the plan's
default; "TBoff" means without it. Each file holds the full projections, including the 1D Δχ² projections
(T13, T12, T23, DCP, DMS, DMA) for one ordering. Paper: arXiv:2612.27390.

| File | SHA-256 |
|---|---|
| v70.release-TByes-NO.txt.xz | ae447139816ed88d27b68620b3a7c576d5ca2ce1a58eb4a5555a72e10bb29e69 |
| v70.release-TByes-IO.txt.xz | 5c85a0b87b836809d851067732e5e8b88cc153cb0a4c8b5bd120f9de84f6eb27 |
| v70.release-TBoff-NO.txt.xz | 4d3532a625073b95f6be5538d3894a38cae77e464b88ee957505d6b75413d8ba |
| v70.release-TBoff-IO.txt.xz | a85941762a81c31f80f00cb029d3129209e44f9aeaec81b67111cd4c8a527f9b |

## NuFIT 7.0 paper (amendment A8; added by the fitter, 22 December 2026)

| File | Source URL | Used for | SHA-256 |
|---|---|---|---|
| `nufit/2612.27390.pdf` | https://arxiv.org/pdf/2612.27390 | NuFIT 7.0: JUNO content, NO–IO offset, cross-check of the 3σ ranges | `7a502ed70cbf378070e5d2d121cab474af5bf0e05c5edeec6f89db71f8c90bbb` |

The four `v70/` table hashes above were re-checked by the fitter with `sha256sum` and match.

**JUNO data in NuFIT 7.0** (2612.27390, Sec. 1, Sec. 3 and Appendix A): the JUNO 207.2-day spectrum (156 data
points) is included as a reactor data set, alongside SNO+ (Datasets I and II), SK-Gd reactor and RENO 3800 days. In the
global fit JUNO enters both the "12" sector (Solar + RLBL+J, marginalised over Δm²₃ℓ) and, through RMBL+J, the
Δm²₃ℓ determination and the mass-ordering preference. So the 7.0 Δm²₂₁ and Δm²₃ℓ profiles and the NO–IO offset
contain JUNO information. JUNO's θ₁₂ enters only the T12 profile, which is not in the atlas χ² (PLAN Section 3).

**NO–IO offset used:** Δχ²(IO−NO) = 14.229, the minimum of every 1D profile in `v70.release-TByes-IO.txt`. The paper
gives 14.2 for the analysis with ATM tables (abstract; Table 2 header).

## NuFIT 6.0 tables (amendment A9: the pre-JUNO θ₁₂ profile)
Fetched on 2026-12-22 over plain HTTP from http://www.nu-fit.org/sites/default/files/<file>. Josh Butler passed on the
link from the site's "Available data files" section. HTTPS fails because of the site's self-signed certificate. Plain
HTTP has no transport-level integrity check, so the files were checked as follows: each xz archive passes `xz -t`,
and the 1D θ₁₂ projection has its minimum at sin²θ₁₂ = 0.310 on the grid. That is consistent with NuFIT 6.0's
published 0.308 (+0.012/−0.011, arXiv:2410.05380). The IO file's θ₁₂ minimum carries the IO−NO offset (6.075).

| File | SHA-256 |
|---|---|
| v60.release-TByes-NO.txt.xz | 852b7791b276fe46749f00478bdd524426bae4fa42e9b5536687b001f2f11b14 |
| v60.release-TByes-IO.txt.xz | 097cce0c1045863e38a302cb787c59162078f3ee881edd67172e0e4838cbfe02 |
| v60.release-TBoff-NO.txt.xz | 575d96a0766b095a948780fbb2260c973d538f703ff05c65f7398a610013958e |
| v60.release-TBoff-IO.txt.xz | 1ce0c07ef6c4705d0e7ba27290cf011a56ad5f45a889fb73523b13b82000b713 |
| v60.release-notes.pdf | 9611d5a74f62f7ac9b344bdd9d0f7256ed8056e4ee25b9d0b54b4d9582edeb41 |
