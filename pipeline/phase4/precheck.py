"""Phase 4 pre-run check (results/phase4/precheck.json):
 1. A5's sneutrino-washout systematic (a5new/susy_dme/wfac_output.txt: eta(wfac)/eta(std) for wfac = 2/3 and 2, i.e.
    washout factor 4/3 and 4) reproduced through the phase-4 code path (registry Yhat of R15-R22 -> spec Yukawa builder
    -> core4.Row4.eta with tags wash43 / wash4) at A5's own points (x, M1, tan b = 10);
 2. core4.run_be (A5 susy_uls with zmin passed through) equals susy_uls.run at zmin = 1e-3;
 3. time per solve for every systematic.
Writes nothing to the phase-4 solve cache (uses a throw-away cache directory)."""
import json, os, sys, time, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import core4
core4.CACHE = tempfile.mkdtemp(prefix='p4pre_')
A5ROW = {'I': 'R15', 'II': 'R16', 'III': 'R17', 'IV': 'R18', 'V': 'R19', 'VI': 'R20', 'VII': 'R21', 'VIII': 'R22'}
# a5new/susy_dme/wfac_output.txt
A5 = [('V', 0.1, 3.63e10, 1.75, 0.41), ('VII', 0.1, 1.08e10, 1.29, 0.51), ('II', 0.2, 3.13e10, 1.21, 0.57),
      ('III', 10, 3.09e11, 1.68, 0.37), ('VI', 0.1, 1.23e10, 1.14, 0.76), ('VIII', 0.1, 7.67e9, 1.17, 0.72),
      ('I', 10, 2.51e11, 1.56, 0.39), ('IV', 10, 3.33e11, 1.31, 0.55)]
out = dict(washout=[], be=[], timing={})
for K, x, M1, r43, r4 in A5:
    R = core4.Row4(A5ROW[K]); lr = float(np.log10(x)); lm = float(np.log10(M1))
    e0 = R.eta('thermal', lr, lm)  # warm-up not used
    from atlas.run import eta_mssm
    h, M = R.yukawa('primary', lr, lm)
    std = eta_mssm(h, M, init=0, tanb=10.0)
    a = R.eta('wash43', lr, lm)[0]; b = R.eta('wash4', lr, lm)[0]
    row = dict(case=K, row=A5ROW[K], x=x, M1=M1, eta_std=std, ratio_wash43=a / std, ratio_wash4=b / std,
               a5_wash43=r43, a5_wash4=r4, d43=a / std - r43, d4=b / std - r4,
               dlog10_43=float(np.log10((a / std) / r43)), dlog10_4=float(np.log10((b / std) / r4)))
    out['washout'].append(row)
    print('%-4s x=%-4g M1=%.2e std %.3e  4/3: %.3f (A5 %.2f)  4: %.3f (A5 %.2f)' % (K, x, M1, std, a / std, r43, b / std, r4), flush=True)
sys.path.insert(0, '/home/claude/a5new/susy'); import susy_uls
for rid, lr, lm, tb in [('R22', -1.0, 9.9, 10.0), ('R22', -1.0, 11.2, 10.0), ('R15', 0.25, 11.3, 10.0), ('R22', -1.0, 10.5, 2.0), ('R16', -0.75, 10.5, 30.0)]:
    R = core4.Row4(rid); h, M = R.yukawa('primary', lr, lm)
    e1, m = core4.run_be(h, M, tb); e2, m2 = susy_uls.run(h, M[0], M[1], susy=True, tanb=tb)
    out['be'].append(dict(row=rid, lr=lr, lm=lm, tanb=tb, run_be=e1, susy_uls_run=float(np.real(e2)), model=m))
    print('BE', rid, lr, lm, tb, m, e1, e2, flush=True)
R = core4.Row4('R22')
for tag in ['primary', 'thermal', 'boltzmann', 'tb2', 'tb30', 'deco03', 'deco3', 'wash43', 'wash4', 'fit:lhs03']:
    ts = []
    for lm in (10.05, 10.3, 10.55):
        t = time.time(); R.eta(tag, -0.875, lm, z=2.0); ts.append(time.time() - t)
    out['timing'][tag] = float(np.mean(ts))
    print('time', tag, '%.2f s' % np.mean(ts), flush=True)
json.dump(out, open(os.path.join(core4.OUT, 'precheck.json'), 'w'), indent=1, default=float)
