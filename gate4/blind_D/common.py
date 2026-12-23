"""Blind cross-check D: shared utilities (written from CONVENTIONS.md / PLAN.md only)."""
import numpy as np, itertools, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
w = np.exp(2j*np.pi/3)

PERMS = [np.eye(3)[list(p)] for p in itertools.permutations(range(3))]
PERM_NAMES = [''.join('emt'[i] for i in p) for p in itertools.permutations(range(3))]

def observables(m):
    """PMNS observables from a light-neutrino mass matrix m (charged-lepton mass basis),
    convention m = U diag(m_i) U^T  (U = eigenvectors of m m^dagger). PDG labels."""
    H = m @ m.conj().T
    ev, U = np.linalg.eigh(H)
    ms = np.sqrt(np.abs(ev))            # ascending
    d = np.diff(ev)
    # decide ordering: smallest splitting is solar
    if d[0] < d[1]:   # NO: m1<m2<<m3
        order = [0, 1, 2]; mo = 'NO'
    else:             # IO: m3 << m1 < m2
        order = [1, 2, 0]; mo = 'IO'
    U = U[:, order]; mm = ms[order]
    s13 = abs(U[0, 2]); c13 = np.sqrt(1-s13**2)
    s12 = abs(U[0, 1])/c13; c12 = np.sqrt(1-s12**2)
    s23 = abs(U[1, 2])/c13; c23 = np.sqrt(1-s23**2)
    J = np.imag(U[1, 2]*U[0, 1]*np.conj(U[1, 1])*np.conj(U[0, 2]))
    den = c12*s12*c23*s23*c13**2*s13
    sd = J/den if den > 0 else 0.0
    cd = (abs(U[1, 0])**2 - s12**2*c23**2 - c12**2*s23**2*s13**2)/(2*s12*c12*s23*c23*s13) if den > 0 else 1.0
    delta = np.degrees(np.arctan2(sd, cd)) % 360
    mee = abs(m[0, 0])
    o = dict(ordering=mo, s12sq=s12**2, s13sq=s13**2, s23sq=s23**2,
             th12=np.degrees(np.arcsin(s12)), th13=np.degrees(np.arcsin(s13)), th23=np.degrees(np.arcsin(s23)),
             delta=delta, m1=mm[0], m2=mm[1], m3=mm[2], mee=mee, J=J,
             dm21=mm[1]**2-mm[0]**2, dm31=mm[2]**2-mm[0]**2, dm32=mm[2]**2-mm[1]**2)
    o['mlight'] = mm[0] if mo == 'NO' else mm[2]
    o['summ'] = mm.sum()
    return o

def conv_elements(m, Ul=None, square=False, mT=None):
    """Enumerate the pre-listed convention set. m: light mass matrix in the paper's flavour basis.
    Ul: paper's charged-lepton (left) mixing (None = identity). mT: m built with Y^T (if Y square).
    Yields (label, m_in_mass_basis, info) with B = P Ul^dagger, m -> B m B^T, conj before/after (A5)."""
    bases = [('Y', m)] + ([('YT', mT)] if mT is not None else [])
    Uls = [('Ul', np.eye(3) if Ul is None else Ul)]
    if Ul is not None and np.max(np.abs(np.imag(Ul))) > 1e-12:
        Uls.append(('Ul*', Ul.conj()))
    for (yn, mm), (un, U), (pn, P), cj in itertools.product(bases, Uls, zip(PERM_NAMES, PERMS), [False, True]):
        B = P @ U.conj().T
        mb = B @ mm @ B.T
        if cj: mb = mb.conj()
        yield f"{yn}|{un}|P={pn}|{'conj' if cj else 'noconj'}", mb, dict(B=B, conj=cj, Y=yn, Ul=un, P=pn)

def takagi(M):
    """M = W diag(s) W^T, s >= 0 ascending, W unitary (non-degenerate case)."""
    M = np.asarray(M, complex)
    n = M.shape[0]
    # use SVD: M = U S V^dagger ; for symmetric M, W = U * phases
    U, s, Vh = np.linalg.svd(M)
    idx = np.argsort(s); s = s[idx]; U = U[:, idx]; Vh = Vh[idx, :]
    # D = U^dagger M U^* should be diagonal (up to phases)
    D = U.conj().T @ M @ U.conj()
    ph = np.exp(0.5j*np.angle(np.diag(D)))
    W = U * ph
    chk = np.max(np.abs(W @ np.diag(s) @ W.T - M))/max(1e-300, np.max(np.abs(M)))
    return W, s, chk

def eps_DI(M1, matm=0.05e-9, v=174.0):
    return 3*M1*matm/(16*np.pi*v**2)

def cp_invariants(Y):
    YY = Y.conj().T @ Y
    n = Y.shape[1]; unf = []; fl = []
    for i in range(n):
        for j in range(n):
            if i == j: continue
            unf.append(np.imag(YY[i, j]**2))
            for a in range(3):
                fl.append(np.imag(np.conj(Y[a, i])*Y[a, j]*YY[i, j]))
                fl.append(np.imag(np.conj(Y[a, i])*Y[a, j]*YY[j, i]))
    return np.array(unf), np.array(fl)

def save(key, obj):
    os.makedirs(os.path.join(HERE, 'results'), exist_ok=True)
    def conv(o):
        if isinstance(o, (np.floating,)): return float(o)
        if isinstance(o, (np.integer,)): return int(o)
        if isinstance(o, np.bool_): return bool(o)
        if isinstance(o, np.ndarray): return conv(o.tolist())
        if isinstance(o, complex): return [o.real, o.imag]
        if isinstance(o, dict): return {k: conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [conv(v) for v in o]
        return o
    with open(os.path.join(HERE, 'results', key + '.json'), 'w') as f:
        json.dump(conv(obj), f, indent=1)

def cp_screen(Y, M, susy=False, matm=0.05e-9):
    """PLAN Section 5 on a Yukawa (3xn, mass basis, M ascending not required). Returns status and numbers."""
    import sys, os
    sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'atlas', 'solvers'))
    import mssm_dme
    M = np.asarray(M, float); n = len(M)
    Mmin = M.min()
    # degeneracy
    srt = np.sort(M)
    degen = [bool(abs(srt[i+1]/srt[i]-1) < 1e-9) for i in range(n-1)]
    thr = 1e-12*eps_DI(Mmin, matm)
    h = 1j*np.asarray(Y, complex)
    E = [mssm_dme.eps_matrix(h, M, i, susy) for i in range(n)] if not any(degen) else None
    unf, fl = cp_invariants(Y)
    res = dict(degenerate=degen, threshold=thr)
    if E is not None:
        tr = [abs(np.trace(e).real) for e in E]
        mx = [float(np.max(np.abs(e))) for e in E]
        diag = [float(np.max(np.abs(np.diag(e)))) for e in E]
        res.update(eps_trace=tr, eps_max=mx, eps_diag_max=diag)
    res.update(inv_unflavoured_max=float(np.max(np.abs(unf))), inv_flavoured_max=float(np.max(np.abs(fl))),
               YdY_offdiag_max=float(np.max(np.abs((Y.conj().T@Y)-np.diag(np.diag(Y.conj().T@Y))))))
    return res
