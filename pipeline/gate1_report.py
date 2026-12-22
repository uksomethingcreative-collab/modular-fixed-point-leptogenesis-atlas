"""Summarise gate-1 results (gate1/*.json) against the frozen rule and write gate1/REPORT.md.

Point rule: same sign and |log10|eta|| within 0.1 at every stored point (stored NaNs recorded, not counted).
Derived rule: the minimum lighter heavy mass with eta_B >= 6.1e-10 on each SM grid, each MSSM M1min, and each
T_RH,min must agree to 0.1 in log10.
"""
import glob, json, os
import numpy as np

OBS = 6.1e-10


def load(d='gate1'):
    return {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(os.path.join(d, '*.json')))}


def sm_min_mass(pts, key):
    """Minimum lighter heavy mass over grid points with eta >= OBS (A5's a5_scan.py rule)."""
    ok = [min(10 ** p['lM'], p['x'] * 10 ** p['lM']) for p in pts if np.isfinite(p[key]) and p[key] >= OBS]
    return min(ok) if ok else None


def summarise(R):
    rows, derived = [], []
    for jid, r in R.items():
        pts = r['points']
        counted = [p for p in pts if p['ok'] is not None]
        nan_ref = [p for p in pts if p['ok'] is None]
        fails = [p for p in counted if not p['ok']]
        dl = [abs(np.log10(abs(p['new'])) - np.log10(abs(p['ref']))) for p in counted
              if np.isfinite(p['new']) and p['new'] != 0 and p['ref'] != 0]
        rows.append(dict(job=jid, n=len(pts), counted=len(counted), nan_ref=len(nan_ref),
                         nan_ref_new_nan=sum(1 for p in nan_ref if not np.isfinite(p['new'])),
                         fails=len(fails), max_dlog=max(dl) if dl else None, seconds=r['seconds']))
        if jid.startswith('sm_'):
            a, b = sm_min_mass(pts, 'ref'), sm_min_mass(pts, 'new')
            derived.append(dict(job=jid, what='min lighter mass (GeV)', ref=a, new=b,
                                ok=(a is None and b is None) or (a and b and abs(np.log10(b / a)) <= 0.1)))
        if jid.startswith('mssm_'):
            z = [p for p in pts if p['init'] == 0]
            last = z[-1]
            derived.append(dict(job=jid, what='M1min point eta (last bisection step)', ref=last['ref'],
                                new=last['new'], ok=bool(last['ok'])))
        if jid.startswith('trh_'):
            good = [p for p in pts if np.isfinite(p['new'])]
            best = min(good, key=lambda p: p['T']) if good else None
            if best:
                derived.append(dict(job=jid, what='eta at T_RH,min (target 6.12e-10)', ref=best['ref'],
                                    new=best['new'], ok=bool(best['ok'])))
    return rows, derived
