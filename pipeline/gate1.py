"""Validation gate 1 (docs/PLAN.md Section 8): the atlas pipeline must reproduce the stored A5 outputs.

References: a5-modular-leptogenesis at commit 1221b18 (path given by A5_DIR), files
  data/a5_scan_2DME.json, data/a5_extra_scan_dme0.json   (SM, ULYSSES 2DME grids)
  susy_dme/scan_I.json, susy_dme/scan_V.json             (MSSM bisection histories)
  susy_dme/trh_0.json, susy_dme/trh_1.json               (reheating-temperature solves)
Every stored point is recomputed through pipeline/atlas (model -> convention -> Yukawa -> solver) with A5's
settings. Results are written per job to OUT_DIR as JSON, so an interrupted run resumes.
"""
import json, os, time
import numpy as np
from atlas.a5 import MODELS
from atlas.run import eta_sm, eta_mssm

A5_FILES = {'sm_main': 'data/a5_scan_2DME.json', 'sm_extra': 'data/a5_extra_scan_dme0.json',
            'mssm_I': 'susy_dme/scan_I.json', 'mssm_V': 'susy_dme/scan_V.json',
            'trh_0': 'susy_dme/trh_0.json', 'trh_1': 'susy_dme/trh_1.json'}
SM_INIT = {'sm_main': None, 'sm_extra': 0}     # main scan: ULYSSES default; extra scan: explicit 0
TRH_OBS = 6.12e-10
_conv = {}


def conv(K):
    if K not in _conv:
        _conv[K] = MODELS[K].basis()
    return _conv[K]


def yuk_lighter(K, x, Ml):
    """As A5's check/dme_check/pts.hM: Ml is the lighter mass, x = M_sol/M_atm."""
    Ma, Ms = (Ml, x * Ml) if x >= 1 else (Ml / x, Ml)
    return MODELS[K].yukawa(conv(K), Ma, Ms)


def jobs(a5_dir):
    """List of (job_id, points); a point is a dict with the inputs, the reference value and how to compute it."""
    out = []
    for f in ('sm_main', 'sm_extra'):
        d = json.load(open(os.path.join(a5_dir, A5_FILES[f])))
        for K, G in d['grid'].items():
            pts = []
            for ix, x in enumerate(d['xs']):
                for il, l in enumerate(d['lM']):
                    pts.append(dict(kind='sm', file=f, K=K, x=x, lM=l, ref=G[ix][il]))
            out.append(('%s_%s' % (f, K), pts))
    for f in ('mssm_I', 'mssm_V'):
        d = json.load(open(os.path.join(a5_dir, A5_FILES[f])))
        for key, rec in d.items():
            K, x, tb = rec['K'], rec['x'], rec['tanb']
            pts = [dict(kind='mssm', file=f, K=K, x=x, tanb=tb, M=M, init=0, ref=e) for M, e in rec['hist']]
            if rec.get('M1min') and rec.get('eta_thermal') is not None:
                pts.append(dict(kind='mssm', file=f, K=K, x=x, tanb=tb, M=rec['M1min'], init=1, ref=rec['eta_thermal']))
            out.append(('%s_%s' % (f, key.replace('|', '_')), pts))
    for f in ('trh_0', 'trh_1'):
        d = json.load(open(os.path.join(a5_dir, A5_FILES[f])))
        for K, rec in d.items():
            pts = [dict(kind='trh', file=f, K=K, x=rec['x'], M=M1, z=z, T=T, ref=TRH_OBS)
                   for M1, z, T in rec['rows'] if z]
            out.append(('%s_%s' % (f, K), pts))
    return out


def compute(p):
    if p['kind'] == 'sm':
        Ma = 10 ** p['lM']; Ms = p['x'] * Ma
        h, M = MODELS[p['K']].yukawa(conv(p['K']), Ma, Ms)
        return eta_sm(h, M, '2DME', SM_INIT[p['file']])
    if p['kind'] == 'mssm':
        h, M = yuk_lighter(p['K'], p['x'], p['M'])
        return eta_mssm(h, M, init=p['init'], tanb=p['tanb'])
    if p['kind'] == 'trh':
        h, M = yuk_lighter(p['K'], p['x'], p['M'])
        return eta_mssm(h, M, init=0, tanb=10.0, zmin=p['z'])
    raise ValueError(p['kind'])


def agree(ref, new, tol=0.1):
    """Frozen gate rule at a point: same sign and |log10|eta|| within tol. NaN references are recorded, not counted."""
    if ref is None or new is None or not np.isfinite(ref):
        return None
    if not np.isfinite(new) or ref == 0 or new == 0:
        return False
    return bool(np.sign(ref) == np.sign(new) and abs(np.log10(abs(new)) - np.log10(abs(ref))) <= tol)


def run_job(job_id, pts, out_dir):
    path = os.path.join(out_dir, job_id + '.json')
    if os.path.exists(path):
        return json.load(open(path))
    t0 = time.time(); res = []
    for p in pts:
        t = time.time()
        try:
            new = compute(p)
        except Exception as ex:   # recorded, as A5's scans recorded solver exceptions as NaN
            new = float('nan'); p = dict(p, error=repr(ex))
        res.append(dict(p, new=new, sec=time.time() - t, ok=agree(p['ref'], new)))
    rec = dict(job=job_id, n=len(res), seconds=time.time() - t0, points=res)
    tmp = path + '.tmp'; json.dump(rec, open(tmp, 'w'), default=float); os.replace(tmp, path)
    return rec
