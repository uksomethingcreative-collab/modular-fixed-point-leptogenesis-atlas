"""The atlas registry: every census case with its admission status, and ROWS for the leptogenesis stage.

    from atlas.registry import ROWS, CASES
    row = ROWS['R07']
    h, M, names = row.yukawa((1e10, 1e11))       # free ratios: one mass per named state (row.heavy_names order)
    h, M, names = row.yukawa(1e10)               # fixed ratios: the lightest heavy mass; the others follow
    h, M, names = row.yukawa(1e10, ratio=0.5)    # natural-range rows: the natural parameter as well

`h` is i*Y (3 x 3, rows e, mu, tau in the charged-lepton mass basis, columns N by ascending mass, third column zero
for 2RHN), exactly the matrix the A5 code and run.py pass to ULYSSES (CONVENTIONS); M the sorted heavy masses (GeV).
Y = Yhat diag(M)^(1/2) / v with v = 174 GeV (SM normalisation, also for supersymmetric models, as in a5.py).

Importing this module only reads models/registry.json. `python3 -m atlas.registry --build` (from pipeline/) reruns
the uniform admission routine (admission.py) on every case of admission_cases.py, the de-duplication of PLAN
Section 4 (corrected dedup.same_fit, structure first: ruling R9/P2), the Section 5 pre-screen, and writes
models/registry.json and models/REGISTRY.md.
"""
import json
import os
import numpy as np

V = 174.0
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
JSON_PATH = os.path.join(REPO, 'models', 'registry.json')
MD_PATH = os.path.join(REPO, 'models', 'REGISTRY.md')


def _c(a):
    a = np.asarray(a, complex)
    return [a.real.tolist(), a.imag.tolist()]


def _uc(x):
    return np.array(x[0]) + 1j * np.array(x[1])


class AtlasRow:
    """One atlas row (a distinct Yhat class). Yhat in sqrt(meV): m_nu = Yhat Yhat^T (meV), columns = named states."""

    def __init__(self, d):
        self.d = d
        self.row_id = d['row_id']
        self.members = d['members']
        self.status = d['status']
        self.labels = d['labels']
        self.rhn = d['rhn']
        self.susy = d['susy']
        self.tan_beta = d['tanb']
        self.ratio_class = d['ratio_class']
        self.ratio_range = d['ratio_range']
        self.prescreen = d['prescreen']
        self.run = d['run']
        self.heavy_names = d['heavy_names']
        self.yhat_meV = _uc(d['yhat'])
        self.fixed_ratios = None if d.get('fixed_ratios') is None else np.array(d['fixed_ratios'])
        self.reference_masses = d.get('reference_masses')
        self.g3 = d.get('g3')

    def yhat(self, ratio=None):
        """Yhat (sqrt(GeV)) in the admitted convention. Natural-range rows of G3 kind take the natural parameter."""
        if self.g3 is not None:
            return _g3_yhat(self.g3, 1.0 if ratio is None else ratio)[0] * 1e-6
        return self.yhat_meV * 1e-6

    def yukawa(self, M, ratio=None):
        """(h = i Y padded to 3 x 3, sorted masses, state names in that order)."""
        if self.g3 is not None:
            Yh, rel = _g3_yhat(self.g3, 1.0 if ratio is None else ratio)
            Yh = Yh * 1e-6
            Ms = float(np.atleast_1d(M)[0]) * rel / rel.min()
            names = ['N%d' % (i + 1) for i in range(len(Ms))]
        elif self.ratio_class == 'fixed':
            Yh = self.yhat()
            Ms = float(np.atleast_1d(M)[0]) * self.fixed_ratios
            names = list(self.heavy_names)
        else:                                            # free, or natural-range with Yhat independent of the ratio
            Yh = self.yhat()
            Ms = np.asarray(M, float)
            names = list(self.heavy_names)
            if Ms.size != Yh.shape[1]:
                raise ValueError('%s needs %d masses, in the order %s' % (self.row_id, Yh.shape[1], names))
        idx = np.argsort(Ms)
        Y = Yh[:, idx] @ np.diag(np.sqrt(Ms[idx])) / V
        h = np.zeros((3, 3), complex); h[:, :Y.shape[1]] = 1j * Y
        return h, tuple(float(x) for x in Ms[idx]), tuple(names[i] for i in idx)

    def __repr__(self):
        return 'AtlasRow(%s, %s, %s, %s)' % (self.row_id, self.members, self.status, self.prescreen)


def _g3_yhat(g3, g):
    """1906.02208 with the Dirac-coupling ratio g = g_A/g_B (R10, natural range [0.1, 10]). The light fit fixes
    X = V diag(mu) V^T in the (N_A, N_B) basis; M_N = G X^-1 G with G = diag(g, 1); Yhat = (A, B) G W* diag(M)^-1/2,
    then the admitted convention element. Returns (Yhat in sqrt(meV), relative heavy masses ascending)."""
    A, Bc, X = _uc(g3['A']), _uc(g3['B']), _uc(g3['X'])
    G = np.diag([g, 1.0])
    MN = G @ np.linalg.inv(X) @ G
    from .conventions import takagi
    W, r = takagi(MN)
    D = np.column_stack([A, Bc]) @ G
    Yh = D @ W.conj() @ np.diag(1 / np.sqrt(r))
    Bm = _uc(g3['Bmat'])
    Yh = Bm @ Yh
    if g3['conj']:
        Yh = Yh.conj()
    return Yh, r


def load():
    if not os.path.exists(JSON_PATH):
        return {}, {}
    d = json.load(open(JSON_PATH))
    return d['cases'], {k: AtlasRow(v) for k, v in d['rows'].items()}


CASES, ROWS = load()


# ======================================================================================================================
# build
# ======================================================================================================================
def build():
    import pickle
    from . import admission_cases as AC
    from .admission import admit, distance, mirror, observables
    from . import cp, a5, g2_g3
    from .conventions import takagi

    results = {}
    for c in AC.CASES:
        results[c.key] = admit(c)
        print('%-36s %s' % (c.key, results[c.key]['status']), flush=True)

    # ---------------------------------------------------------------- gate-1 check (A5 I-IX), A5 amendment
    gate1 = {}
    for k in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'):
        r = results['2601.09598_A5_%s' % k]
        old = a5.MODELS[k].basis()
        new_el = r['element']
        same = (tuple(new_el['perm']) == tuple(old['perm']) and new_el['conj'] == old['conj'] and new_el['ul'] == 'U'
                and len(r['passing']) == 1)
        newel = [t for t in r['table'] if t['el']['ul'] == 'U*']
        gate1[k] = dict(unique=len(r['passing']) == 1, same_element=bool(same), element=r['element_name'],
                        min_new_element_worst=float(min(t['worst'] for t in newel)),
                        any_new_element_passes=any(t['ok'] for t in newel))

    # ---------------------------------------------------------------- P3: G2 region validation
    region = None
    if os.path.exists('/tmp/registrar/region.json'):          # scratch output of the P3 scan (see REGISTRY.md)
        region = json.load(open('/tmp/registrar/region.json'))
    elif os.path.exists(JSON_PATH):
        region = json.load(open(JSON_PATH)).get('region')

    # ---------------------------------------------------------------- registry entries
    entries = {}
    for c in AC.CASES:
        r = results[c.key]
        m = c.meta
        e = dict(key=c.key, group=c.group, paper=c.paper, case=c.label, status=r['status'],
                 reason=r.get('reason', ''), rhn=m['rhn'], ratio_class=m['ratio_class'], ratio_range=m['ratio_range'],
                 n_free=m['n_free'], low_predictivity=m['n_free'] >= 5, susy=m['susy'], tanb=m['tanb'],
                 labels=list(m['labels']), structure=m['structure'], source=m.get('source', ''),
                 element=r.get('element_name'), passing=r.get('passing', []), classes=r.get('classes'),
                 excluded_cp_conjugate=r.get('excluded_cp_conjugate', []),
                 dropped=[dict(obs=d['obs'], quoted=d['quoted'], implied=d['implied'], relation=d['relation'])
                          for d in r.get('dropped', [])],
                 runner_up_worst=r.get('runner_up_worst'), n_elements=r.get('n_elements'), box=r.get('box'),
                 r5_needed=r.get('r5_needed'), r5=r.get('r5'),
                 bench_params=r.get('bench_params'), row=None, prescreen=None, mirror=[], merged_with=[])
        if m.get('out_of_scope'):
            e['routine_status'] = e['status']
            e['status'] = 'Out of scope'
            e['reason'] = m['out_of_scope'] + ' (routine verdict: %s)' % e['routine_status']
        if r.get('dropped'):
            e['labels'].append('paper inconsistency (A7): dropped %s' % ', '.join(d['obs'] for d in r['dropped']))
        if r.get('r5_needed'):
            e['labels'].append('benchmark inside the input box (R5; %s met only through (a))' % ', '.join(r['r5_needed']))
        if r.get('scores'):
            e['scores'] = {k: {kk: float(vv) if not isinstance(vv, (bool, np.bool_)) else bool(vv) for kk, vv in v.items()}
                           for k, v in r['scores'].items()}
        entries[c.key] = e

    # region-validated G2 cases (P3)
    for k in ('1908.02770', '2511.16348-C'):
        e = entries[k]
        e['region'] = region
        if region is None:
            e['status'] = 'Admitted'; e['labels'].append('region check provisional (P3 not done)')
        else:
            e['status'] = 'Admitted'
            e['labels'].append('region-validated with the published NuFIT tables (P3)' if k.endswith('C') else
                               'region-validated with the published NuFIT 4.0 tables (P3); provisional: NO minima '
                               '3.6-5.2% below the paper\'s "approx." values (see REGISTRY.md)')
        e['reason'] = 'P3 region validation'

    # R4: several printed fits of one branch -> benchmark = designated if admitted, else lowest-chi2 admitted
    sets = {}
    for c in AC.CASES:
        fs = c.meta.get('fit_set')
        if fs:
            sets.setdefault(fs, []).append(c)
    for fs, cs in sets.items():
        adm = [c for c in cs if entries[c.key]['status'] == 'Admitted']
        if not adm:
            continue
        des = [c for c in adm if c.meta.get('designated')]
        bench = des[0] if des else min(adm, key=lambda c: c.meta['chi2'])
        des_all = [c for c in cs if c.meta.get('designated')]
        ref = des_all[0] if des_all else min(cs, key=lambda c: c.meta['chi2'])
        flagged = entries[ref.key]['status'] != 'Admitted'
        for c in adm:
            if c is not bench:
                entries[c.key]['status'] = 'Admitted'
                entries[c.key]['labels'].append('secondary fit of the same branch (R4): not a row; benchmark is %s' % bench.key)
                entries[c.key]['secondary_of'] = bench.key
        if flagged:
            entries[bench.key]['labels'].append('flagged (R4): the designated / lowest-chi2 fit of this branch fails admission')

    # ---------------------------------------------------------------- candidate rows (one per Yhat class)
    cands = []
    for c in AC.CASES:
        e = entries[c.key]; r = results[c.key]
        if e['status'] not in ('Admitted', 'Convention-ambiguous') or e.get('secondary_of'):
            continue
        if c.key in ('1908.02770', '2511.16348-C'):
            mod = g2_g3.G2[c.key]
            Yh = mod.yhat() * 1e6                                   # sqrt(GeV) -> sqrt(meV)
            cands.append(dict(key=c.key, cls=0, yhat=Yh, heavy=mod.d, element='representative point (P = 1, no conj)'))
            continue
        for i, cr in enumerate(r['class_results']):
            cands.append(dict(key=c.key, cls=i, yhat=cr['yhat'], heavy=cr['heavy'], element=cr['element_name'],
                              el=cr['element'], bench=cr['bench_params']))

    # ---------------------------------------------------------------- de-duplication (P2, R9)
    n = len(cands)
    D = np.full((n, n), np.inf); Dm = np.full((n, n), np.inf)
    for i in range(n):
        for j in range(n):
            if i != j:
                D[i, j] = distance(cands[i]['yhat'], cands[j]['yhat'])
                Dm[i, j] = distance(cands[i]['yhat'], mirror(cands[j]['yhat']))
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    same_fit_pairs, struct_blocked = [], []
    for i in range(n):
        for j in range(i + 1, n):
            if max(D[i, j], D[j, i]) <= 1:
                si, sj = entries[cands[i]['key']]['structure'], entries[cands[j]['key']]['structure']
                fixed_ok = True
                if entries[cands[i]['key']]['ratio_class'] == 'fixed' and cands[i]['heavy'] is not None \
                        and cands[j]['heavy'] is not None:
                    hi, hj = np.sort(cands[i]['heavy']), np.sort(cands[j]['heavy'])
                    fixed_ok = len(hi) == len(hj) and np.allclose(hi / hi[0], hj / hj[0], rtol=0.01)
                if si == sj and fixed_ok and cands[i]['key'] != cands[j]['key']:
                    parent[find(j)] = find(i); same_fit_pairs.append((cands[i]['key'], cands[j]['key'], float(D[i, j])))
                elif cands[i]['key'] != cands[j]['key']:
                    struct_blocked.append((cands[i]['key'], cands[j]['key'], float(D[i, j])))
    mirrors, near_mirrors = [], []
    for i in range(n):
        for j in range(i + 1, n):
            dm = max(Dm[i, j], Dm[j, i])
            if dm <= 1:
                mirrors.append((cands[i]['key'], cands[j]['key'], float(dm)))
            elif dm <= 5:
                near_mirrors.append((cands[i]['key'], cands[j]['key'], float(dm)))

    # row ids in registry order
    rows, rid_of = {}, {}
    k = 0
    for i, cd in enumerate(cands):
        root = find(i)
        tag = ('amb', cd['key']) if entries[cd['key']]['status'] == 'Convention-ambiguous' else root
        if tag not in rid_of:
            k += 1
            rid_of[tag] = 'R%02d' % k
        rid = rid_of[tag]
        amb = entries[cd['key']]['status'] == 'Convention-ambiguous'
        rid_full = rid + ('%s' % 'abcdef'[cd['cls']] if amb else '')
        cd['row'] = rid_full
        rows.setdefault(rid_full, []).append(i)

    # ---------------------------------------------------------------- per-row record, pre-screen
    out_rows = {}
    for rid, idxs in rows.items():
        lead = cands[idxs[0]]
        e = entries[lead['key']]
        c = next(c for c in AC.CASES if c.key == lead['key'])
        Yh = np.asarray(lead['yhat'], complex)
        rec = dict(row_id=rid, members=[cands[i]['key'] for i in idxs], lead=lead['key'], status=e['status'],
                   element=lead['element'], rhn=e['rhn'], susy=e['susy'], tanb=e['tanb'],
                   ratio_class=e['ratio_class'], ratio_range=e['ratio_range'], labels=list(e['labels']),
                   n_free=e['n_free'], low_predictivity=e['low_predictivity'], group=e['group'], paper=e['paper'])
        if e['status'] == 'Convention-ambiguous':
            rec['labels'].append('convention-ambiguous: run and report, never a survivor')
        # heavy states and reference masses
        if e['ratio_class'] == 'fixed':
            hv = np.asarray(lead['heavy'], float)
            o = np.argsort(hv); Yh = Yh[:, o]; hv = hv[o]
            rec['fixed_ratios'] = (hv / hv[0]).tolist()
            rec['heavy_names'] = ['N%d' % (i + 1) for i in range(len(hv))]
            rec['reference_masses'] = (1e10 * hv / hv[0]).tolist()
            tests = [1e10 * hv / hv[0]]
        else:
            names = list(c.meta.get('heavy_names') or (('N_atm', 'N_sol') if Yh.shape[1] == 2 else ('N_atm', 'N_sol', 'N_dec')))
            if c.group == 'G3':
                names = ['N1 (paper)', 'N2 (paper)']
            rec['heavy_names'] = names
            refm = list(c.meta.get('M_bench') or ([1e10, 1e11] if Yh.shape[1] == 2 else [1e10, 1e11, 1e12]))
            rec['reference_masses'] = refm
            if c.group == 'G3':
                hv = np.asarray(lead['heavy'], float)
                tests = [1e10 * hv / hv.min()]
            else:
                import itertools
                tests = [np.array(p, float) for p in itertools.permutations(refm)]
        rec['yhat'] = _c(Yh)
        if c.group == 'G3':
            p = lead['bench']
            c1, c2 = g2_g3._g3_columns(p['a1'], p['a2'], p['th'])
            A, Bc = g2_g3._A, g2_g3._B
            a1, a2, th = np.radians([p['a1'], p['a2'], p['th']])
            cc = np.cos(th) * np.exp(1j * a1); ss = np.sin(th) * np.exp(1j * a2)
            Vm = np.array([[cc, np.conj(ss)], [-ss, np.conj(cc)]])
            X = Vm @ np.diag([p['mu1'] * 1e3, p['mu2'] * 1e3]) @ Vm.T
            rec['g3'] = dict(A=_c(A), B=_c(Bc), X=_c(X), Bmat=_c(lead['el']['B']), conj=bool(lead['el']['conj']),
                             natural_range=[0.1, 10.0])
            rec['ratio_class'] = 'natural-range'
            rec['heavy_names'] = ['N1', 'N2']
            # check: g = 1 reproduces the admitted Yhat (up to heavy re-signing / order)
            Yg, _ = _g3_yhat(rec['g3'], 1.0)
            assert distance(Yg, Yh) <= 1e-3, 'G3 natural-range builder does not reproduce the benchmark'
        if c.key == '2103.16311':
            rec['ratio_range'] = [1e-3, 1e-1]; rec['ratio_central'] = 1e-2
            rec['labels'].append('natural-range M_sol/M_atm in [1e-3, 1e-1], central 1e-2 (Yhat independent of it)')
        # pre-screen
        w = np.linalg.svd(Yh @ Yh.T, compute_uv=False) * 1e-12            # GeV
        verdicts, maxeps = [], []
        for M in tests:
            Y = Yh * 1e-6 @ np.diag(np.sqrt(M)) / V
            v, info = cp.prescreen(Y, M, w)
            verdicts.append(v); maxeps.append(float(info.get('max_eps', 0.0)))
        hh = Yh.conj().T @ Yh
        offdiag = float(np.abs(hh - np.diag(np.diag(hh))).max() / np.abs(np.diag(hh)).max())
        structural_zero = offdiag < 1e-12
        if structural_zero:
            pv = 'zero at tree level'
        elif all(v == verdicts[0] for v in verdicts):
            pv = verdicts[0]
        else:
            pv = 'mixed: ' + ', '.join(sorted(set(verdicts)))
        rec['prescreen'] = pv
        rec['prescreen_detail'] = dict(evaluations=verdicts, max_eps=maxeps, yhat_dag_yhat_offdiag_rel=offdiag,
                                       structural_unitary=bool(structural_zero))
        rec['run'] = rec['status'] == 'Admitted' and pv != 'zero at tree level'
        rec['run_if_ambiguous'] = rec['status'] == 'Convention-ambiguous' and pv != 'zero at tree level'
        out_rows[rid] = rec
        for i in idxs:
            ek = entries[cands[i]['key']]
            ek['row'] = rid; ek['prescreen'] = pv
            ek['merged_with'] = [cands[j]['key'] for j in idxs if j != i]
    # mirror partners on entries
    for a, b, dm in mirrors:
        entries[a]['mirror'].append(b); entries[b]['mirror'].append(a)
    for a, b, dm in near_mirrors:
        entries[a].setdefault('near_mirror', []).append('%s (%.2g)' % (b, dm))
        entries[b].setdefault('near_mirror', []).append('%s (%.2g)' % (a, dm))
    # secondary fits share the branch's row
    for ek in entries.values():
        if ek.get('secondary_of'):
            ek['row'] = entries[ek['secondary_of']]['row'] + ' (secondary fit)'
            ek['prescreen'] = entries[ek['secondary_of']]['prescreen']
    # reproducer-reported pre-screen for non-rows (informational)
    known = {'2401.17810': 'zero at tree level (reproducer; Dirac P23)', '2212.10666': 'zero at tree level (degenerate)',
             '2511.16348-B': 'zero at tree level (reproducer; Dirac P23)', '1812.05620_fit2': 'flavoured only (reproducer)'}
    for key, ek in entries.items():
        if ek['prescreen'] is None:
            for kk, vv in known.items():
                if key.startswith(kk):
                    ek['prescreen'] = vv

    for ek in entries.values():
        for kk in ('bench_params',):
            if ek.get(kk) is not None:
                ek[kk] = {a: float(b) for a, b in ek[kk].items()}
    data = dict(cases=entries, rows=out_rows, gate1=gate1, region=region,
                dedup=dict(same_fit_pairs=same_fit_pairs, structure_blocked=struct_blocked, mirrors=mirrors,
                           near_mirrors=near_mirrors))
    json.dump(data, open(JSON_PATH, 'w'), indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    try:
        pickle.dump({k: {kk: vv for kk, vv in v.items() if kk != 'meta'} for k, v in results.items()},
                    open('/tmp/registrar/results.pkl', 'wb'))
    except Exception:
        pass
    return data


NOTES = """## How the routine reads the plan (registrar's mechanical choices)

1. **Comparison variables.** Angles are compared as theta_ij in degrees whatever form is printed (sin^2, degrees, sin);
   delta circularly in degrees; masses, Sigma, m_bb and mass ratios relatively. Tolerance (b): 0.5 deg; 1%; and 2% for
   squared-mass quantities (Delta m^2 and Delta m^2 ratios), the image of 1% on a mass (the plan names masses, not
   Delta m^2). (c) is mapped into the same variable.
2. **(a), all inputs together (R1).** Only the printed best-fit parameters are varied (alignments fixed by the modular
   forms, residual-symmetry U_l and printed fitted U_l are held fixed): 3^n grid (n <= 6), 2^n corners (7-12),
   bounded optimisation (n > 12, 2111.05674). Box points that change the mass ordering are excluded (the PDG labels
   change meaning there), as G4 did.
3. **Not tested:** observables identical to an input (m_ee = m_b in 2211.00654, 2304.05958, 2312.09010), splittings
   used to fix an unprinted scale (1812.05620's Delta m^2_31 and m3), m1 = 0 of 2RHN models, Majorana phases and chi^2
   (R2; recorded in `registry.json`).
4. **CP-conjugate exclusion (CONVENTIONS "the paper's delta itself, not its CP conjugate").** When two passing
   elements give exactly CP-conjugate Yhat, the one farther from the quoted delta is excluded. Used once: 2607.07865 I9.
5. **R5 benchmark.** When the passing element meets some observable only through (a), the benchmark is the box point
   minimising the largest deviation / max((c), (b)) (seeded differential evolution, then Nelder-Mead and Powell).
   Cases: 2211.00654 CSD(1-sqrt6) SK, 2312.09010 natural, 1906.02208, 2107.04042 IO, 2607.07865 N14, I1-I3, I5-I7,
   I10, I12-I14 (`bench_params` in registry.json). For G8b these differ from the reproducer's `BENCH` by at most a
   few 1e-3 in each input; Yhat distances 0.2-3.4 x tolerance.
6. **A7** is evaluated only for an observable that fails under every element and only through a relation that is
   model independent and uses the paper's own printed numbers over their rounding: G8b IO m_ee (Eq. 4.14 with the
   paper's s12, s13, m1, m2, beta; 13 cases below the IO bound, I12 at 16.15-16.32 against 16.8) and 1812.05620 m_ee
   (|s12^2 c13^2 m2 +- s13^2 m3| = 1.48 or 3.73 meV against 2.587, for either sign reading of the printed
   alpha23 = 180 deg).
7. **Several printed fits (R4).** Run as separate entries; the branch's row is the designated fit if admitted, else
   the lowest-chi^2 admitted one; other admitted fits are "secondary fit" (not rows). 2211.00654 CSD(1-sqrt6) is
   flagged (its better no-SK fit fails on Delta m^2_21, 6.5% against 2%, as printed: R3).
8. **2312.09010 unrestricted fit:** M_e is not encoded; only the U_l-independent splittings were tested. They fail
   under every element (7.5% and 7.7% against 2%), which settles the verdict whatever U_l is.

## Disagreements with the reproducers (uniform routine against the reproducer's verdict as ruled)

- **2111.05674 IH: Not reproducible** (reproducer: Admitted; ruled acceptable under R5). At the printed point m_ee is
  46.79 meV against 47.5 (1.49%); the true input-box spread of m_ee is (a) = 0.57% (differential evolution over all
  16 inputs), (c) = 0.11%, so the tolerance is 1% (b). The reproducer admitted it because one point inside the input
  box reproduces every observable within (b) (best: 0.93 x tolerance). That is an existential reading of R5 ("any
  point of the box is the paper's best fit"). Applied uniformly it would also admit 1910.03460 B (best box point
  0.69 x tolerance), which R1 states fails, and for 2111.05674 IH the U_l* element also reaches 0.94 (so it would
  then need a class check). The uniform test is therefore made at the printed point, as R1 does. G11 has no row.
- **2607.07865 I10: Convention-ambiguous** (reproducer: unique). Under R2 the Majorana phase beta no longer decides.
  At the printed point I10 is badly conditioned (theta12 = 20.0 deg against 33.7 deg; delta 52-70 deg off), and two
  elements, P123 no conj U_l* and P132 conj U_l* (a mu<->tau-plus-conjugation pair, theta23 = 45 deg), pass only
  through (a) (theta12: 21 deg, delta: 84 deg). Their Yhat classes differ, so both are rows (R59a, R59b), run and
  reported, never survivors. For information: only P132 conj U_l* (the reproducer's element) can reproduce every
  observable at a point of the box (0.01 x tolerance against 7.3 for the other).
- **2607.07865 I9: Admitted, but only through item 4** (the exact CP conjugate, P213 no conj U_l*, also passes
  through (a): delta spread 117 deg over the box). The reproducer's uniqueness came from beta.
- Not verdict changes, but different from the reproducers' notes: with the corrected `same_fit` and structure first
  (R9), no two admitted cases merge. 2304.05958 and 2312.09010 natural share a structure but are 1.75 x tolerance
  apart (G1 had 0.9 with the old floors), so they are separate rows, and no class mixes GUT-scale and low-scale
  members. 2312.09010 natural and 2607.07865 N8 have the same Yhat (0.34) but different structures: separate rows,
  noted. G1's "alpha" and "beta" classes no longer exist as merges (different structures).

Every other case agrees with its reproducer as amended by the rulings: G1 7 rows, G2 3 (zero at tree level), G3 1,
G4 2 (zero), G5 1 (S4_A), G6 0 (cusps), G7 14, G8a 21, G8b 13 + 1 convention-ambiguous, G9 1 (+ Model B pending),
G10 0, G11 0. The passing element is the reproducer's in every admitted case (A5 I-IX: gate-1 table above).

## P3: G2 region validation with the published NuFIT tables

Tables: NuFIT 4.0 (arXiv:1811.05487, Table 1) and NuFIT 6.0 (arXiv:2410.05380, Table 1), both with and without
SK-atm; files and SHA-256 in `papers/MANIFEST.md` (`papers/nufit/`). Neither paper says which variant it used, so
both are shown. Scan: the TM1 parametrisation of `g2_g3` (theta_R, alpha_1, alpha_2, Delta m^2_21, Delta m^2_3l) with
the sum-rule root found for each ordering, every point rebuilt as a matrix, accepted inside the 3 sigma box (with
and without the delta range), extremes refined by constrained minimisation. Scratch: `/tmp/registrar/s/region.py`.

| Quantity (eV) | Paper | NuFIT 4.0 no SK | NuFIT 4.0 SK | NuFIT 6.0 IC19 no SK | NuFIT 6.0 IC24 SK |
|---|---|---|---|---|---|
| 1908.02770 Eq. (53), NO min m_lightest | ~0.025 | 0.0237 | 0.0240 | | |
| NO min m_ee | ~0.021 | 0.0202 | 0.0203 | | |
| IO min m_lightest | ~0.026 | 0.0264 | 0.0272 | | |
| IO min m_ee | ~0.029 | 0.0277 | 0.0278 | | |
| 2511.16348 C, Fig. 3, NO min m_lightest | ~0.025 (read) | | | 0.0246 | 0.0245 |
| NO min m_ee | ~0.021 (read) | | | 0.0207 | 0.0206 |
| IO min m_lightest | ~0.031 (read) | | | 0.0312 | 0.0330 |
| IO min m_ee | ~0.030 (read) | | | 0.0289 | 0.0293 |
| Fig. 4: IO above 0.112; part of NO below | as stated | | | IO min Sigma 0.147; NO min 0.106 | 0.151; 0.106 |

(The delta range changes none of these by more than 0.2%.) Figure values were read off the rendered Fig. 3 with
+-0.03 in log10 (about 7%).
- **2511.16348 Model C: reproduced** within the reading precision with either NuFIT 6.0 variant. Admitted
  (region-validated).
- **1908.02770: provisional.** With the published tables the rebuild sits 3.6-5.2% below the paper's NO values and
  1.4-4.8% from its IO values; the printed "approx. 0.025" carries a rounding of 2%. The deviations are as large as
  with the ranges typed from memory, so the table source was not the cause. Most are on the side expected when the
  paper's minima come from random sampling (the paper's minima are higher), but no rule fixes a tolerance for
  region end points. Kept as Admitted (region-validated, provisional); it is zero at tree level, so no run depends
  on it.

## R7: 2511.16348 Model B (still pending)

A first scan of Eq. (41) against NuFIT 6.0 (constrained minimisation from random starts, scratch
`/tmp/registrar/s/modelB2.py`) gives NO min m_lightest 0.0048 eV and min m_ee 0.0051 eV, close to Fig. 3 (about 0.005
and 0.0054). But it also finds a quasi-degenerate NO branch (m_lightest up to 0.27-0.80 eV, near b2 = 0) that Fig. 3
does not show, and the search found no IO point, whereas Fig. 3 shows an IO curve (m_lightest about 0.015-0.033 eV).
The region is therefore not validated; the case stays pending (zero at tree level either way).

## Open questions

1. **Existential reading of R5.** Should admission be tested at the printed point (as here, and as R1 implies for
   1910.03460 B) or at the best point of the input box (which the 2111.05674 IH ruling implies)? The two readings
   differ for 2111.05674 IH, 1910.03460 B and 2607.07865 I10. A ruling (or amendment) is needed; the registry
   follows the printed-point reading.
2. **Region end-point tolerance** (1908.02770, and Model B when done): no rule exists. Proposed: the paper's own
   rounding, or the figure-reading precision, plus 1%.
3. **I10's two rows** are mirror images that will give opposite-sign flavour effects; they are run and reported as
   convention-ambiguous. Confirm.
4. **2304.05958 / 2312.09010 natural** are one structure with fits 1.75 x tolerance apart: two grouped rows. If a
   later re-fit merges them, the plan is silent on a mixed GUT-scale / low-scale class (R9).
5. **Model B (R7)** needs a finished region scan (IO not found; an extra quasi-degenerate NO branch).
6. Squared-mass tolerance of 2% (item 1) is a registrar reading; with 1% no verdict changes (every passing
   splitting is within 1% or passes through (a)).
"""




# ======================================================================================================================
# REGISTRY.md
# ======================================================================================================================
def _fmt_labels(e):
    out = []
    for l in e['labels']:
        out.append(l)
    if e.get('mirror'):
        out.append('mirror pair: ' + ', '.join(e['mirror']))
    if e.get('merged_with'):
        out.append('merged with: ' + ', '.join(e['merged_with']))
    return '; '.join(out)


def write_md(data, extra_sections=''):
    cases, rows = data['cases'], data['rows']
    order = ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'G9', 'G10', 'G11', 'census']
    L = []
    L.append('# Atlas registry (admission, de-duplication, pre-screen)\n')
    L.append('Written by the admissions registrar, 22 December 2026, with `pipeline/atlas/admission.py` (one uniform routine: '
             'PLAN Section 2 with A5-A7, readings R1-R13 of `referee/reproducer_rulings.md`), `admission_cases.py` (the '
             'cases, from the group modules\' transcriptions) and `registry.py` (`python3 -m atlas.registry --build` from '
             '`pipeline/`). Machine-readable copy: `models/registry.json`; rows for the leptogenesis stage: '
             '`atlas.registry.ROWS`. No leptogenesis was run and no gate leptogenesis number was read.\n')
    L.append('*Results seen when written:* the reproducers\' admission results, the rulings, gates 1-3 as summarised in PLAN '
             'amendments A1-A7; no leptogenesis result of any atlas model.\n')
    L.append('## Case table\n')
    L.append('Status: Admitted / Convention-ambiguous / Not reproducible / Out of scope / Census only (Pending: R7, not '
             'yet validated). Element: the passing element of the pre-listed set (P = charged-lepton permutation applied '
             'after U_l^dagger; conj = overall conjugation after the rotation; U_l* = the A5 element). Ratio: heavy-mass '
             'ratio class (PLAN Section 4). LP: low predictivity (>= 5 free real parameters, R11). Row: atlas row after '
             'de-duplication.\n')
    L.append('| # | Group | Paper | Case | Status | Element (passing) | RHN | Ratio | LP | Pre-screen | Labels | Row |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
    i = 0
    for g in order:
        for k, e in cases.items():
            if e['group'] != g:
                continue
            i += 1
            st = e['status']
            if st == 'Not reproducible' and e.get('reason'):
                st += ' (%s)' % e['reason'].replace('|', '/')
            elif st == 'Out of scope':
                st += ' (%s)' % e['reason']
            elif st not in ('Admitted',):
                st += (' (%s)' % e['reason']) if e.get('reason') else ''
            rr = e['ratio_class'] + ((' %s' % list(e['ratio_range'])) if e.get('ratio_range') else '')
            el = e['element'] or ''
            if e['status'] == 'Convention-ambiguous':
                el = ' / '.join(' + '.join(c) for c in e['classes'])
            elif e.get('passing') and len(e['passing']) > 1:
                el = ' + '.join(e['passing']) + ' (one Yhat class)'
            if e.get('excluded_cp_conjugate'):
                el += '; excluded as CP conjugate: ' + ', '.join(e['excluded_cp_conjugate'])
            L.append('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                i, e['group'], e['paper'], e['case'], st, el, e['rhn'], rr, 'yes' if e['low_predictivity'] else 'no',
                e.get('prescreen') or '', _fmt_labels(e).replace('|', '/'), e.get('row') or ''))
    L.append('')
    # counts
    from collections import Counter
    cs = Counter(e['status'] for e in cases.values())
    L.append('## Counts\n')
    L.append('**Cases** (%d entries; the census\'s 81 cases with separately printed fits and branches listed '
             'individually): ' % len(cases) + ', '.join('%s %d' % kv for kv in sorted(cs.items())) + '.\n')
    rs = Counter(r['status'] for r in rows.values())
    L.append('**Rows** (%d after de-duplication): ' % len(rows) + ', '.join('%s %d' % kv for kv in sorted(rs.items())) + '.')
    pz = Counter((r['status'], r['prescreen']) for r in rows.values())
    L.append('By pre-screen: ' + ', '.join('%s / %s: %d' % (a, b, n) for (a, b), n in sorted(pz.items())) + '.')
    nrun = sum(r['run'] for r in rows.values())
    namb = sum(r.get('run_if_ambiguous', False) for r in rows.values())
    L.append('**Rows to run** (Admitted, not zero at tree level): **%d**; plus %d convention-ambiguous rows that PLAN '
             'Section 2 says are run and reported but never counted as survivors.\n' % (nrun, namb))
    bg = Counter(r['group'] for r in rows.values())
    bgr = Counter(r['group'] for r in rows.values() if r['run'])
    L.append('| Group | Rows | Rows to run |')
    L.append('|---|---|---|')
    for g in order:
        if bg.get(g):
            L.append('| %s | %d | %d |' % (g, bg[g], bgr.get(g, 0)))
    L.append('')
    # rows table
    L.append('## Rows\n')
    L.append('| Row | Members | Status | RHN | Ratio | SUSY (tan beta) | Pre-screen | Run |')
    L.append('|---|---|---|---|---|---|---|---|')
    for rid, r in rows.items():
        L.append('| %s | %s | %s | %d | %s | %s | %s | %s |' % (
            rid, ', '.join(r['members']), r['status'], r['rhn'], r['ratio_class'] +
            (' %s' % r['ratio_range'] if r.get('ratio_range') else ''), ('yes (%s)' % r['tanb']) if r['susy'] else 'no',
            r['prescreen'], 'yes' if r['run'] else ('if ambiguous' if r.get('run_if_ambiguous') else 'no')))
    L.append('')
    d = data['dedup']
    L.append('## De-duplication (P2, R9)\n')
    L.append('Corrected `dedup.same_fit` (per-family floors), structure compared first; all pairs of admitted and '
             'convention-ambiguous Yhat classes (benchmark Yhat). Earlier class assignments discarded.\n')
    L.append('- Merged (same structure and same fit): ' + ('; '.join('%s = %s (%.2f)' % x for x in d['same_fit_pairs']) or 'none') + '.')
    L.append('- Same fit but different structure (never merged, R9): ' + ('; '.join('%s ~ %s (%.2f)' % tuple(x) for x in d['structure_blocked']) or 'none') + '.')
    L.append('- Mirror pairs (mu<->tau swap plus CP conjugation within the 1%% tolerance; listed, never merged): '
             + '; '.join('%s / %s (%.2f)' % tuple(x) for x in d['mirrors']) + '.')
    L.append('- Near-mirror (1-5x the tolerance; for information): ' + '; '.join('%s / %s (%.1f)' % tuple(x) for x in d['near_mirrors']) + '.')
    L.append('')
    L.append('## Gate-1 check (A5 cases I-IX under A5)\n')
    L.append('| Case | Unique | Same element as gate 1 | Element | Smallest worst dev/tol of a new (U_l*) element |')
    L.append('|---|---|---|---|---|')
    for k, v in data['gate1'].items():
        L.append('| %s | %s | %s | %s | %.0f |' % (k, v['unique'], v['same_element'], v['element'], v['min_new_element_worst']))
    L.append('')
    L.append(extra_sections)
    open(MD_PATH, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    import sys
    if '--build' in sys.argv:
        build()
    if '--build' in sys.argv or '--md' in sys.argv:
        write_md(json.load(open(JSON_PATH)), NOTES)
