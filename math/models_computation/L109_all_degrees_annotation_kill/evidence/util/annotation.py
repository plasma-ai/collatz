"""Claim-local helpers for L109: two-ones words, their classes and
thresholds under the rigs T_{m,b}, the certificate grid, and exact
Fredholm infeasibility witnesses. Integer/Fraction arithmetic only."""

from fractions import Fraction
from math import gcd


def lcm(*xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out


def ord2_mod(n):
    """Multiplicative order of 2 modulo odd n >= 1 (1 for n = 1)."""
    if n == 1:
        return 1
    t, x = 1, 2 % n
    while x != 1:
        x = (x * 2) % n
        t += 1
    return t


def v2(n):
    """2-adic valuation of n >= 1."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def u_of_g(g, m, b):
    """U(g): the unique odd u in (0, 2^{g+1}) with
    m u + b == 2^g (mod 2^{g+1}); the class of W(q, j) is
    s = 2^{q-1} U(j - q) (engine fact (E1))."""
    mod = 1 << (g + 1)
    return (pow(m, -1, mod) * (((1 << g) - b) % mod)) % mod


def stratum_k(g, m, b):
    """k in [0, m) with U(g) = (2^g - b + k 2^{g+1}) / m, exact
    (engine fact (E2))."""
    u = u_of_g(g, m, b)
    num = m * u - ((1 << g) - b)
    den = 1 << (g + 1)
    assert num % den == 0, "stratum index not integral"
    k = num // den
    assert 0 <= k < m, "stratum index out of range"
    return k


def two_ones_word(q, j):
    """W(q, j): ones exactly at positions q and j (LSB-first)."""
    w = [0] * j
    w[q - 1] = 1
    w[j - 1] = 1
    return tuple(w)


def rho_of_word(w, m, b):
    """rho by the prefix-identity recursion: rho_i = m rho_{i-1}
    + b 2^{i-1} at ones, rho_i = rho_{i-1} at zeros."""
    rho = 0
    for i, bit in enumerate(w, start=1):
        if bit:
            rho = m * rho + b * (1 << (i - 1))
    return rho


def parity_word(n, steps, m, b):
    """First `steps` parity bits of the T_{m,b} orbit of n >= 0."""
    out = []
    for _ in range(steps):
        if n % 2 == 1:
            out.append(1)
            n = (m * n + b) // 2
        else:
            out.append(0)
            n //= 2
    return out


def class_by_lifting(w, m, b):
    """Independent algorithm for the class of w: build s bit by bit
    so that the simulated parity word matches (small j only)."""
    j = len(w)
    s = 0
    for i in range(1, j + 1):
        if parity_word(s, i, m, b)[i - 1] != w[i - 1]:
            s += 1 << (i - 1)
    return s


def least_threshold(s, j, dp, rho):
    """N_p: least n >= 1 with n == s (mod 2^j) and n dp > rho."""
    assert s >= 1 and dp > 0
    if s * dp > rho:
        return s
    t_min = (rho - s * dp) // (dp << j) + 1
    return s + (t_min << j)


def monomials(d):
    """All (u, v, w) with u + v + w <= d, fixed order."""
    return [
        (u, v, w)
        for u in range(d + 1)
        for v in range(d + 1 - u)
        for w in range(d + 1 - u - v)
    ]


def monomial_row(j, a, val, mono):
    return [(j ** u) * (a ** v) * (val ** w) for (u, v, w) in mono]


def build_grid(m, b, M, d):
    """The certificate grid for rig (m, b), modulus M, degree d:
    rows q in {q0, q0 + D}, columns j = j0 + D t for t = 0..T, all
    in one signature cell mod M and one constant-k stratum. T is
    the machine bound max((n_mono + 3) // 2, d + 2); the prose
    a-priori bound is (d + 1)^2 (see the claim page)."""
    e2 = v2(M) if M % 2 == 0 else 0
    odd_part = M >> e2
    pi = ord2_mod(odd_part)
    om = ord2_mod(m)
    big_d = lcm(2 * om, pi, M)
    q0 = e2 + 2
    base = big_d + 4 * om + 8
    g0 = ((base + 2 * om - 1) // (2 * om)) * (2 * om)
    if b == -1:
        # g0 == 0 (mod om) puts the grid on the forced k = m - 1
        # stratum, never k = 0
        assert stratum_k(g0, m, b) == m - 1, "b = -1 stratum must be m - 1"
    n_mono = len(monomials(d))
    t_bound = max((n_mono + 3) // 2, d + 2)
    j0 = q0 + g0
    pairs = [
        (q, j0 + big_d * t)
        for q in (q0, q0 + big_d)
        for t in range(t_bound + 1)
    ]
    return big_d, q0, g0, t_bound, pairs


def witness_data(q, j, m, b, M):
    """Exact data for W(q, j) under rig (m, b), asserting the
    engine facts per witness: the defining congruence for U(g), the
    rho closed form, dip positivity, stratum integrality, the
    two-exponential identity (*), the t = 0 threshold bound,
    N_p = s_p by direct least-element recomputation, and (j <= 220)
    the full orbit-simulation parity word."""
    g = j - q
    u = u_of_g(g, m, b)
    mod = 1 << (g + 1)
    assert u % 2 == 1 and 0 < u < mod, "U(g) not an odd residue"
    assert (m * u + b) % mod == (1 << g) % mod, "defining congruence"
    s = (1 << (q - 1)) * u
    w = two_ones_word(q, j)
    rho = rho_of_word(w, m, b)
    assert rho == b * (m * (1 << (q - 1)) + (1 << (j - 1))), "rho closed form"
    dp = (1 << j) - m * m
    assert dp > 0, "not a dip word"
    val = (1 << (q - 1)) + (1 << (j - 1))
    k = stratum_k(g, m, b)
    # the two-exponential identity (*)
    assert m * s == (1 + 2 * k) * (1 << (j - 1)) - b * (1 << (q - 1)), "(*)"
    if b == 1:
        assert m * (1 << (q - 1)) + m * m < (1 << (j - 1)), "t = 0 bound"
    else:
        assert rho <= 0, "b = -1 sign"
    assert s * dp > rho, "cut below the representative"
    assert least_threshold(s, j, dp, rho) == s, "N != s"
    if j <= 220:
        assert tuple(parity_word(s, j, m, b)) == w, "simulation mismatch"
    return {
        "q": q, "j": j, "s": s, "val": val, "k": k,
        "sig": (j % M, 2 % M, val % M),
    }


def fredholm_witness(rows, rhs):
    """Row-reduce [A | rhs] over Q tracking row operations; return
    an integer vector y with y^T A = 0 and y^T rhs != 0, or None if
    the system A c = rhs is feasible (no such row appears)."""
    n_rows, n_cols = len(rows), len(rows[0])
    aug = [
        [Fraction(x) for x in rows[i]] + [Fraction(rhs[i])]
        + [Fraction(1 if t == i else 0) for t in range(n_rows)]
        for i in range(n_rows)
    ]
    width = n_cols + 1
    pivot_row = 0
    for col in range(n_cols):
        sel = next(
            (r for r in range(pivot_row, n_rows) if aug[r][col] != 0), None)
        if sel is None:
            continue
        aug[pivot_row], aug[sel] = aug[sel], aug[pivot_row]
        pv = aug[pivot_row][col]
        aug[pivot_row] = [x / pv for x in aug[pivot_row]]
        for r in range(n_rows):
            if r != pivot_row and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[pivot_row])]
        pivot_row += 1
        if pivot_row == n_rows:
            break
    for r in range(n_rows):
        if all(aug[r][c] == 0 for c in range(n_cols)) and aug[r][n_cols] != 0:
            y = aug[r][width:]
            den_lcm = 1
            for f in y:
                den_lcm = lcm(den_lcm, f.denominator)
            return [int(f * den_lcm) for f in y]
    return None


def verify_fredholm(rows, rhs, y):
    """True iff y^T A = 0 on every monomial column and y^T rhs != 0
    (exact integers)."""
    n = len(rows)
    if any(sum(y[i] * rows[i][c] for i in range(n)) != 0
           for c in range(len(rows[0]))):
        return False
    return sum(y[i] * rhs[i] for i in range(n)) != 0


def build_certificate(m, b, M, d, pairs=None):
    """Build and exactly verify one infeasibility certificate for
    rig (m, b), modulus M, degree d; witness pairs default to the
    machine grid. Returns the certificate dict."""
    if pairs is None:
        pairs = build_grid(m, b, M, d)[4]
    wits = [witness_data(q, j, m, b, M) for (q, j) in pairs]
    sig0, k0 = wits[0]["sig"], wits[0]["k"]
    assert all(wd["sig"] == sig0 for wd in wits), "co-cell violation"
    assert all(wd["k"] == k0 for wd in wits), "stratum violation"
    if b == -1:
        assert k0 != 0, "b = -1 needs a k != 0 stratum"
    mono = monomials(d)
    rows = [monomial_row(wd["j"], 2, wd["val"], mono) for wd in wits]
    svec = [wd["s"] for wd in wits]
    y = fredholm_witness(rows, svec)
    assert y is not None, "system unexpectedly FEASIBLE %s" % ((m, b, M, d),)
    assert verify_fredholm(rows, svec, y), "Fredholm vector fails"
    return {
        "rig": (m, b), "M": M, "degree": d, "k": k0,
        "alpha": Fraction(1 + 2 * k0, m), "beta": Fraction(-b, m),
        "witnesses": [(wd["q"], wd["j"]) for wd in wits],
        "rows": rows, "svec": svec, "y": y,
    }
