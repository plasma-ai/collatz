"""Independent exact checks of clauses (i) and (ii) of L13486 and of the bound (Hb).

Route (differs from the author's): convergents are found WITHOUT using the
rank of T_m or the minor vector. For each m with 2m <= n the joint linear
system on (Q_0..Q_m, P_0..P_m) expressing 'contact at least 2m+1' is solved
by an exact integer nullspace, giving the whole space V_m. Then
  - dim V_m = 1: a convergent of degree m exists iff the generator is a
    coprime pair of degree exactly m (any convergent lies in V_m);
  - dim V_m >= 2: an exact certificate that no convergent of degree m exists
    is required: every basis vector beta has det(beta, pi_k) = 0 with the last
    convergent pi_k found (k < m), so every element of V_m is R pi_k
    (Q_k divides Q_beta since gcd(Q_k, P_k) = 1), coprime only for constant
    R, of degree k < m. If this certificate fails the case is reported.
The uniqueness assertion of clause (i) is the leg 'every dim V_m >= 2
certified free of convergents' (it fails exactly when a degenerate V_m is not
made of multiples of the last convergent, as it would be if it held a
convergent of degree m; a self-test shows the certificate can fail). Then
the other clause-(i) assertions are tested: rank T_m = m, Q proportional to
the signed minor vector,
exact contact m+m' and monomial cross determinant for consecutive
convergents, contact of the last convergent. Clause (ii) and (Hb) are tested
exactly (integer powers, no logarithms) at several slopes and at EVERY N
with m <= N <= n.

Windows: every word of length n = 1..12 (exhaustive), and structured or
random words of length 24, 40, 64 (constant, periodic, Thue-Morse,
Fibonacci, runs, periodic with defects, iid, pair words).
"""

import random
from fractions import Fraction

from flint import fmpq_poly, fmpz_mat


def prefix(word):
    s = [0]
    for b in word:
        s.append(s[-1] + b)
    return s


def joint_space(c, m):
    """Integer basis of V_m: pairs (Q, P), deg <= m, Q H - P = O(z^(2m+1))."""
    rows = []
    for t in range(2 * m + 1):
        row = [0] * (2 * m + 2)
        for k in range(min(t, m) + 1):
            row[k] = c[t - k]
        if t <= m:
            row[m + 1 + t] = -1
        rows.append(row)
    a_mat = fmpz_mat(rows)
    x_mat, nullity = a_mat.nullspace()
    basis = []
    for j in range(nullity):
        v = [int(x_mat[i, j]) for i in range(2 * m + 2)]
        # verify the solution exactly (do not trust the routine)
        for row in rows:
            assert sum(r * x for r, x in zip(row, v)) == 0
        basis.append((v[: m + 1], v[m + 1 :]))
    assert nullity == (2 * m + 2) - a_mat.rank()
    return basis


def deg(p):
    for k in range(len(p) - 1, -1, -1):
        if p[k]:
            return k
    return -1


def poly_mul(p, r):
    out = [0] * (len(p) + len(r) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(r):
                out[i + j] += x * y
    return out


def poly_sub(p, r):
    n = max(len(p), len(r))
    return [(p[i] if i < len(p) else 0) - (r[i] if i < len(r) else 0) for i in range(n)]


def cross(pi1, pi2):
    return poly_sub(poly_mul(pi1[0], pi2[1]), poly_mul(pi2[0], pi1[1]))


def exact_contact(pi, c, n):
    """Largest N <= n+1 such that Q H - P has no term below N (definition)."""
    q, p = pi
    for t in range(n + 1):
        coeff = sum(q[k] * c[t - k] for k in range(min(t, len(q) - 1) + 1))
        coeff -= p[t] if t < len(p) else 0
        if coeff:
            return t
    return n + 1


def coprime(q, p):
    g = fmpq_poly(q).gcd(fmpq_poly(p))
    return g.degree() == 0


def find_convergents(c, n, stats):
    """Return [(m, (Q, P), dimV)] for every convergent, from the definition."""
    found = []
    for m in range(n // 2 + 1):
        basis = joint_space(c, m)
        if len(basis) == 1:
            q, p = basis[0]
            if coprime(q, p) and max(deg(q), deg(p)) == m:
                assert exact_contact((q, p), c, n) >= 2 * m + 1
                found.append((m, (q, p), 1))
        else:
            stats["degenerate"] += 1
            prev = found[-1][1]
            assert deg(prev[0]) >= 0 and deg(prev[1]) >= 0
            certified = all(deg(cross(beta, prev)) < 0 for beta in basis)
            # uniqueness leg: it fails exactly when a degenerate V_m is not made of
            # multiples of the last convergent, e.g. when it holds a convergent of degree m
            stats["rec"]("uniqueness: every dim V_m >= 2 certified free of convergents", certified)
            if certified:
                stats["certified_absent"] += 1
            else:
                stats["UNCERTIFIED"] += 1
                stats["uncertified_cases"].append((list(c), m))
    return found


def minor_vector(c, m):
    rows = [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]
    out = []
    for k in range(m + 1):
        minor = [[row[j] for j in range(m + 1) if j != k] for row in rows]
        out.append((-1) ** k * int(fmpz_mat(minor).det()))
    return rows, out


def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1


def below_pow(lhs, m, expo, strict):
    """Decide lhs < m^(m/2) 2^expo (or <=) exactly; lhs >= 0 rational."""
    lhs = Fraction(lhs)
    r = Fraction(expo).denominator
    left = lhs ** (2 * r)
    right = Fraction(m) ** (m * r)
    shift = 2 * r * Fraction(expo)
    assert shift.denominator == 1
    shift = int(shift)
    if shift >= 0:
        right *= 2**shift
    else:
        left *= 2 ** (-shift)
    return left < right if strict else left <= right


def check_window(word, stats, slopes, depths):
    n = len(word)
    s = prefix(word)
    c = [2**x for x in s]
    convs = find_convergents(c, n, stats)
    rec = stats["rec"]
    # (1,1) is a convergent of degree 0
    m0, pi0, _ = convs[0]
    rec("(1,1) convergent of degree 0", m0 == 0 and pi0[0][0] == pi0[1][0] != 0)
    for m, (q, p), dim in convs[1:]:
        rows, qhat = minor_vector(c, m)
        rec("rank T_m = m at convergent degree", fmpz_mat(rows).rank() == m)
        prop = any(qhat) and all(
            q[i] * qhat[j] == q[j] * qhat[i] for i in range(m + 1) for j in range(m + 1)
        )
        rec("Q proportional to qhat (nonzero)", prop)
    contacts = [exact_contact(pi, c, n) for _, pi, _ in convs]
    for i in range(len(convs) - 1):
        m, pi, _ = convs[i]
        m2, pi2, _ = convs[i + 1]
        rec("consecutive: exact contact m+m'", contacts[i] == m + m2)
        det = cross(pi, pi2)
        mono = deg(det) == m + m2 and not any(det[: m + m2])
        rec("consecutive: det = kappa z^(m+m'), kappa != 0", mono)
    for i in range(len(convs) - 2):
        # control: a non-consecutive pair has contact below m+m'' (strictly)
        stats["ctrl_nonconsec_contact_lt"] += contacts[i] < convs[i][0] + convs[i + 2][0]
    usable = [j for j, (m, _, _) in enumerate(convs) if 2 * m + 1 <= n]
    if usable:
        j = usable[-1]
        m = convs[j][0]
        rec("last convergent: contact >= min(m+ceil(n/2), n)", contacts[j] >= min(m + (n + 1) // 2, n))
    # clause (ii) and (Hb)
    for m, (q, p), _ in convs[1:]:
        _, qhat = minor_vector(c, m)
        for rho in slopes(n, s):
            e = [s[i] - rho * i for i in range(n + 1)]
            spread = max(e) - min(e)
            e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
            size_ok = val_ok = True
            for k in range(m + 1):
                if qhat[k]:
                    size_ok &= below_pow(abs(qhat[k]), m, rho * (m * m + k) + m * e_hi, False)
                    val_ok &= v2(qhat[k]) >= rho * (m * m + k) + m * e_lo
            rec("(ii) size bound", size_ok)
            rec("(ii) 2-adic bound", val_ok)
            if rho.denominator > 3 and n > 12:
                continue  # (Hb) at every N only for slopes of small denominator on long words
            for d in depths:
                a = (3**d).bit_length() - 1 - 2
                qv = Fraction(2**a, 3**d)
                norm = sum(abs(qhat[k]) * qv**k for k in range(m + 1))
                for big_n in range(m, n + 1):
                    mu = min(v2(qhat[k]) + s[big_n - k] for k in range(m + 1) if qhat[k])
                    loc = min(e[big_n - m : big_n + 1])
                    mid = 1 + m * (e_hi - e_lo) + e[big_n] - loc
                    # h_N < 1 + (m/2) log2 m + m(E+ - E-) + e_N - min e  (sharp form)
                    rec("(Hb) sharp form, every N", below_pow(norm, m, mid - s[big_n] + mu, True))
                    # h_N < ht(m) with Delta = spread
                    rec("(Hb) h_N < ht(m), every N", below_pow(norm, m, 1 + (m + 1) * spread - s[big_n] + mu, True))


def fibonacci(n):
    w = "0"
    v = "01"
    while len(v) < n:
        w, v = v, v + w
    return [int(x) for x in v[:n]]


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(degenerate=0, certified_absent=0, UNCERTIFIED=0, uncertified_cases=[],
                 ctrl_nonconsec_contact_lt=0, rec=rec)

    # self-test: the certificate can fail. For the all-zero word of 12 blocks,
    # V_3 (dim >= 2) consists of multiples of the degree-1 convergent (1-z, 1);
    # tested against the wrong pair (1, 1) the certificate must fail.
    zero_c = [1] * 13
    v3 = joint_space(zero_c, 3)
    wrong = all(deg(cross(beta, ([1], [1]))) < 0 for beta in v3)
    right = all(deg(cross(beta, ([1, -1], [1]))) < 0 for beta in v3)
    print(f"self-test: dim V_3 = {len(v3)}; certificate vs (1,1): {wrong}; vs (1-z,1): {right}")
    assert len(v3) >= 2 and not wrong and right

    def small_slopes(n, s):
        out = {Fraction(0), Fraction(1, 2), Fraction(1)}
        if n:
            out.add(Fraction(s[n], n))
        return sorted(out)

    # exhaustive over all words with n <= 12
    for n in range(1, 13):
        for x in range(2**n):
            word = [(x >> i) & 1 for i in range(n)]
            check_window(word, stats, small_slopes, depths=(7,))
    print(f"exhaustive n<=12 done: degenerate degrees {stats['degenerate']}, "
          f"certified absent {stats['certified_absent']}, uncertified {stats['UNCERTIFIED']}")

    rng = random.Random(20261129)

    def big_slopes(n, s):
        out = set(small_slopes(n, s))
        out.update({Fraction(1, 3), Fraction(2, 3), Fraction(rng.randint(0, 97), 97)})
        return sorted(out)

    for n in (24, 40, 64):
        words = {
            "zeros": [0] * n,
            "ones": [1] * n,
            "(01)*": [i % 2 for i in range(n)],
            "(10)*": [(i + 1) % 2 for i in range(n)],
            "(001)*": [int(i % 3 == 2) for i in range(n)],
            "(011)*": [int(i % 3 != 0) for i in range(n)],
            "(00101)*": [[0, 0, 1, 0, 1][i % 5] for i in range(n)],
            "thue_morse": [bin(i).count("1") % 2 for i in range(n)],
            "fibonacci": fibonacci(n),
            "run_then_switch": [int(i >= n // 3) for i in range(n)],
            "periodic_then_tail": [int(i % 4 == 0) if i < 2 * n // 3 else rng.randint(0, 1) for i in range(n)],
        }
        for j in range(4):
            words[f"iid{j}"] = [rng.randint(0, 1) for _ in range(n)]
            eps = [rng.randint(0, 1) for _ in range(n // 2)]
            words[f"pairs{j}"] = [x for e in eps for x in ((1, 0) if e else (0, 1))]
        for j in range(2):
            per = [rng.randint(0, 1) for _ in range(rng.randint(2, 6))]
            w = [per[i % len(per)] for i in range(n)]
            for _ in range(2):
                w[rng.randrange(n)] ^= 1
            words[f"periodic_defects{j}"] = w
        for name, word in words.items():
            check_window(word, stats, big_slopes, depths=(7, 12, 20))
    print(f"all windows done: degenerate degrees {stats['degenerate']}, "
          f"certified absent {stats['certified_absent']}, uncertified {stats['UNCERTIFIED']}")
    print(f"control: non-consecutive pairs with contact < m+m'': {stats['ctrl_nonconsec_contact_lt']}")
    failed = stats["UNCERTIFIED"]
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
