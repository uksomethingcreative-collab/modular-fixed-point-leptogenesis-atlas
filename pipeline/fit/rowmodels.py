"""Light-neutrino fit models for every atlas row (PLAN Section 3, as amended by A8).

For a row, `RowModel` maps the model's own light-neutrino fit parameters (the printed best-fit inputs of its lead case,
`admission_cases.Case.inputs`) to the light mass matrix m (meV) in the charged-lepton mass basis, under the row's
admitted convention element (admission.apply: rotate, then conjugate). Heavy-mass ratios that are free do not enter.

Special cases:
  * G2 region rows (1908.02770, 2511.16348-C): the TM1 parametrisation of atlas.g2_g3 (theta_R, alpha_1, alpha_2,
    Delta m^2_21 [1e-5 eV^2], Delta m^2_31 [1e-3 eV^2]), normal ordering, element P = 1, no conjugation, U_l = 1 (as the
    registry's representative point). Start: the registry's representative point.
  * 1812.05620: the admission builder fixes the overall scale from the paper's Delta m^2_31 (Table VIII); here the scale
    is a fit parameter `scale` (multiplying m), started at 1 (the paper's point).
"""
import os
import sys
import json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
REPO = os.path.dirname(PIPE)
if PIPE not in sys.path:
    sys.path.insert(0, PIPE)

from atlas import admission_cases as AC                    # noqa: E402
from atlas.admission import elements, el_name, apply, observables   # noqa: E402
from atlas import g2_g3                                    # noqa: E402
from atlas.conventions import takagi                       # noqa: E402

REG = json.load(open(os.path.join(REPO, 'models', 'registry.json')))
CASES = {c.key: c for c in AC.CASES}
PAPER_FIT = {'R04', 'R07', 'R08'}          # 'paper-fit' rows (PLAN Section 2): no refit, quoted predictions


def _uc(x):
    return np.array(x[0]) + 1j * np.array(x[1])


class RowModel:
    def __init__(self, rid):
        self.rid = rid
        self.row = REG['rows'][rid]
        self.lead = self.row['lead']
        self.case = CASES[self.lead]
        self.kind = 'case'
        if self.lead in ('1908.02770', '2511.16348-C'):
            self.kind = 'tm1'
            par = g2_g3.G2[self.lead].par
            self.names = ['th', 'a1', 'a2', 'd21', 'd31']
            self.p0 = dict(th=par[0], a1=par[1], a2=par[2], d21=par[3] * 1e5, d31=par[4] * 1e3)
            self.element_name = 'P123, no conj (TM1 parametrisation of g2_g3, U_l = 1)'
            return
        els = [e for e in elements(self.case) if el_name(e) == self.row['element']]
        if len(els) != 1:
            raise ValueError('%s: element %r not found' % (rid, self.row['element']))
        self.el = els[0]
        self.element_name = self.row['element']
        self.names = list(self.case.inputs)
        bp = REG['cases'][self.lead]['bench_params']
        self.p0 = {k: float(bp[k]) for k in self.names}
        if rid == 'R59b':
            # registry.json stores only the first class's R5 benchmark; the second class's (P132, conj, U_l*) is
            # recomputed with the registrar's own deterministic routine and reproduces the stored R59b Yhat exactly.
            from atlas.admission import _r5_benchmark
            qs = [q for q in self.case.quoted if q.kind != 'record'
                  and q.name not in {d['obs'] for d in REG['cases'][self.lead]['dropped']}]
            p, _ = _r5_benchmark(self.case, self.el, qs)
            self.p0 = {k: float(p[k]) for k in self.names}
        self.fixed = dict(self.case.fixed_inputs)
        if self.lead.startswith('1812.05620'):
            # The builder normalises m_nu to the paper's Delta m^2_31, so the overall size of (y, y1, y2, y3) is an exact
            # flat direction (checked: chi^2 unchanged under y_i -> lambda y_i). y is held at the paper's -1.28 to remove
            # it; the overall scale is a fit parameter instead (4 free: y1, y2, y3, scale).
            self.fixed['y'] = self.p0.pop('y')
            self.names = [k for k in self.names if k != 'y'] + ['scale']
            self.p0['scale'] = 1.0

    # ------------------------------------------------------------------------------------------------------------
    def build(self, p):
        """(Yhat 3 x n in sqrt(meV), charged-lepton mass basis, admitted element; heavy (relative) or None)."""
        if self.kind == 'tm1':
            roots = solve_m1_fast(p['th'], p['a1'], p['a2'], p['d21'] * 1e-5, p['d31'] * 1e-3)
            if len(roots) != 1:
                raise ValueError('TM1 sum rule: %d roots' % len(roots))
            MR, _ = g2_g3.MR_from_TM1(p['th'], p['a1'], p['a2'], roots[0])
            W, d = takagi(MR)
            Yraw = g2_g3.P23 @ W.conj() @ np.diag(1 / np.sqrt(d))        # sqrt(eV); m = -Yraw Yraw^T
            return 1j * Yraw * np.sqrt(1e3), d
        q = dict(self.fixed)
        q.update({k: p[k] for k in self.case.inputs if k in p})
        Yh, heavy = self.case.build(q, self.el['transpose'])
        Yh = apply(self.el, np.asarray(Yh, complex))
        if 'scale' in p:
            Yh = Yh * np.sqrt(p['scale'])
        return Yh, heavy

    def mass_matrix(self, p):
        Yh, _ = self.build(p)
        return Yh @ Yh.T

    def obs(self, p):
        Yh, heavy = self.build(p)
        return observables(Yh @ Yh.T, heavy)

    def registry_check(self):
        """Max |m(p0) - m(registry Yhat)| / max|m|: the start point must be the registry's benchmark."""
        Yr = _uc(self.row['yhat'])
        mr = Yr @ Yr.T
        m = self.mass_matrix(self.p0)
        return float(np.abs(m - mr).max() / np.abs(mr).max())


_XS = np.logspace(-4.5, 0.5, 600)


def _g_tm1(x, th, a1, a2, d21, d31):
    """g2_g3.solve_m1's function 1/x - |2 B01 - B11| (vectorised over x), B = _block(th, a1, a2, m2, m3)."""
    t, b1, b2 = np.radians([th, a1, a2]); c, s = np.cos(t), np.sin(t)
    m2, m3 = np.sqrt(x * x + d21), np.sqrt(x * x + d31)
    # Vb = [[c e^{i a1}, s e^{-i a2}], [-s e^{i a2}, c e^{-i a1}]];  B = Vb* diag(1/m2, 1/m3) Vb*^T
    v00, v01 = c * np.exp(-1j * b1), s * np.exp(1j * b2)
    v10, v11 = -s * np.exp(-1j * b2), c * np.exp(1j * b1)
    B01 = v00 * v10 / m2 + v01 * v11 / m3
    B11 = v10 * v10 / m2 + v11 * v11 / m3
    return 1 / x - np.abs(2 * B01 - B11)


def solve_m1_fast(th, a1, a2, d21, d31):
    """Same roots as atlas.g2_g3.solve_m1 (same 600-point grid and brentq), with the grid evaluated in one go."""
    from scipy.optimize import brentq
    gv = _g_tm1(_XS, th, a1, a2, d21, d31)
    out = []
    for i in np.where(np.sign(gv[:-1]) != np.sign(gv[1:]))[0]:
        r = brentq(lambda x: float(_g_tm1(np.array(x), th, a1, a2, d21, d31)), _XS[i], _XS[i + 1], xtol=1e-15)
        out.append((r, np.sqrt(r * r + d21), np.sqrt(r * r + d31)))
    return out


def all_rows():
    return list(REG['rows'])
