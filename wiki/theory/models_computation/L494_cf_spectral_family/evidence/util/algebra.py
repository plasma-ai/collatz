"""Claim-local exact linear algebra for L494.

Integer matrices, two independent characteristic-polynomial routes
(Bareiss-determinant interpolation and Faddeev-LeVerrier), Sturm
chains over Fraction polynomials, largest-root isolation, and
primitivity exponents. No floats anywhere.
"""

from fractions import Fraction


# ---------- matrices (dense lists of lists, integer entries) ----------

def mat_mul(a, b):
    """Exact product of integer matrices."""
    k, m = len(b), len(b[0])
    bt = [[b[r][c] for r in range(k)] for c in range(m)]
    return [[sum(x * y for x, y in zip(row, col)) for col in bt]
            for row in a]


def step_matrix(letter, e_max):
    """Truncated step matrix on excess states {0..e_max}.

    Letter 0 (M_0): g'(e) = g(e) + g(e-1), the flow e_max -> e_max+1
    dropped by the truncation. Letter 1 (M_1): g'(e) = g(e+1) + g(e),
    the down-child of excess 0 dying as always."""
    n = e_max + 1
    mat = [[0] * n for _ in range(n)]
    for e in range(n):
        mat[e][e] = 1
        if letter == 0 and e >= 1:
            mat[e][e - 1] = 1
        if letter == 1 and e + 1 < n:
            mat[e][e + 1] = 1
    return mat


def block_product(block, e_max):
    """Q = M_{w_q} ... M_{w_1} (w_1 applied first) on {0..e_max}."""
    n = e_max + 1
    q = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
    for letter in block:
        q = mat_mul(step_matrix(letter, e_max), q)
    return q


# ---------- char poly route 1: Bareiss + interpolation ----------

def bareiss_det(mat):
    """Determinant of an integer matrix by Bareiss fraction-free
    elimination (exact integer arithmetic, exact divisions)."""
    a = [row[:] for row in mat]
    n = len(a)
    sign, prev = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    a[k], a[r] = a[r], a[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def charpoly_bareiss(q):
    """chi(x) = det(xI - Q) as an integer coefficient list (constant
    first, monic), by Bareiss determinants at the n+1 integer points
    x = 0..n and exact Lagrange interpolation."""
    n = len(q)
    points = list(range(n + 1))
    values = []
    for x in points:
        m = [[(x if r == c else 0) - q[r][c] for c in range(n)]
             for r in range(n)]
        values.append(bareiss_det(m))
    coeffs = [Fraction(0)] * (n + 1)
    for i, (xi, yi) in enumerate(zip(points, values)):
        denom = 1
        basis = [Fraction(1)]                # product of (x - xj)
        for j, xj in enumerate(points):
            if j == i:
                continue
            denom *= xi - xj
            basis = [Fraction(0)] + basis
            for d in range(len(basis) - 1):
                basis[d] -= xj * basis[d + 1]
        scale = Fraction(yi, denom)
        for d in range(len(basis)):
            coeffs[d] += scale * basis[d]
    assert all(c.denominator == 1 for c in coeffs)
    out = [int(c) for c in coeffs]
    assert out[-1] == 1
    return out


# ---------- char poly route 2: Faddeev-LeVerrier ----------

def charpoly_faddeev(q):
    """chi(x) coefficients (constant first, monic) by the
    Faddeev-LeVerrier recurrence over Fractions; independent of the
    interpolation route."""
    n = len(q)
    qf = [[Fraction(v) for v in row] for row in q]
    ident = [[Fraction(1 if r == c else 0) for c in range(n)]
             for r in range(n)]
    m_cur = [row[:] for row in ident]
    cs = [Fraction(1)]                       # c_0 = 1 (leading)
    for k in range(1, n + 1):
        qm = mat_mul(qf, m_cur)
        trace = sum((qm[i][i] for i in range(n)), Fraction(0))
        ck = Fraction(-trace, k)
        cs.append(ck)
        m_cur = [[qm[r][c] + (ck if r == c else 0) for c in range(n)]
                 for r in range(n)]
    assert all(c.denominator == 1 for c in cs)
    return [int(c) for c in reversed(cs)]    # constant first


# ---------- polynomials over Fraction (constant-first lists) ----------

def poly_eval(coeffs, x):
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_deriv(coeffs):
    return [Fraction(i * c) for i, c in enumerate(coeffs)][1:]


def poly_rem(num, den):
    """Remainder of exact polynomial division over Fractions."""
    num = [Fraction(c) for c in num]
    den = [Fraction(c) for c in den]
    while len(den) > 1 and den[-1] == 0:
        den.pop()
    while len(num) >= len(den) and any(c != 0 for c in num):
        while num and num[-1] == 0:
            num.pop()
        if len(num) < len(den):
            break
        factor = num[-1] / den[-1]
        shift = len(num) - len(den)
        for i, c in enumerate(den):
            num[shift + i] -= factor * c
        while num and num[-1] == 0:
            num.pop()
    return num if num else [Fraction(0)]


def poly_gcd(a, b):
    a = [Fraction(c) for c in a]
    b = [Fraction(c) for c in b]
    while any(c != 0 for c in b):
        a, b = b, poly_rem(a, b)
    return a


def sturm_chain(coeffs):
    """Sturm chain of the squarefree part of an integer polynomial."""
    p0 = [Fraction(c) for c in coeffs]
    g = poly_gcd(p0, poly_deriv(p0))
    if len(g) > 1:                           # deflate repeated roots
        p0 = poly_quot(p0, g)
    chain = [p0, poly_deriv(p0)]
    while len(chain[-1]) > 1 or chain[-1][0] != 0:
        rem = poly_rem(chain[-2], chain[-1])
        chain.append([-c for c in rem])
        if len(chain[-1]) == 1 and chain[-1][0] == 0:
            break
    return chain


def poly_quot(num, den):
    """Exact polynomial quotient (assumes exact divisibility)."""
    num = [Fraction(c) for c in num]
    den = [Fraction(c) for c in den]
    out = [Fraction(0)] * (len(num) - len(den) + 1)
    while len(num) >= len(den) and any(c != 0 for c in num):
        while num and num[-1] == 0:
            num.pop()
        if len(num) < len(den):
            break
        factor = num[-1] / den[-1]
        shift = len(num) - len(den)
        out[shift] = factor
        for i, c in enumerate(den):
            num[shift + i] -= factor * c
    return out


def sign_variations(chain, x):
    signs = []
    for p in chain:
        v = poly_eval(p, x)
        if v != 0:
            signs.append(1 if v > 0 else -1)
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)


def sturm_count(chain, lo, hi):
    """Number of distinct real roots in (lo, hi]."""
    return sign_variations(chain, lo) - sign_variations(chain, hi)


def isolate_largest_root(coeffs, upper_bound=None):
    """Dyadic interval [lo, hi] with exactly one distinct root of the
    integer polynomial in (lo, hi] and none above hi.

    upper_bound must dominate every positive real root (callers pass
    1 + the max row sum of the nonnegative matrix, which dominates
    its spectral radius; the Cauchy bound 1 + max |c_i| is the
    fallback). Bisection keeps the topmost root, then refines the
    isolating interval below width 2^-20; returns (lo, hi, chain)."""
    chain = sturm_chain(coeffs)
    if upper_bound is None:
        upper_bound = 1 + max(abs(c) for c in coeffs[:-1])
    lo, hi = Fraction(0), Fraction(upper_bound)
    assert sturm_count(chain, lo, hi) >= 1
    steps = 0
    while sturm_count(chain, lo, hi) != 1:
        mid = (lo + hi) / 2
        if sturm_count(chain, mid, hi) >= 1:
            lo = mid
        else:
            hi = mid
        steps += 1
        assert steps <= 500
    while hi - lo > Fraction(1, 2 ** 20):
        mid = (lo + hi) / 2
        if sturm_count(chain, mid, hi) == 1:
            lo = mid
        else:
            hi = mid
    assert sturm_count(chain, lo, hi) == 1
    return lo, hi, chain


# ---------- primitivity ----------

def primitivity_exponent(q, cap=4096):
    """Least t <= cap with Q^t entrywise positive, or None.

    Runs on the boolean support (positivity pattern), which is exact
    for nonnegative integer matrices."""
    support = [[1 if v > 0 else 0 for v in row] for row in q]
    power = [row[:] for row in support]
    t = 1
    while t <= cap:
        if all(all(v for v in row) for row in power):
            return t
        power = [[1 if v > 0 else 0 for v in row]
                 for row in mat_mul(power, support)]
        t += 1
    return None
