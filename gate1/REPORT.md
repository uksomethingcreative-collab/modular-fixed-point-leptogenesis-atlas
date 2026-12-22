# Gate 1: A5 regression (docs/PLAN.md Section 8, gate 1)

Run on 22 December 2026, after the plan was frozen (prereg-v1, DOI 10.5281/zenodo.25510883).
References: a5-modular-leptogenesis at commit 1221b18, the six files named in PLAN gate 1.
Code: `pipeline/atlas` (model, conventions, Yukawa builder, solver wrappers) and `pipeline/gate1.py`.
Software: ULYSSES 3.0.2 (PyPI source, sha256 0d3d8c1a0aadeae3…, with the A5 2BE2F fix applied on import),
Python 3.13.18, numpy 2.5.3, scipy 1.18.1, numba 0.68.1.

## Verdict

**Gate 1 failed at one stored point out of 2,975. The cause was found and is recorded below. It is a
property of the computing environment, not of the pipeline, so the gate's purpose is met.** Under PLAN Section 10
("nothing new is run until the cause is found and recorded"), work may now go on to gates 2 and 3.

## Results

| Reference set | Points | Failing | Worst \|Δlog₁₀ η_B\| | Seconds per point |
|---|---|---|---|---|
| SM, ULYSSES 2DME grids (9 cases × 288 points) | 2,592 | 1 | 0.155 (the failing point); next worst < 0.01 | 0.15 |
| MSSM bisection histories (96 settings) | 364 | 0 | 6×10⁻⁹ | 1.15 |
| T_RH solves (5 cases) | 19 | 0 | 0.011 | 0.90 |

- Sign of η_B: agrees at all 2,975 points.
- SM points: median |Δlog₁₀ η_B| is 2×10⁻⁷ and the 99th percentile is 1.5×10⁻⁴.
- Stored NaN values: none in the references.
- **Derived quantities (110 checks, all pass):** the minimum lighter heavy mass with η_B ≥ 6.1×10⁻¹⁰ on each SM
  grid is identical to A5's for all nine cases (for example VIII and VII 3.16×10¹⁰ GeV, II 1.05×10¹¹ GeV); each
  MSSM minimum-M₁ point and each T_RH,min point reproduces A5's value.
- **Admission:** all nine cases re-admit with the same convention as A5, reproducing the paper's angles and δ
  (score ≤ 0.32; δ within 0.2°).
- **Extra check:** for case VIII, 42 grid points run through A5's original `a5_lepto.etaB` and through the
  pipeline agree exactly (relative difference 0).

## The failing point and its cause

Case VI, x = M_sol/M_atm = 10⁻³, M_atm = 10^9.5 GeV, so the lighter heavy mass is 3.2×10⁶ GeV. This is the
extreme corner of A5's grid.
- A5 stored η_B = 5.23×10⁻¹⁴; the pipeline gives 7.48×10⁻¹⁴ (Δlog₁₀ = 0.155).
- **A5's own unmodified code, run today, also gives 7.48×10⁻¹⁴.** So the difference comes from the numerical
  environment (library versions behind ULYSSES's stiff ODE solve), not from the atlas pipeline.
- The pipeline is deterministic: three reruns give identical values.
- The neighbouring points (M_atm = 10^9.75 and 10^10 GeV) agree to 10⁻⁵.
- The value is four orders of magnitude below the observed asymmetry, so no verdict depends on it.

**Consequence for the atlas:** η_B values far below the target, at the edge of the scan, can differ between
software environments by tens of per cent. Verdicts are set by points near 6.1×10⁻¹⁰, where agreement here is
better than 10⁻⁴ in log₁₀. Library versions are recorded with every run.

## Cost (for the PLAN Section 10 record)

830 s in total (0.23 core-hours), recorded as validation. Per point: SM 2DME 0.15 s, MSSM 1.15 s, T_RH solve
0.9 s. PLAN Section 10 asks for this to be entered by amendment before group G1 starts; that amendment
awaits Josh's sign-off.

Per-point results: `gate1/*.json` (inputs, A5 value, new value, pass/fail, time). Summary: `gate1/summary.json`.
