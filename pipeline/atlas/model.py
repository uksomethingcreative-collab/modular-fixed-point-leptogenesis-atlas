"""Two-heavy-neutrino models in Littlest-Seesaw form, and the Yukawa builder.

A model gives, in the paper's flavour basis, two Dirac directions y_atm, y_sol, light-mass scales m_a and
m_s = r m_a (meV) and a relative phase eta (units of pi), so that
    m_nu = m_a y_atm y_atm^T + m_s e^{i pi eta} y_sol y_sol^T,
and the charged-lepton mixing U_l. Every heavy-mass ratio of such a model is free in the sense of PLAN
Section 4: the light fit fixes Yhat = v Y diag(M)^(-1/2), and Y = Yhat diag(M)^(1/2) / v.

The Yukawa passed to ULYSSES is i*Y (CONVENTIONS), built exactly as A5's a5_lepto.h_matrix.
"""
from dataclasses import dataclass, field
import itertools
import numpy as np
from .conventions import V, angles

PI = np.pi


@dataclass
class TwoRHNModel:
    name: str
    y_atm: np.ndarray
    y_sol: np.ndarray
    Ul: np.ndarray
    m_a: float          # meV
    r: float
    eta: float          # units of pi
    pred: dict = field(default_factory=dict)   # paper's predictions: s12, s13, s23, d (units of pi), m2, m3, mbb
    source: str = ''

    def mnu(self):
        a = np.asarray(self.y_atm, complex); s = np.asarray(self.y_sol, complex)
        return self.m_a * np.outer(a, a) + self.r * self.m_a * np.exp(1j * PI * self.eta) * np.outer(s, s)

    # --- convention search (PLAN Section 2: pre-listed set; here the 6 permutations x conjugation) ---
    def convention_scores(self):
        """Score every element of the convention set against the paper's predictions (as A5's basis())."""
        m = self.mnu(); p = self.pred; out = []
        for perm in itertools.permutations(range(3)):
            for conj in (False, True):
                B = np.eye(3)[list(perm)] @ self.Ul.conj().T
                mm = B @ m @ B.T
                mm = mm.conj() if conj else mm
                s12, s13, s23, d, w, order = angles(mm)
                dd = min(abs(d - p['d'] * 180), 360 - abs(d - p['d'] * 180))
                sc = ((s12 - p['s12']) / 0.003) ** 2 + ((s13 - p['s13']) / 0.0003) ** 2 \
                    + ((s23 - p['s23']) / 0.003) ** 2 + (dd / 3) ** 2
                out.append(dict(score=sc, perm=perm, conj=conj, B=B, obs=(s12, s13, s23, d, w, order)))
        return sorted(out, key=lambda r: r['score'])

    def basis(self):
        """The chosen convention: the best-scoring element (final once chosen; CONVENTIONS)."""
        return self.convention_scores()[0]

    # --- Yukawa builder ---
    def columns(self, conv, M_atm, M_sol):
        """i*Y columns for the named states (atm, sol), as A5's h_matrix."""
        B, conj = conv['B'], conv['conj']
        a = B @ np.asarray(self.y_atm, complex); s = B @ np.asarray(self.y_sol, complex)
        ya = np.sqrt(self.m_a * 1e-12 * M_atm) / V
        ys = np.sqrt(self.r * self.m_a * 1e-12 * M_sol) / V
        if conj:
            return 1j * ya * a.conj(), 1j * ys * np.exp(-1j * PI * self.eta / 2) * s.conj()
        return 1j * ya * a, 1j * ys * np.exp(1j * PI * self.eta / 2) * s

    def yukawa(self, conv, M_atm, M_sol):
        """3x3 Yukawa (columns N1, N2 by mass, third column zero) and (M1, M2)."""
        ca, cs = self.columns(conv, M_atm, M_sol)
        if M_atm <= M_sol:
            cols, M = (ca, cs), (M_atm, M_sol)
        else:
            cols, M = (cs, ca), (M_sol, M_atm)
        h = np.zeros((3, 3), complex); h[:, 0] = cols[0]; h[:, 1] = cols[1]
        return h, M
