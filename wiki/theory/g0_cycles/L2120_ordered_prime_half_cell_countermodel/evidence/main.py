"""Exact positive ordered number-field countermodel to enlarged half descent.

The ring is the full ring of integers of Q(pi), with pi the positive root
of F below. It is not Z. No PID or two-element-unit-group claim is made.
All computations use Python integers/Fractions, including the mod-83
irreducibility certificate, algebraic norms, and real interval bounds.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def need(x, message):
    if not CHECKER.check(message, bool(x)):
        raise RuntimeError(message)


# Ascending coefficients; F = X*g - 2, so g(pi) = 2/pi.
F = [-2, -12, -30, -40, -29, -10, -3, -8, -15, -20, -14, -6, -1, 0, 0, 0, 1]
N = len(F) - 1
ZERO = (0,) * N
ONE = (1,) + (0,) * (N - 1)
PI = (0, 1) + (0,) * (N - 2)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(x, c):
    return tuple(c * a for a in x)


def sub(x, y):
    return add(x, scale(y, -1))


def mul(x, y):
    c = [0] * (2 * N - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            c[i + j] += a * b
    for j in range(len(c) - 1, N - 1, -1):
        a = c[j]
        for i in range(N):
            c[j - N + i] -= a * F[i]
    return tuple(c[:N])


def power(x, k):
    out = ONE
    while k:
        if k & 1:
            out = mul(out, x)
        x = mul(x, x)
        k //= 2
    return out


def divpi(x):
    need(x[0] % 2 == 0, "not divisible by pi")
    return add(tuple(x[1:]) + (0,), scale(tuple(F[1:]), x[0] // 2))


def determinant(A):
    A = [list(row) for row in A]
    sign, prev = 1, 1
    for k in range(len(A) - 1):
        if not A[k][k]:
            j = next((i for i in range(k + 1, len(A)) if A[i][k]), None)
            if j is None:
                return 0
            A[k], A[j] = A[j], A[k]
            sign *= -1
        pivot = A[k][k]
        for i in range(k + 1, len(A)):
            for j in range(k + 1, len(A)):
                v = A[i][j] * pivot - A[i][k] * A[k][j]
                need(v % prev == 0, "nonexact Bareiss step")
                A[i][j] = v // prev
            A[i][k] = 0
        prev = pivot
    return sign * A[-1][-1]


def norm(x):
    cols = [mul(x, power(PI, i)) for i in range(N)]
    return determinant([[cols[j][i] for j in range(N)] for i in range(N)])


def trim(a, p):
    a = [x % p for x in a]
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def remainder(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while len(a) >= len(b) and a != [0]:
        c = a[-1] * pow(b[-1], -1, p) % p
        shift = len(a) - len(b)
        for i in range(len(b)):
            a[i + shift] -= c * b[i]
        a = trim(a, p)
    return a


def pgcd(a, b, p):
    a, b = trim(a, p), trim(b, p)
    while b != [0]:
        a, b = b, remainder(a, b, p)
    return a


def ppow(a, k, p):
    def times_mod(x, y):
        c = [0] * (len(x) + len(y) - 1)
        for i, v in enumerate(x):
            for j, w in enumerate(y):
                c[i + j] += v * w
        return remainder(c, F, p)
    out = [1]
    while k:
        if k & 1:
            out = times_mod(out, a)
        a = times_mod(a, a)
        k //= 2
    return out


def irreducible():
    # The sole prime factor of degree 16 is 2. Rabin's criterion.
    p, z = 83, [0, 1]
    for j in range(1, 17):
        z = ppow(z, p, p)
        if j in [8, 16]:
            d = z + [0] * max(0, 2 - len(z))
            d[1] -= 1
            d = trim(d, p)
            if j == 16:
                need(d == [0], "F does not divide X^(83^16)-X")
            else:
                need(len(pgcd(F, d, p)) == 1, "proper Frobenius factor")
    print("IRREDUCIBLE modulo 83: Frobenius 8,16 certificates pass")


def evaluate(c, x):
    y = 0
    for a in reversed(c):
        y = y * x + a
    return y


def rho(w):
    r, E = ZERO, 0
    for e in w:
        r = add(mul(add(PI, ONE), r), power(PI, E))
        E += e
    return r


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    irreducible()
    lo, hi = Q(189825, 100000), Q(189826, 100000)
    need(evaluate(F, lo) < 0 < evaluate(F, hi), "root not bracketed")
    signs = [1 if a > 0 else -1 for a in reversed(F) if a]
    need(sum(a != b for a, b in zip(signs, signs[1:])) == 1,
         "Descartes uniqueness not established")
    need(lo * lo > 1 + hi, "not subcritical")
    q = add(PI, ONE)
    need(norm(PI) == -2 and norm(q) == 3, "wrong prime norms")
    need(evaluate(F, -1) == 3, "wrong residue at q")
    need(evaluate([i * F[i] for i in range(1, len(F))], -1) == -34,
         "q is not the stated simple 3-adic factor")
    # Explicit first test of the same deep inverse order as 2 mod 3^k.
    root, modulus = 2, 3
    for k in range(1, 10):
        need(evaluate(F, root) % modulus == 0, "wrong 3-adic root")
        order = 2 * 3**(k - 1)
        need(pow(root, order, modulus) == 1 and pow(root, order // 2, modulus) != 1,
             "inverse root order")
        if k >= 2:
            need(pow(root, order // 3, modulus) != 1, "short 3-adic order")
        lifts = [root + j * modulus for j in range(3)
                 if evaluate(F, root + j * modulus) % (3 * modulus) == 0]
        need(len(lifts) == 1, "nonunique 3-adic lift")
        root, modulus = lifts[0], 3 * modulus
    D = sub(power(PI, 5), power(q, 3))
    M = add(power(PI, 5), power(q, 3))
    need(norm(D) == -35 and norm(M) == 9, "wrong conductor norms")
    need(gcd(norm(D), norm(M)) == 1, "noncoprime conductors")
    w = (1, 1, 1, 3, 1, 3)
    start = add(ONE, power(PI, 6))
    need(mul(mul(D, M), start) == rho(w), "wrong full fixed point")
    x, pts = start, []
    left, right = 1 + lo**6, 1 + hi**6
    intervals = []
    for e in w:
        need(x[0] % 2 == 1, "source not a pi-unit")
        pts.append(x)
        intervals.append((left, right))
        need(left > 1, "ordinary floor not retained in real embedding")
        y = add(mul(q, x), ONE)
        for _ in range(e):
            y = divpi(y)
        need(y[0] % 2 == 1, "valuation is larger than specified")
        x = y
        left, right = ((1 + lo) * left + 1) / hi**e, ((1 + hi) * right + 1) / lo**e
    need(x == start and len(set(pts)) == 6, "not primitive six-cycle")
    h = [sum(w[(i+j) % 6] for j in range(3)) - 5 for i in range(6)]
    need(h == [-2, 0, 0, 2, 0, 0], "wrong half heights")
    for i in range(6):
        U = sub(mul(power(PI, max(-h[i], 0)), pts[i]),
                mul(power(PI, max(h[i], 0)), pts[(i+3) % 6]))
        need(U != ZERO, "zero difference")
        l, r = max(-h[i], 0), max(h[i], 0)
        uleft = lo**l * intervals[i][0] - hi**r * intervals[(i+3) % 6][1]
        uright = hi**l * intervals[i][1] - lo**r * intervals[(i+3) % 6][0]
        need(-1 < uleft <= uright < 0 or 0 < uleft <= uright < 1,
             "subunit nonzero difference not certified")
        lower = (1000 * uleft).__floor__()
        upper = (1000 * uright).__ceil__()
        print("U INTERVAL", i, str(Q(lower, 1000)), str(Q(upper, 1000)))
    print("SOURCE word", w, "height", h, "norms pi,q,D,M", -2, 3, -35, 9)
    print("REAL ROOT", str(lo), str(hi), "minimum > 47",
          all(left > 47 for left, right in intervals))
    need(all(left > 47 for left, right in intervals), "source floor below 47")
    expected = [Q(-53743, 5), Q(5389, 5), Q(-6643, 5), Q(-19807, 5), Q(-139, 5), Q(-40873, 5)]
    got = []
    for cuts in combinations(range(1, 5), 2):
        c = (0,) + cuts + (5,)
        v = tuple(c[j+1] - c[j] for j in range(3))
        value_norm = Q(norm(rho(v)), norm(D))
        need(value_norm.denominator != 1, "target could be an algebraic integer")
        got.append(value_norm)
        print("EMPTY TARGET", v, "norm rho/D", str(value_norm))
    need(got == expected, "norm certificate changed")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
