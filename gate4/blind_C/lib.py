"""Blind cross-check shard C: shared helpers (PMNS extraction, convention set, CP invariants, scans).
Written from pipeline/CONVENTIONS.md and docs/PLAN.md Sections 2, 5, 6 only."""
import numpy as np, itertools, json, os, sys, time
ROOT = '/home/claude/modular-fixed-point-leptogenesis-atlas'
sys.path[:0] = ['/root/claude-science-work/claude-042486f3/.cache/src/ulysses-3.0.2-unpacked/ulysses-3.0.2',
                '/root/claude-science-work/claude-042486f3/.cache/src/progressbar-2.5-unpacked/progressbar-2.5',
                ROOT + '/pipeline/atlas/solvers']
V = 174.0
ETA_OBS = 6.1e-10
OUT = ROOT + '/gate4/blind_C/results'

# ------------------------------------------------------------------ PMNS
def takagi_U(m):
    """U with m = U diag(mi) U^T, columns sorted ascending in mi (eigenvectors of m m^dag)."""
    w, Vv = np.linalg.eigh(m @ m.conj().T)
    idx = np.argsort(w); Vv = Vv[:, idx]
    d = np.diag(Vv.conj().T @ m @ Vv.conj())
    U = Vv @ np.diag(np.exp(1j * np.angle(d) / 2))
    mi = np.abs(d)
    return U, mi

def observables(m):
    """m in eV (or any unit). Returns dict: masses with PDG labels, s2 angles, angles (deg), delta (deg, [0,360)),
    Majorana phases rho1, rho2 in U = V diag(e^{i rho1/2}, e^{i rho2/2}, 1) (deg), mbb, ordering."""
    U, mi = takagi_U(m)
    a, b, c = mi
    if (b**2 - a**2) < (c**2 - b**2):   # NO: ascending = (1,2,3)
        order = 'NO'; perm = [0, 1, 2]
    else:                                # IO: ascending = (3,1,2)
        order = 'IO'; perm = [1, 2, 0]
    U = U[:, perm]; m_ = mi[perm]
    s13 = abs(U[0, 2]); c13 = np.sqrt(1 - s13**2)
    s12 = abs(U[0, 1]) / c13; s23 = abs(U[1, 2]) / c13
    c12 = np.sqrt(1 - s12**2); c23 = np.sqrt(1 - s23**2)
    J = np.imag(U[1, 2] * U[0, 1] * np.conj(U[1, 1]) * np.conj(U[0, 2]))
    Jmax = s12 * c12 * s23 * c23 * s13 * c13**2
    sd = J / Jmax if Jmax > 0 else 0.0
    den = 2 * s12 * c12 * s13 * s23 * c23
    cd = (abs(U[1, 0])**2 - s12**2 * c23**2 - c12**2 * s13**2 * s23**2) / den if den > 0 else 1.0
    d = np.degrees(np.arctan2(sd, cd)) % 360
    dr = np.radians(d)
    rho1 = np.degrees(2 * (np.angle(U[0, 0]) - np.angle(U[0, 2]) - dr)) % 360
    rho2 = np.degrees(2 * (np.angle(U[0, 1]) - np.angle(U[0, 2]) - dr)) % 360
    mbb = abs(np.sum(U[0, :]**2 * m_))
    return dict(order=order, m1=m_[0], m2=m_[1], m3=m_[2], dm21=m_[1]**2 - m_[0]**2,
                dm31=m_[2]**2 - m_[0]**2, dm3l=(m_[2]**2 - m_[0]**2) if order == 'NO' else (m_[2]**2 - m_[1]**2),
                s12=s12**2, s13=s13**2, s23=s23**2,
                t12=np.degrees(np.arcsin(s12)), t13=np.degrees(np.arcsin(s13)), t23=np.degrees(np.arcsin(s23)),
                delta=d, rho1=rho1, rho2=rho2, mbb=mbb, J=J, cosd=cd, sind=sd)

def angdiff(a, b):
    return (a - b + 180) % 360 - 180

PERMS = [np.eye(3)[list(p)] for p in itertools.permutations(range(3))]
PERM_NAMES = [''.join('emt'[i] for i in p) for p in itertools.permutations(range(3))]

def convention_set(Y, Ul=None, extra_rephase=None):
    """Yield (label, Yconv) for the pre-listed convention set: six P, overall conjugation (before or after B
    when U_l complex, A5), Y vs Y^T (only for square Y), and U_l vs U_l^* if U_l given complex."""
    out = []
    Ul_list = [('Ul', np.eye(3) if Ul is None else Ul)]
    if Ul is not None and np.max(np.abs(np.imag(Ul))) > 0:
        Ul_list.append(('Ul*', Ul.conj()))
    Ylist = [('Y', Y)]
    if Y.shape[0] == Y.shape[1] == 3:
        Ylist.append(('YT', Y.T))
    for (pn, P), (un, U), (yn, Yc) in itertools.product(zip(PERM_NAMES, PERMS), Ul_list, Ylist):
        B = P @ U.conj().T
        Yb = B @ Yc
        out.append((f'P={pn},{un},{yn},noconj', Yb))
        out.append((f'P={pn},{un},{yn},conj', Yb.conj()))
    # de-duplicate identical matrices
    uniq = []
    for lab, Yb in out:
        if not any(np.allclose(Yb, u[1]) for u in uniq):
            uniq.append((lab, Yb))
    return uniq

def mnu_from_Y(Y, M):
    return Y @ np.diag(1 / np.asarray(M, float)) @ Y.T

# ------------------------------------------------------------------ CP invariants (PLAN Section 5)
def cp_invariants(Y, M):
    """Y in heavy mass basis (rows flavour). Returns dict with max |unflavoured| and |flavoured| invariants, and
    the Davidson-Ibarra-normalised scale."""
    H = Y.conj().T @ Y
    n = Y.shape[1]
    unf = []; fl = []
    for i in range(n):
        for j in range(n):
            if i == j: continue
            unf.append(abs(np.imag(H[i, j]**2)))
            for a in range(3):
                fl.append(abs(np.imag(np.conj(Y[a, i]) * Y[a, j] * H[i, j])))
                fl.append(abs(np.imag(np.conj(Y[a, i]) * Y[a, j] * H[j, i])))
    return dict(unflav=max(unf), flav=max(fl), H=H)

def epsilon_max(Y, M):
    """Largest |eps^(i)_ab| element (SM CRV form, both loop terms), for the zero test."""
    from mydme import eps_matrix
    h = 1j * Y
    Ms = np.asarray(M, float)
    return max(np.max(np.abs(eps_matrix(h, Ms, i))) for i in range(len(Ms)))

def davidson_ibarra(M1, m3=0.05e-9, m1=0.0):
    return 3 * M1 * (m3 - m1) / (16 * np.pi * V**2)

# ------------------------------------------------------------------ result files
def save(key, d):
    os.makedirs(OUT, exist_ok=True)
    fn = os.path.join(OUT, key.replace('/', '_') + '.json')
    def conv(o):
        if isinstance(o, (np.floating,)): return float(o)
        if isinstance(o, (np.integer,)): return int(o)
        if isinstance(o, np.bool_): return bool(o)
        if isinstance(o, np.ndarray): return conv(o.tolist())
        if isinstance(o, complex): return [o.real, o.imag]
        if isinstance(o, dict): return {k: conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [conv(v) for v in o]
        return o
    with open(fn, 'w') as f: json.dump(conv(d), f, indent=1)
    return fn

def load(key):
    fn = os.path.join(OUT, key.replace('/', '_') + '.json')
    if os.path.exists(fn):
        return json.load(open(fn))
    return None
