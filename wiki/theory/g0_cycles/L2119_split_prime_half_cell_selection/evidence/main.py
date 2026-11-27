"""Exact split-ring sources and complete half-cell exclusion for L2119.

Integer arithmetic throughout. Explicit checks remain active under python -O.
The radius certificate follows by expanding prod(q + 1/x_i) - q**k.
"""
from itertools import combinations
from math import gcd, isqrt, comb
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(test, message):
    if not CHECKER.check(message, bool(test)):
        raise RuntimeError(message)


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[0], x[1] - y[1]


def times(x, y):
    a, b = x
    c, d = y
    return a * c - 2 * b * d, a * d + b * c + b * d


def power(x, n):
    check(n >= 0, "negative power")
    out = (1, 0)
    while n:
        if n & 1:
            out = times(out, x)
        x = times(x, x)
        n //= 2
    return out


def norm(x):
    a, b = x
    return a * a + a * b + 2 * b * b


def conjugate(x):
    a, b = x
    return a + b, -b


PI = (0, 1)
ONE = (1, 0)


def divides(d, x):
    n = norm(d)
    check(n > 0, "zero divisor")
    a, b = times(x, conjugate(d))
    return a % n == b % n == 0


def step(q, x):
    y = plus(times(q, x), ONE)
    check(y != (0, 0), "undefined zero numerator")
    e = 0
    while not y[0] & 1:
        a, b = y
        y = (a // 2 + b, -a // 2)
        e += 1
    check(e >= 1, "input outside odd domain")
    return y, e


def rho(q, w, signs=None):
    out, E = (0, 0), 0
    for i, e in enumerate(w):
        c = 1 if signs is None else signs[i]
        out = plus(times(q, out), times((c, 0), power(PI, E)))
        E += e
    return out


def verify_source(q, start, K, A):
    x, pts, w = start, [], []
    for _ in range(K):
        check(x[0] & 1, "nonunit source")
        pts.append(x)
        x, e = step(q, x)
        w.append(e)
    check(x == start and len(set(pts)) == K, "not primitive source")
    check(sum(w) == A, "wrong total")
    check(all(w != w[p:] + w[:p] for p in range(1, K) if K % p == 0),
          "word not primitive")
    t, a = K // 2, A // 2
    D = minus(power(PI, a), power(q, t))
    M = plus(power(PI, a), power(q, t))
    check(gcd(norm(D), norm(M)) == 1, "noncoprime norms")
    check(divides(times(D, M), rho(q, w)), "wrong full closure")
    h = [sum(w[(i + j) % K] for j in range(t)) - a for i in range(K)]
    H = [abs(z) for z in h]
    check(len(set(H)) > 1, "constant absolute height")
    m = [min(z, 0) for z in h]
    alpha = [w[i] + m[(i + 1) % K] - m[i] for i in range(K)]
    beta = [alpha[i] + H[(i + 1) % K] - H[i] for i in range(K)]
    check(min(alpha + beta) >= 1, "nonpositive normalized exponent")
    check(alpha[:t] == alpha[t:] and beta[:t] == beta[t:], "not half periodic")
    check(sum(alpha[:t]) == sum(beta[:t]) == a, "normalized total")
    S, U = [], []
    for i in range(K):
        v = times(power(PI, -m[i]), pts[i])
        z = times(power(PI, h[i] - m[i]), pts[(i + t) % K])
        S.append(plus(v, z))
        U.append(minus(v, z))
        check(U[-1] != (0, 0), "vanishing U")
        y, e = step(q, pts[i])
        check(divides(q, minus(times(power(PI, e), y), ONE)), "inverse")
    for i in range(K):
        j = (i + 1) % K
        check(S[(i + t) % K] == S[i], "S not periodic")
        check(U[(i + t) % K] == times((-1, 0), U[i]), "U not antiperiodic")
        check(times(power(PI, alpha[i]), S[j]) ==
              plus(times(q, S[i]), plus(ONE, power(PI, H[i]))), "S recurrence")
        sgn = 1 if h[i] >= 0 else -1
        check(times(power(PI, alpha[i]), U[j]) ==
              minus(times(q, U[i]), times((sgn, 0), minus(power(PI, H[i]), ONE))),
              "U recurrence")
    signs = [1 if z >= 0 else -1 for z in h[:t]]
    check(times(D, S[0]) == plus(rho(q, alpha[:t]),
          times(power(PI, H[0]), rho(q, beta[:t]))), "sum decomposition")
    check(times(M, U[0]) == minus(times(power(PI, H[0]), rho(q, beta[:t], signs)),
          rho(q, alpha[:t], signs)), "difference decomposition")
    print("SOURCE", q, start, K, A, "zero heights", h.count(0),
          "abs height", min(H), max(H), flush=True)


def radius(q, k, a):
    nd = norm(minus(power(PI, a), power(q, k)))
    check(nd > 0, "resonant conductor")
    # If all |x_i| >= r, |D| <= ((2r+1)^k - (2r)^k)/r^k.
    def excluded(r):
        return nd * r ** (2 * k) > ((2 * r + 1) ** k - (2 * r) ** k) ** 2
    hi = 1
    while not excluded(hi):
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if excluded(mid):
            hi = mid
        else:
            lo = mid
    check(excluded(hi), "uncertified radius")
    return hi


def census(q, B, Kmax):
    found, starts = {}, 0
    # 4N(u+v*pi)=(2u+v)^2+7v^2; enumerate exactly.
    vmax = isqrt(4 * B // 7)
    for v in range(-vmax, vmax + 1):
        s = isqrt(4 * B - 7 * v * v)
        umin, umax = (-s - v + 1) // 2, (s - v) // 2
        for u in range(umin, umax + 1):
            if not u & 1:
                continue
            z = (u, v)
            check(norm(z) <= B, "enumeration overflow")
            starts += 1
            zkey = (norm(z), u, v)
            x, E = z, 0
            for k in range(1, Kmax + 1):
                x, e = step(q, x)
                E += e
                if x == z:
                    found[z] = (k, E)
                    break
                if (norm(x), *x) < zkey:
                    break
    expected_starts = {13224: 15688, 29240: 34710}
    check(starts == expected_starts[B], "complete norm disk count")
    print("CENSUS", q, B, Kmax, "starts", starts, "cycles", sorted(found.values()), flush=True)
    return found


def exclude_levels(q, levels):
    radii = [(k, radius(q, k, 2 * k)) for k in levels]
    B = max(r * r - 1 for _, r in radii)
    found = census(q, B, max(levels))
    check(not any(k in levels and E == 2 * k for k, E in found.values()),
          "occupied target")
    print("EXACT RADII", q, radii, flush=True)


def direct_words():
    q, t, a = (-1, -1), 13, 26
    D = minus(power(PI, a), power(q, t))
    n, dc = norm(D), conjugate(D)
    terms = [[times(times(power(q, t - 1 - j), power(PI, F)), dc)
              for F in range(a)] for j in range(t)]
    terms = [[(u % n, v % n) for u, v in row] for row in terms]
    count, hits = 0, 0
    for cuts in combinations(range(1, a), t - 1):
        u, v = terms[0][0]
        for j, F in enumerate(cuts, 1):
            x, y = terms[j][F]
            u += x
            v += y
        count += 1
        if u % n == 0 and v % n == 0:
            hits += 1
    check(count == comb(a - 1, t - 1), "incomplete word census")
    check(hits == 0, "occupied direct half cell")
    print("DIRECT WORDS", count, "hits", hits, "D", D, "norm", n, flush=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sources = [((-1, -1), (5, 0), 26, 52),
               ((-1, -1), (-151, -262), 752, 1504),
               ((-1, -1), (-7, -286), 752, 1504),
               ((1, 1), (135, -32), 752, 1504),
               ((1, 1), (-469, 350), 752, 1504)]
    for row in sources:
        verify_source(*row)
    exclude_levels((-1, -1), list(range(1, 26)))
    for q in [(-1, -1), (1, 1)]:
        exclude_levels(q, [k for k in range(1, 377) if 376 % k == 0])
    direct_words()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
