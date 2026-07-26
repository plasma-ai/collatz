"""Claim-local helpers for L372: certified CF data, words, rho."""

from tools import log2_enclosure


def cf_data(depth, precision):
    """Certified CF terms and convergents of log2(3).

    Runs the continued-fraction algorithm on both endpoints of an
    exact rational enclosure of log2(3) and keeps the common prefix,
    so every returned term is certified. Returns (terms, convs) with
    terms[j] = a_j (terms[0] = 1 the integer part, a_1, a_2, ...) and
    convs[j] = (p_j, q_j), for j = 0..len-1, truncated at `depth`
    terms or at the first endpoint disagreement.
    """
    lo, hi = log2_enclosure(3, precision)

    def cf_terms(x, n):
        terms = []
        for _ in range(n):
            a = int(x)
            terms.append(a)
            frac = x - a
            if frac == 0:
                break
            x = 1 / frac
        return terms

    t_lo = cf_terms(lo, depth + 1)
    t_hi = cf_terms(hi, depth + 1)
    terms = []
    for a, b in zip(t_lo, t_hi):
        if a != b:
            break
        terms.append(a)
    if len(terms) > depth:
        terms = terms[:depth]
    # drop the last common term defensively: endpoint CFs can agree on
    # a term whose successor would have revealed a boundary carry
    terms = terms[:-1]
    convs = []
    p2, q2, p1, q1 = 0, 1, 1, 0  # (p_{-2}, q_{-2}), (p_{-1}, q_{-1})
    for a in terms:
        p, q = a * p1 + p2, a * q1 + q2
        convs.append((p, q))
        p2, q2, p1, q1 = p1, q1, p, q
    return terms, convs


def alpha_bounds(precision=192):
    """Exact rational enclosure (lo, hi) of log2(3)."""
    return log2_enclosure(3, precision)


def standard_word(j, terms):
    """Standard word s_j as a list of letters (s_0=(1), s_1=(2))."""
    a, b = [1], [2]
    if j == 0:
        return a
    for i in range(2, j + 1):
        a, b = b, b * terms[i] + a
    return b


def mech(e_total, k):
    """Lower Christoffel word of slope e_total/k (letters >= 1)."""
    return [
        (i + 1) * e_total // k - i * e_total // k for i in range(k)
    ]


def rho_mod(word, m):
    """rho(word) mod m, O(len)."""
    r, p2 = 0, 1
    # rho = sum 3^{k-1-i} 2^{E_i}; Horner in i: r <- 3*r + 2^{E_i}
    for e in word:
        r = (3 * r + p2) % m
        p2 = (p2 << e) % m
    return r


def rho_exact(word):
    """rho(word) as an exact integer, O(len) big-int operations."""
    r, p2 = 0, 1
    for e in word:
        r = 3 * r + p2
        p2 <<= e
    return r


def rho_ladder_mod(j, terms, convs, m):
    """rho(s_j) mod m via the concatenation ladder (no word built).

    rho(uv) = 3^{|v|} rho(u) + 2^{E(u)} rho(v); s_j = s_{j-1}^{a_j}
    s_{j-2}. Tracks (rho mod m, q, p) per level; q, p exact ints.
    """
    # level 0: word (1); level 1: word (2); rho = 1 for both
    r0, q0, p0 = 1 % m, 1, 1
    r1, q1, p1 = 1 % m, 1, 2
    for i in range(2, j + 1):
        a = terms[i]
        # u = s_{i-1}^a: fold a copies
        ru, qu, pu = r1, q1, p1
        for _ in range(a - 1):
            ru = (pow(3, q1, m) * ru + pow(2, pu, m) * r1) % m
            qu, pu = qu + q1, pu + p1
        # concat with s_{i-2}
        r = (pow(3, q0, m) * ru + pow(2, pu, m) * r0) % m
        q, p = qu + q0, pu + p0
        assert (p, q) == convs[i]
        r0, q0, p0, r1, q1, p1 = r1, q1, p1, r, q, p
    return r1


def prefix_heights(word):
    """E_0..E_{k-1} (height before each letter)."""
    heights = [0] * len(word)
    e = 0
    for i, letter in enumerate(word):
        heights[i] = e
        e += letter
    return heights


def valid_cyclic_moves(word):
    """Valid +-1 transposition moves on the cyclic word.

    Yields (m, d) with m in 0..k-1 the cyclic seam index of the pair
    (e_{m-1}, e_m) -> (e_{m-1}+d, e_m-d); m = 0 is the seam move.
    Valid means letters stay >= 1.
    """
    k = len(word)
    for m in range(k):
        prev = word[(m - 1) % k]
        cur = word[m]
        if cur >= 2:
            yield (m, 1)
        if prev >= 2:
            yield (m, -1)


def is_prime(n):
    """Deterministic trial division (fine for n < 10^14 here)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def subgroup_23(ell):
    """The subgroup <2, 3> of (Z/ell)^* as a frozenset."""
    seen = {1}
    frontier = [1]
    while frontier:
        x = frontier.pop()
        for g in (2, 3):
            y = x * g % ell
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return frozenset(seen)


def min_pow3_exponent_geq(target):
    """Least t >= 0 with 3^t >= target (exact)."""
    t, v = 0, 1
    while v < target:
        v *= 3
        t += 1
    return t
