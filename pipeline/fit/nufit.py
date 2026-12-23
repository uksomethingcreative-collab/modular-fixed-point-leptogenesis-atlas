"""NuFIT 7.0 one-dimensional Delta chi^2 profiles (PLAN Section 3 with amendment A8).

Files: papers/nufit/v70/v70.release-TByes-{NO,IO}.txt.xz (with tabulated SK atmospheric data, the plan's default).
The 1D sections at the end of each file are used:
  T13  sin^2 theta13;  T23  sin^2 theta23;  DCP  delta/deg;  DMS  log10(Delta m^2_21/eV^2);
  DMA  Delta m^2_31 (NO) or Delta m^2_32 (IO), in 1e-3 eV^2.
Every profile is Delta chi^2 against the global minimum (NO), so the IO profiles all sit above zero by the NO-IO offset.
chi^2 (PLAN Section 3): the sum of the five profiles for the point's ordering; for IO the offset is removed from each
profile and added once. Interpolation: monotone cubic (PCHIP) in each variable; outside a table's range the edge value
plus a steep quadratic wall (the tables extend far beyond any 3 sigma range, so this never decides a cut).
"""
import lzma
import os
import numpy as np
from scipy.interpolate import PchipInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(REPO, 'papers', 'nufit', 'v70')
FILES = {o: os.path.join(DIR, 'v70.release-TByes-%s.txt.xz' % o) for o in ('NO', 'IO')}
KEYS7 = ('T13', 'T23', 'DCP', 'DMS', 'DMA')          # NuFIT 7.0 profiles (A8)
KEYS = KEYS7 + ('T12',)                              # + NuFIT 6.0 sin^2 theta12 profile (A9)
FILES60 = {o: os.path.join(REPO, 'papers', 'nufit', 'v60', 'v60.release-TByes-%s.txt.xz' % o) for o in ('NO', 'IO')}
JUNO_PRIMARY = (0.3092, 0.0087)          # 59-day published (PLAN Section 3)
JUNO_SECONDARY = (0.3036, 0.0064)        # 207-day preliminary


def _read(path):
    prof, sec = {}, None
    with lzma.open(path, 'rt') as f:
        for line in f:
            if line.startswith('#'):
                parts = line[1:].split()
                name = parts[0] if parts else ''
                sec = name if (len(parts) > 1 and parts[1] == 'projection:' and '/' not in name) else None
                if sec:
                    prof[sec] = []
                continue
            if sec and line.strip():
                prof[sec].append([float(x) for x in line.split()])
    return {k: np.array(v) for k, v in prof.items()}


class Profile:
    def __init__(self, x, y):
        o = np.argsort(x)
        self.x, self.y = x[o], y[o]
        self.f = PchipInterpolator(self.x, self.y, extrapolate=False)

    def __call__(self, v):
        lo, hi = self.x[0], self.x[-1]
        if v < lo:
            return float(self.y[0] + 1e6 * (lo - v) ** 2 + 1e3)
        if v > hi:
            return float(self.y[-1] + 1e6 * (v - hi) ** 2 + 1e3)
        return float(self.f(v))


class NuFIT:
    def __init__(self):
        raw = {o: _read(p) for o, p in FILES.items()}
        self.raw = raw
        self.prof = {o: {k: Profile(raw[o][k][:, 0], raw[o][k][:, 1]) for k in KEYS7} for o in raw}
        mins = [float(raw['IO'][k][:, 1].min()) for k in KEYS7 + ('T12',)]
        if max(mins) - min(mins) > 1e-4:
            raise ValueError('IO profile minima differ: %s' % mins)
        self.offset = float(np.mean(mins))                        # Delta chi^2 (IO - NO)
        self.offset_by_order = {'NO': 0.0, 'IO': self.offset}
        # A9: NuFIT 6.0 (pre-JUNO) sin^2 theta12 profile, minus its own minimum (the 6.0 IO profile carries the 6.0
        # IO-NO offset, 6.075); the ordering offset enters once, from 7.0.
        self.raw60 = {o: _read(p) for o, p in FILES60.items()}
        self.t12_60_min = {o: float(self.raw60[o]['T12'][:, 1].min()) for o in self.raw60}
        for o in raw:
            a = self.raw60[o]['T12']
            self.prof[o]['T12'] = Profile(a[:, 0], a[:, 1] - self.t12_60_min[o])
        self.ranges = {o: {k: self._range(o, k) for k in KEYS7} for o in raw}
        self.ranges70_t12 = {o: self._range(o, 'T12') for o in raw}         # NuFIT 7.0 theta12 (with JUNO): info only
        for o in raw:
            self.ranges[o]['T12'] = self._range_arr(self.raw60[o]['T12'])

    @staticmethod
    def vars_from_obs(o):
        """Observable dict (admission.observables, meV units) -> NuFIT variables."""
        s13 = np.sin(np.radians(o['t13'])) ** 2
        s23 = np.sin(np.radians(o['t23'])) ** 2
        d = ((o['d'] + 180.0) % 360.0) - 180.0                     # tables use (-180, 180]
        dms = np.log10(o['dm21'] * 1e-6) if o['dm21'] > 0 else -99.0
        dma = (o['dm31'] if o['order'] == 'NO' else o['dm32']) * 1e-3
        s12 = np.sin(np.radians(o['t12'])) ** 2
        return dict(T13=s13, T23=s23, DCP=d, DMS=dms, DMA=dma, T12=s12)

    def chi2_vars(self, v, order):
        off = self.offset_by_order[order]
        terms = {k: self.prof[order][k](v[k]) - off for k in KEYS7}
        terms['T12'] = self.prof[order]['T12'](v['T12'])
        return sum(terms.values()) + off, terms

    def chi2(self, o):
        return self.chi2_vars(self.vars_from_obs(o), o['order'])[0]

    def _range(self, order, k):
        """3 sigma range: Delta chi^2 <= 9 relative to this ordering's own minimum (as NuFIT's Table 2)."""
        return self._range_arr(self.raw[order][k])

    def _range_arr(self, a):
        x, y = a[:, 0], a[:, 1]
        y = y - y.min()
        p = Profile(x, y)
        xs = np.linspace(x.min(), x.max(), 200001)
        ys = p.f(xs)
        ok = xs[ys <= 9.0]
        # contiguous? record all pieces
        idx = np.where(ys <= 9.0)[0]
        pieces = []
        start = idx[0]
        for a, b in zip(idx[:-1], idx[1:]):
            if b != a + 1:
                pieces.append((float(xs[start]), float(xs[a]))); start = b
        pieces.append((float(xs[start]), float(xs[idx[-1]])))
        return dict(lo=float(ok.min()), hi=float(ok.max()), pieces=pieces)

    def in_range(self, v, order):
        """Each of the five observables inside its 3 sigma range (all pieces; DCP circular)."""
        out = {}
        for k in KEYS:
            x = v[k]
            out[k] = any(lo - 1e-12 <= x <= hi + 1e-12 for lo, hi in self.ranges[order][k]['pieces'])
        return out
