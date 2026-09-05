"""Claim-local builders for the L115 evidence: the survival cocycle,
its ceiling-E truncation, brute-force word counters, the interval
blocks of the window partition, truncated window column sums, and the
orbit / bit-lift helpers for the semantic and witness legs.

Exact integer arithmetic only; no floats anywhere.
"""

from functools import cmp_to_key


# ------------------------------------------------------ driving word


def nu_of(m, k):
    """nu_m(k) = least a >= 0 with m^a > 2^k, by exact powering."""
    a, p = 0, 1
    while p <= (1 << k):
        a, p = a + 1, p * m
    return a


def nu_list(m, kmax):
    """[nu_m(1), ..., nu_m(kmax)] in one incremental pass."""
    out = []
    nu, mpow = 1, m
    for j in range(1, kmax + 1):
        while mpow <= (1 << j):
            nu += 1
            mpow *= m
        out.append(nu)
    return out


def driving_word(m, kmax):
    """Letters s_2..s_kmax (s_j = 1 iff nu_m(j) = nu_m(j-1) + 1)."""
    w = []
    nu, mpow = 1, m
    for j in range(1, kmax):
        if mpow < (1 << (j + 1)):
            w.append(1)
            nu += 1
            mpow *= m
        else:
            w.append(0)
    return w


# ------------------------------------------------- cocycle iterations


def full_levels(m, kmax):
    """The untruncated survival cocycle up to level kmax.

    Returns rows (j, s_j, N_m(j), g_j(0)) with s_1 = None; asserts the
    exact sum identity N(j+1) = 2 N(j) - [s = 1] g_j(0), the all-ones
    top entry, and the vector length j - nu_m(j) + 1 at every level.
    """
    g = [1]
    nu, mpow = 1, m
    rows = [(1, None, 1, 1)]
    for j in range(1, kmax):
        if mpow < (1 << (j + 1)):
            s = 1
            nu += 1
            mpow *= m
        else:
            s = 0
        n_before, g0_before = sum(g), g[0]
        if s == 0:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, len(g))] + [g[-1]]
        else:
            g = [(g[e + 1] if e + 1 < len(g) else 0) + g[e]
                 for e in range(len(g))]
        n_after = sum(g)
        assert n_after == 2 * n_before - (g0_before if s == 1 else 0)
        assert g[-1] == 1 and len(g) == (j + 1) - nu + 1
        rows.append((j + 1, s, n_after, g[0]))
    return rows


def truncated_levels(m, kmax, E):
    """The ceiling-E truncation up to level kmax.

    Returns rows (j, s_j, S_E(j), shed_j, esc_j) with s_1 = None; the
    state has fixed length E+1 (index = excess); asserts the mass law
    S(j) = 2 S(j-1) - shed_j - esc_j and monotonicity at every level.
    """
    g = [0] * (E + 1)
    g[0] = 1
    nu, mpow = 1, m
    rows = [(1, None, 1, 0, 0)]
    for j in range(1, kmax):
        if mpow < (1 << (j + 1)):
            s = 1
            nu += 1
            mpow *= m
        else:
            s = 0
        n_before = sum(g)
        if s == 0:
            # M_0 truncated: g'(e) = g(e) + g(e-1); flow E -> E+1 dies
            esc, shed = g[E], 0
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, E + 1)]
        else:
            # M_1: g'(e) = g(e+1) + g(e); down-child of excess 0 dies
            esc, shed = 0, g[0]
            g = [g[e] + (g[e + 1] if e + 1 <= E else 0)
                 for e in range(E + 1)]
        n_after = sum(g)
        assert n_after == 2 * n_before - shed - esc
        assert n_after >= n_before
        rows.append((j + 1, s, n_after, shed, esc))
    return rows


def truncated_levels_overshedding(m, kmax, E):
    """MUTATION VARIANT: also (wrongly) sheds g(0) at non-jump levels.

    Used only by the falsifiability probe — its counts must diverge
    from the brute-force truth. No mass-law assertion (it would fail).
    """
    g = [0] * (E + 1)
    g[0] = 1
    nu, mpow = 1, m
    rows = [(1, None, 1, 0, 0)]
    for j in range(1, kmax):
        if mpow < (1 << (j + 1)):
            s = 1
            nu += 1
            mpow *= m
        else:
            s = 0
        if s == 0:
            g = [0] + [g[e] + g[e - 1] for e in range(1, E + 1)]
        else:
            g = [g[e] + (g[e + 1] if e + 1 <= E else 0)
                 for e in range(E + 1)]
        rows.append((j + 1, s, sum(g), 0, 0))
    return rows


# ---------------------------------------------- brute-force counters


def excess_path(m, word):
    """Excess e_1..e_len of a parity word (e_j = a_j - nu_m(j))."""
    path, a = [], 0
    for j, w in enumerate(word, start=1):
        a += w
        path.append(a - nu_of(m, j))
    return path


def brute_force_tables(m, kmax, emax):
    """S/Shed/Esc for every E in 0..emax and k in 1..kmax by direct
    enumeration of all parity words of each length.

    Returns (S, shed, esc) dicts keyed by (E, k). Shed_E(j) counts
    length-j words confined to [0, E] through j-1 with e_j = -1;
    Esc_E(j) counts those with e_j = E + 1. Shed at level 1 follows
    the word count (the word "0" dips), NOT the ledger convention —
    the caller compares sheds from j >= 2 only.
    """
    nus = nu_list(m, kmax)
    S = {(E, k): 0 for E in range(emax + 1) for k in range(1, kmax + 1)}
    shed = dict.fromkeys(S, 0)
    esc = dict.fromkeys(S, 0)
    for k in range(1, kmax + 1):
        for bits in range(1 << k):
            path, a = [], 0
            for j in range(1, k + 1):
                a += (bits >> (j - 1)) & 1
                path.append(a - nus[j - 1])
            lo_all, hi_all = min(path), max(path)
            confined_pre = k == 1 or (min(path[:-1]) >= 0)
            hi_pre = 0 if k == 1 else max(path[:-1])
            for E in range(emax + 1):
                if lo_all >= 0 and hi_all <= E:
                    S[(E, k)] += 1
                if confined_pre and hi_pre <= E:
                    if path[-1] == -1:
                        shed[(E, k)] += 1
                    elif path[-1] == E + 1:
                        esc[(E, k)] += 1
    return S, shed, esc


# ------------------------------------------------ window certificates


def _floor_theta(m, d, cache):
    """floor(d * log_m 2) for integer d (any sign), exact."""
    if d == 0:
        return 0
    if d < 0:
        return -_floor_theta(m, -d, cache) - 1
    if d in cache:
        return cache[d]
    target = 1 << d
    f, p = 0, 1
    while p * m <= target:
        p *= m
        f += 1
    cache[d] = f
    return f


def _cmp_points(m, d, e, cache):
    """sign of {d theta'} - {e theta'}, theta' = log_m 2, exact."""
    if d == e:
        return 0
    a = d - e
    n = _floor_theta(m, d, cache) - _floor_theta(m, e, cache)
    lhs = (1 << a) if a >= 0 else 1
    rhs = m ** n if n >= 0 else 1
    if a < 0:
        rhs <<= -a
    if n < 0:
        lhs *= m ** (-n)
    assert lhs != rhs  # 2^a = m^n is impossible (parity)
    return -1 if lhs < rhs else 1


def interval_blocks(m, L):
    """The L+1 interval blocks of the length-L window partition of the
    driving word (the L497(i) superset): breakpoints are the circle
    points with indices -i, i = 0..L; the block just right of the
    breakpoint with index c has letters w_i = 1 iff
    {(i-1+c) theta'} >= {-theta'} (equality exactly at i-1+c = -1)."""
    cache = {}
    idx = sorted(range(-L, 1),
                 key=cmp_to_key(lambda x, y: _cmp_points(m, x, y, cache)))
    blocks = []
    for c in idx:
        w = []
        for i in range(1, L + 1):
            y = i - 1 + c
            w.append(1 if (y == -1 or _cmp_points(m, y, -1, cache) > 0)
                     else 0)
        blocks.append(tuple(w))
    return blocks


def colsums_over_block(block, E):
    """All E+1 column sums of the truncated window product
    W = M_{w_L} ... M_{w_1}, via one backward row-vector pass
    (r <- r M, letters in reversed order):
      M_0: (r M_0)[j] = r[j] + r[j+1]   (j + 1 <= E)
      M_1: (r M_1)[j] = r[j] + r[j-1]   (j >= 1)."""
    r = [1] * (E + 1)
    for ch in reversed(block):
        if ch == 0:
            r = [r[j] + (r[j + 1] if j + 1 <= E else 0)
                 for j in range(E + 1)]
        else:
            r = [r[j] + (r[j - 1] if j >= 1 else 0)
                 for j in range(E + 1)]
    return r


# --------------------------------------------- orbits and bit lifting


def orbit_parities(m, b, n, steps):
    """Parities (w_1..w_steps) of n, T(n), ..., T^(steps-1)(n) under
    the shortcut map T."""
    out = []
    for _ in range(steps):
        out.append(n & 1)
        n = (m * n + b) // 2 if n & 1 else n // 2
    return out


def lift_class(m, b, word):
    """The unique residue mod 2^len(word) whose T-orbit parity vector
    equals word (local Terras bijection), by bit lifting; asserts
    uniqueness of the lift at every bit."""
    r = 0
    for j, w in enumerate(word):
        matches = [bit for bit in (0, 1)
                   if orbit_parities(m, b, r + (bit << j), j + 1)[j] == w]
        assert len(matches) == 1
        r += matches[0] << j
    return r
