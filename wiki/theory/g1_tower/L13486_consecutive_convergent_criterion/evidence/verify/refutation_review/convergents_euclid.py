"""Grader's independent check of clauses (i) and (ii) of L13486 by the Euclidean algorithm.

Route (differs from the author's rank-and-minors search and from the
reviewer's flint nullspace with a certificate): for each m with 2m <= n the
extended Euclidean algorithm over Q (own Fraction polynomial code) is run on
z^(2m+1) and H mod z^(2m+1) and stopped at the first remainder of degree
<= m. It gives a pair E_m = (t, r) with t H = r mod z^(2m+1). The program
checks that E_m has degree D <= m and contact at least 2m+1, so that the
multiples alpha E_m with deg alpha <= m - D form a subspace of V_m of
dimension m - D + 1. It computes dim V_m separately, as the nullity of the
joint linear system for (Q_0..Q_m, P_0..P_m), by its own exact integer
elimination, and requires the two dimensions to agree. Then V_m is exactly
the multiples of E_m, so a convergent of degree m exists exactly when E_m is
coprime of degree m. No theorem about the Euclidean algorithm and no
statement of the claim is used to enumerate the convergents.

Clause (i) is then tested on the convergents so found: (1, 1) at degree 0;
dim V_m = 1 at each convergent degree m >= 1 (uniqueness); rank T_m = m
there; Q proportional to the signed minor vector (own Fraction
determinants); consecutive convergents have exact contact m + m' and cross
determinant kappa z^(m+m') with kappa != 0; the last convergent with
2m+1 <= n has contact at least min(m + ceil(n/2), n). Clause (ii)'s two
bounds on the minor vector are tested exactly at slopes 0, 1/2 and 1.
Controls: degrees with rank T_m = m but no convergent (so rank m alone does
not admit a degree); non-consecutive convergents whose cross determinant is
not a monomial; degrees with dim V_m >= 2 (the degenerate case is met).

Windows: every word with 1 <= n <= 12, and 40 structured or random words
of 24 and 40 blocks.
"""

import random
from fractions import Fraction
from math import gcd


def trim(p):
    """Drop trailing zero coefficients."""
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def deg(p):
    """Return the degree of a coefficient list (-1 for zero)."""
    return len(trim(p)) - 1


def p_sub(a, b):
    """Return a - b."""
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def p_mul(a, b):
    """Return a b."""
    a, b = trim(a), trim(b)
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return trim(out)


def p_divmod(a, b):
    """Return the quotient and remainder of a by b over Q."""
    a, b = trim([Fraction(x) for x in a]), trim([Fraction(x) for x in b])
    quot = [Fraction(0)] * max(len(a) - len(b) + 1, 0)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        coef = a[-1] / b[-1]
        quot[shift] = coef
        for i, x in enumerate(b):
            a[i + shift] -= coef * x
        assert a[-1] == 0
        a = trim(a)
    return trim(quot), a


def p_gcd(a, b):
    """Return a gcd of a and b over Q (not normalized)."""
    a, b = trim(a), trim(b)
    while b:
        a, b = b, p_divmod(a, b)[1]
    return a


def primitive(t, r):
    """Scale a rational pair to coprime integer coefficients."""
    coeffs = [Fraction(x) for x in t + r]
    den = 1
    for x in coeffs:
        den = den * x.denominator // gcd(den, x.denominator)
    t = [int(Fraction(x) * den) for x in t]
    r = [int(Fraction(x) * den) for x in r]
    g = 0
    for x in t + r:
        g = gcd(g, x)
    return [x // g for x in t], [x // g for x in r]


def euclid_pair(c, m):
    """Run the extended Euclidean algorithm on z^(2m+1) and H mod z^(2m+1)."""
    k = 2 * m + 1
    r_prev = [Fraction(0)] * k + [Fraction(1)]
    r_cur = trim([Fraction(x) for x in c[:k]])
    t_prev, t_cur = [], [Fraction(1)]
    while deg(r_cur) > m:
        quot, rem = p_divmod(r_prev, r_cur)
        r_prev, r_cur = r_cur, rem
        t_prev, t_cur = t_cur, p_sub(t_prev, p_mul(quot, t_cur))
    return primitive(trim(t_cur), trim(r_cur))


def exact_contact(q, p, c, n):
    """Return the largest N <= n+1 with no term of Q H - P below N."""
    for t in range(n + 1):
        coeff = sum(q[k] * c[t - k] for k in range(min(t, len(q) - 1) + 1))
        coeff -= p[t] if t < len(p) else 0
        if coeff:
            return t
    return n + 1


def rank_int(rows):
    """Return the rank over Q of an integer matrix, by exact row reduction."""
    a = [list(row) for row in rows]
    rank = 0
    ncols = len(a[0]) if a else 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        p = a[rank][col]
        for i in range(rank + 1, len(a)):
            f = a[i][col]
            if f:
                row = [x * p - y * f for x, y in zip(a[i], a[rank])]
                g = 0
                for x in row:
                    g = gcd(g, x)
                a[i] = [x // g for x in row] if g > 1 else row
        rank += 1
    return rank


def det_frac(mat):
    """Return the determinant of a square integer matrix, by Fraction elimination."""
    a = [[Fraction(x) for x in row] for row in mat]
    n = len(a)
    result = Fraction(1)
    for col in range(n):
        piv = next((i for i in range(col, n) if a[i][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            result = -result
        p = a[col][col]
        result *= p
        for i in range(col + 1, n):
            f = a[i][col] / p
            if f:
                for j in range(col, n):
                    a[i][j] -= f * a[col][j]
    assert result.denominator == 1
    return int(result)


def joint_nullity(c, m):
    """Return dim V_m from the joint system on (Q_0..Q_m, P_0..P_m)."""
    rows = []
    for t in range(2 * m + 1):
        row = [0] * (2 * m + 2)
        for k in range(min(t, m) + 1):
            row[k] = c[t - k]
        if t <= m:
            row[m + 1 + t] = -1
        rows.append(row)
    return 2 * m + 2 - rank_int(rows)


def t_matrix(c, m):
    """Return T_m = (c_(r-k)), m+1 <= r <= 2m, 0 <= k <= m."""
    return [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]


def minor_vector(c, m):
    """Return qhat_k = (-1)^k det(T_m without column k)."""
    rows = t_matrix(c, m)
    return [
        (-1) ** k * det_frac([[row[j] for j in range(m + 1) if j != k] for row in rows])
        for k in range(m + 1)
    ]


def v2(x):
    """Return the 2-adic valuation of a nonzero integer."""
    x = abs(x)
    return (x & -x).bit_length() - 1


def convergents(c, n, rec, stats, top=None):
    """Return [(m, Q, P, dimV, rank)] for every convergent with m <= top."""
    out = []
    top = n // 2 if top is None else top
    for m in range(top + 1):
        q, p = euclid_pair(c, m)
        big_d = max(deg(q), deg(p))
        rec("EEA pair: degree <= m and contact >= 2m+1",
            big_d <= m and exact_contact(q, p, c, n) >= 2 * m + 1)
        dim = joint_nullity(c, m)
        rec("dim V_m = m - D + 1 (V_m is the multiples of the EEA pair)", dim == m - big_d + 1)
        stats["degenerate_dim"] += dim >= 2
        rank = rank_int(t_matrix(c, m)) if m else 0
        if deg(p_gcd(q, p)) == 0 and big_d == m:
            out.append((m, q, p, dim, rank))
        else:
            stats["absent"] += 1
            stats["rank_m_no_conv"] += m >= 1 and rank == m
    return out


def check_window(word, rec, stats):
    """Run every leg on one window."""
    n = len(word)
    s = [0]
    for b in word:
        s.append(s[-1] + b)
    c = [2**x for x in s]
    convs = convergents(c, n, rec, stats)
    stats["windows"] += 1
    stats["convergents"] += len(convs)
    m0, q0, p0, _, _ = convs[0]
    rec("(1, 1) is the convergent of degree 0", m0 == 0 and q0 == p0 and len(q0) == 1)
    for m, q, p, dim, rank in convs[1:]:
        rec("uniqueness: dim V_m = 1 at a convergent degree", dim == 1)
        rec("rank T_m = m at a convergent degree", rank == m)
        qhat = minor_vector(c, m)
        qq = q + [0] * (m + 1 - len(q))
        rec("Q proportional to the minor vector (nonzero)",
            any(qhat) and all(qq[i] * qhat[j] == qq[j] * qhat[i]
                              for i in range(m + 1) for j in range(m + 1)))
        for rho in (Fraction(0), Fraction(1, 2), Fraction(1)):
            e = [s[i] - rho * i for i in range(n + 1)]
            e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
            size_ok = val_ok = True
            for k in range(m + 1):
                if qhat[k] == 0:
                    continue
                two_x = 2 * (rho * (m * m + k) + m * e_hi)
                assert two_x.denominator == 1
                two_x = int(two_x)
                left = qhat[k] ** 2 * 2 ** max(0, -two_x)
                right = m**m * 2 ** max(0, two_x)
                size_ok &= left <= right
                val_ok &= v2(qhat[k]) >= rho * (m * m + k) + m * e_lo
            rec("(ii) size bound on the minor vector", size_ok)
            rec("(ii) 2-adic bound on the minor vector", val_ok)
    contacts = [exact_contact(q, p, c, n) for _, q, p, _, _ in convs]
    for i in range(len(convs) - 1):
        m, q, p = convs[i][:3]
        m2, q2, p2 = convs[i + 1][:3]
        rec("consecutive: exact contact m + m'", contacts[i] == m + m2)
        det = p_sub(p_mul(q, p2), p_mul(q2, p))
        rec("consecutive: cross determinant kappa z^(m+m'), kappa != 0",
            deg(det) == m + m2 and not any(det[: m + m2]))
    for i in range(len(convs) - 2):
        m, q, p = convs[i][:3]
        q3, p3 = convs[i + 2][1:3]
        det = p_sub(p_mul(q, p3), p_mul(q3, p))
        stats["nonconsecutive_not_monomial"] += sum(1 for x in det if x) > 1
    usable = [i for i, cv in enumerate(convs) if 2 * cv[0] + 1 <= n]
    i = usable[-1]
    rec("last convergent: contact >= min(m + ceil(n/2), n)",
        contacts[i] >= min(convs[i][0] + (n + 1) // 2, n))


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(windows=0, convergents=0, absent=0, degenerate_dim=0,
                 rank_m_no_conv=0, nonconsecutive_not_monomial=0)
    for n in range(1, 13):
        for x in range(2**n):
            check_window([(x >> i) & 1 for i in range(n)], rec, stats)
    print(f"exhaustive n <= 12: {stats['windows']} windows, {stats['convergents']} convergents, "
          f"{stats['absent']} degrees without a convergent")
    rng = random.Random(1348629)
    for n in (24, 40):
        words = [[0] * n, [1] * n, [i % 2 for i in range(n)],
                 [bin(i).count("1") % 2 for i in range(n)],
                 [int(i % 4 == 0) for i in range(n)], [int(i >= n // 3) for i in range(n)]]
        for _ in range(6):
            words.append([rng.randint(0, 1) for _ in range(n)])
            eps = [rng.randint(0, 1) for _ in range(n // 2)]
            words.append([x for e in eps for x in ((1, 0) if e else (0, 1))])
        for _ in range(2):
            per = [rng.randint(0, 1) for _ in range(rng.randint(2, 6))]
            w = [per[i % len(per)] for i in range(n)]
            w[rng.randrange(n // 2, n)] ^= 1
            words.append(w)
        for word in words:
            check_window(word, rec, stats)
    print(f"all: {stats['windows']} windows, {stats['convergents']} convergents, "
          f"{stats['absent']} degrees without a convergent, {stats['degenerate_dim']} degrees with dim V_m >= 2")
    print(f"control: degrees with rank T_m = m but no convergent: {stats['rank_m_no_conv']}")
    print(f"control: non-consecutive pairs with a non-monomial cross determinant: "
          f"{stats['nonconsecutive_not_monomial']}")
    failed = 0
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
