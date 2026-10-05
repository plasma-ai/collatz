"""Reviewer's own constructions for the L115 review (cycle 3).

Written from the frozen statement text, not from util/fragments.py.
Exact integer arithmetic throughout.

Objects
-------
floor_theta(m, d)     floor(d * log_m 2) for any integer d (negative allowed)
nu(m, j)              least a >= 0 with m^a > 2^j  ( = floor_theta(m, j) + 1 )
mech(m, d)            two-sided lower mechanical letter
                      t_d = floor((d+1) theta) - floor(d theta)
driving(m, kmax)      [s_2, ..., s_kmax] with s_j = nu(j) - nu(j-1)
blocks_two_sided(m,L) the L+1 windows (t_c..t_{c+L-1}), c = -L..0
full_cocycle(m,kmax)  untruncated vectors g_j (dict e -> count), N, g_j(0)
trunc(m, kmax, E)     ceiling-E truncation: rows (j, s_j, S, shed, esc)
mat(letter, E)        the (E+1)x(E+1) truncated step matrix as a numpy
                      object array (acts on column vectors)
"""

import numpy as np


def floor_theta(m, d):
    """floor(d * log_m 2), exact, any integer d."""
    if d == 0:
        return 0
    if d < 0:
        # theta irrational, d != 0 => d*theta not an integer
        return -floor_theta(m, -d) - 1
    target = 1 << d
    f, p = 0, m
    while p <= target:
        p *= m
        f += 1
    return f


def nu(m, j):
    """least a >= 0 with m^a > 2^j."""
    return floor_theta(m, j) + 1


def mech(m, d):
    """t_d = floor((d+1) theta) - floor(d theta) in {0, 1}."""
    return floor_theta(m, d + 1) - floor_theta(m, d)


def driving(m, kmax):
    """[s_2, ..., s_kmax], s_j = 1 iff nu(j) = nu(j-1) + 1."""
    out = []
    prev = nu(m, 1)
    for j in range(2, kmax + 1):
        cur = nu(m, j)
        out.append(cur - prev)
        prev = cur
    return out


def driving_fast(m, kmax):
    """Same as driving() but incremental (for large kmax)."""
    out = []
    a, p = nu(m, 1), m ** nu(m, 1)
    for j in range(2, kmax + 1):
        if p > (1 << j):
            out.append(0)
        else:
            # exactly one power of m in (2^(j-1), 2^j] cannot be hit at
            # 2^j (parity); so p <= 2^j means p < 2^j, one jump
            a += 1
            p *= m
            assert p > (1 << j)
            out.append(1)
    return out


def blocks_two_sided(m, L):
    """The L+1 windows of the two-sided lower mechanical word starting
    at c = -L, ..., 0.  No circle comparisons, no sorting, no factor
    scan of the one-sided word."""
    ft = {d: floor_theta(m, d) for d in range(-L, L + 1)}
    t = {d: ft[d + 1] - ft[d] for d in range(-L, L)}
    return [tuple(t[c + i] for i in range(L)) for c in range(-L, 1)]


def full_cocycle(m, kmax, want_vectors=False):
    """Untruncated cocycle from g_1 = {0: 1}.

    Returns rows (j, s_j, N(j), g_j(0)) and, if requested, the vectors.
    Move table (from the statement): non-jump: even keeps e, odd e+1;
    jump: odd keeps e, even e-1 (e = 0 even dies)."""
    g = {0: 1}
    rows = [(1, None, 1, 1)]
    vecs = [dict(g)] if want_vectors else None
    s = driving_fast(m, kmax)
    for j in range(2, kmax + 1):
        sj = s[j - 2]
        new = {}
        for e, c in g.items():
            new[e] = new.get(e, 0) + c          # keep
            if sj == 0:
                new[e + 1] = new.get(e + 1, 0) + c   # odd at non-jump
            else:
                if e >= 1:
                    new[e - 1] = new.get(e - 1, 0) + c  # even at jump
        g = new
        rows.append((j, sj, sum(g.values()), g.get(0, 0)))
        if want_vectors:
            vecs.append(dict(g))
    return (rows, vecs) if want_vectors else rows


def trunc(m, kmax, E):
    """Ceiling-E truncation.  Rows (j, s_j, S_E(j), Shed_E(j), Esc_E(j)),
    with the ledger-base convention Shed_E(1) = Esc_E(1) = 0."""
    g = [0] * (E + 1)
    g[0] = 1
    rows = [(1, None, 1, 0, 0)]
    s = driving_fast(m, kmax)
    for j in range(2, kmax + 1):
        sj = s[j - 2]
        new = [0] * (E + 1)
        shed = esc = 0
        for e in range(E + 1):
            c = g[e]
            if not c:
                continue
            new[e] += c
            if sj == 0:
                if e + 1 <= E:
                    new[e + 1] += c
                else:
                    esc += c
            else:
                if e >= 1:
                    new[e - 1] += c
                else:
                    shed += c
        g = new
        rows.append((j, sj, sum(g), shed, esc))
    return rows


def trunc_vectors(m, kmax, E):
    """Same as trunc but returns the list of vectors g_j (index j-1)."""
    g = [0] * (E + 1)
    g[0] = 1
    vecs = [list(g)]
    s = driving_fast(m, kmax)
    for j in range(2, kmax + 1):
        sj = s[j - 2]
        new = [0] * (E + 1)
        for e in range(E + 1):
            c = g[e]
            if not c:
                continue
            new[e] += c
            if sj == 0:
                if e + 1 <= E:
                    new[e + 1] += c
            else:
                if e >= 1:
                    new[e - 1] += c
        g = new
        vecs.append(list(g))
    return vecs


def mat(letter, E):
    """Truncated step matrix acting on column vectors indexed 0..E.
    letter 0 (non-jump): g'(e) = g(e) + g(e-1)  -> M[e][e] = M[e][e-1] = 1
    letter 1 (jump):     g'(e) = g(e) + g(e+1)  -> M[e][e] = M[e][e+1] = 1
    """
    M = np.zeros((E + 1, E + 1), dtype=object)
    for e in range(E + 1):
        M[e, e] = 1
        if letter == 0 and e >= 1:
            M[e, e - 1] = 1
        if letter == 1 and e + 1 <= E:
            M[e, e + 1] = 1
    return M


def window_product(block, E):
    """W = M_{w_L} ... M_{w_1} by explicit left multiplication of the
    running (E+1)x(E+1) object matrix, W <- M_{w_i} W, i = 1..L.
    Uses the row-shift form of the bidiagonal product."""
    n = E + 1
    W = np.identity(n, dtype=object)
    zero_row = np.zeros((1, n), dtype=object)
    for ch in block:
        if ch == 0:
            # (M_0 W)[e] = W[e] + W[e-1]
            W = W + np.vstack([zero_row, W[:-1]])
        else:
            # (M_1 W)[e] = W[e] + W[e+1]
            W = W + np.vstack([W[1:], zero_row])
    return W


def colsums(W):
    """Column sums 1^T W as a list of Python ints."""
    return [int(x) for x in W.sum(axis=0)]
