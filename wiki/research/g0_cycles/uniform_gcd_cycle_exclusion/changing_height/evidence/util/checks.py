"""Exact checks for changing-height folds and their arithmetic scope.

Shared by the claim entry points and the research evidence entry point.
Integer and Fraction arithmetic; SymPy computes exact resultants only.
Every required word and carry table is included here.
"""

from __future__ import annotations

import random
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

import sympy

from tools import Checker

checker = Checker(quiet=True)

def require(ok: bool, label: str) -> None:
    """Keep every obligation active under optimized Python."""
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def rho(w: list[int]) -> int:
    """Numerator of the first rotation of a positive odd-step word."""
    n = a = 0
    for e in w:
        n = 3 * n + 2**a
        a += e
    return n


def rotations(w: list[int], d: int = 1) -> list[F]:
    """Rational cycle values of x -> (3x+d)/2^e along w."""
    k, a = len(w), sum(w)
    delta = 2**a - 3**k
    return [F(d * rho(w[i:] + w[:i]), delta) for i in range(k)]


def odd(n: int) -> int:
    """Odd part of a nonzero integer."""
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    return n


def heights(w: list[int]) -> list[int]:
    """Half-arc discrepancies h_q of an even-even word."""
    t, a = len(w) // 2, sum(w) // 2
    ww = w + w
    return [sum(ww[q : q + t]) - a for q in range(2 * t)]


def cumulative(w: list[int]) -> list[int]:
    """E_j for 0<=j<=3t-1 with E_{j+2t}=E_j+2a."""
    t, a = len(w) // 2, sum(w) // 2
    e = [0]
    for x in w + w:
        e.append(e[-1] + x)
    return e[: 4 * t]


def solve(m: list[list[F]], y: list[F]) -> list[F] | None:
    """Exact Gauss-Jordan solve; None when singular."""
    n = len(m)
    a = [row[:] + [y[i]] for i, row in enumerate(m)]
    for c in range(n):
        p = next((i for i in range(c, n) if a[i][c] != 0), None)
        if p is None:
            return None
        a[c], a[p] = a[p], a[c]
        inv = 1 / a[c][c]
        a[c] = [x * inv for x in a[c]]
        for i in range(n):
            if i != c and a[i][c] != 0:
                f = a[i][c]
                a[i] = [x - f * z for x, z in zip(a[i], a[c], strict=True)]
    return [a[i][n] for i in range(n)]


def det(m: list[list[F]]) -> F:
    """Exact determinant."""
    n = len(m)
    a = [r[:] for r in m]
    out = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if a[i][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            a[c], a[p] = a[p], a[c]
            out = -out
        out *= a[c][c]
        for i in range(c + 1, n):
            f = a[i][c] / a[c][c]
            a[i] = [x - f * z for x, z in zip(a[i], a[c], strict=True)]
    return out


def hankel(w: list[int], sign: int = 1) -> list[list[F]]:
    """H_{k,q}=G_{q+k}, G_j=2^{E_j}(1+sign*2^{h_j})."""
    t = len(w) // 2
    e, hs = cumulative(w), heights(w)
    g = [F(2) ** e[j] * (1 + sign * F(2) ** hs[j % (2 * t)]) for j in range(2 * t - 1)]
    return [[g[q + k] for q in range(t)] for k in range(t)]


def fold(w: list[int], v_cum: list[int]) -> list[F] | None:
    """Normalized constant-forcing weights pi on all 2t phases, or None."""
    t = len(w) // 2
    u = solve(hankel(w), [F(2) ** v_cum[k] for k in range(t)])
    if u is None:
        return None
    e, hs = cumulative(w), heights(w)
    pi = [F(0)] * (2 * t)
    for q in range(t):
        pi[q] = u[q] * F(2) ** e[q]
        pi[q + t] = pi[q] * F(2) ** hs[q]
    return pi


def weight_den(pi: list[F]) -> int:
    """Least common odd denominator of the weights."""
    d = 1
    for x in pi:
        o = odd(x.denominator)
        d = d * o // gcd(d, o)
    return d


def check_fold(w: list[int], v_cum: list[int], pi: list[F], d: int = 1) -> None:
    """Every target phase is the literal rational cycle of v."""
    t = len(w) // 2
    xs = rotations(w, d)
    e = cumulative(w)
    v = [v_cum[k + 1] - v_cum[k] for k in range(t)]
    zs = rotations(v, d)
    for k in range(t + 1):
        vk = v_cum[k] if k < t else sum(w) // 2
        z = sum(
            pi[q] * F(2) ** (e[q + k] - e[q] - vk) * xs[(q + k) % (2 * t)]
            for q in range(2 * t)
        )
        require(z == zs[k % t], 'Hankel fold is the literal target cycle')


def all_cum(t: int, a: int):
    """All strictly increasing profiles 0=V_0<...<V_t=a."""
    for cuts in combinations(range(1, a), t - 1):
        yield [0, *cuts, a]


def words(k: int, total: int):
    """All positive words of length k and the given total."""
    for cuts in combinations(range(1, total), k - 1):
        c = (0, *cuts, total)
        yield [c[i + 1] - c[i] for i in range(k)]


def literal(v: list[int], d0: list[int], d1: list[int]) -> list[int]:
    """Two-copy unit witness from its carry data (as in L1067)."""
    t = len(v)
    return [
        x + ds[i + 1] - ds[i] + ((1 - 2 * b) if i == t - 1 else 0)
        for b, ds in enumerate((d0, d1))
        for i, x in enumerate(v)
    ]


def l1072() -> None:
    """Hankel form, resultant determinant, zero-excursion recovery."""
    x = sympy.symbols('X')
    rng = random.Random(1072)
    for t, a in ((3, 5), (4, 7), (5, 8)):
        pool = list(words(2 * t, 2 * a))
        for w in rng.sample(pool, 40):
            e = cumulative(w)
            r = sum(2 ** e[j] * x ** (2 * t - 1 - j) for j in range(2 * t))
            res = int(sympy.resultant(x**t - 2**a, r, x))
            dh = det(hankel(w))
            require(abs(dh) * 2 ** (a * t) == abs(res), 'absolute determinant-resultant identity')
            for v_cum in list(all_cum(t, a))[:5]:
                pi = fold(w, v_cum)
                require(pi is not None, 'nonsingular sample')
                check_fold(w, v_cum, pi)
    w = [1, 1, 1, 1, 7, 1, 1, 1, 1, 1]
    hs = heights(w)
    require(all(abs(h) == 3 for h in hs), 'constant-magnitude example')
    e = cumulative(w)
    v_cum = [e[k] + (hs[k] - hs[0]) // 2 for k in range(5)] + [8]
    pi = fold(w, v_cum)
    require(pi == [F(1, 9), 0, 0, 0, 0, F(8, 9), 0, 0, 0, 0], 'L1071 pair support')
    check_fold(w, v_cum, pi)
    require(rotations([1, 1, 1, 1, 4])[0] == F(211, 13), 'L1071 target recovered')


def l1073() -> None:
    """Left kernel at conductor primes and the exact equivalence."""
    cases = 0
    for t, a in ((3, 5), (4, 7), (5, 8)):
        dd = 2**a - 3**t
        primes = list(sympy.factorint(dd))
        for w in words(2 * t, 2 * a):
            if rho(w) % dd:
                continue
            h = hankel(w)
            dh = det(h)
            for p in primes:
                lam = [3 ** (t - 1 - k) for k in range(t)]
                for q in range(t):
                    s = sum(lam[k] * h[k][q] for k in range(t))
                    require(s.numerator % p == 0, 'lambda is a left null vector mod l')
                require(dh.numerator % p == 0, 'l divides det H')
            simple = all(dh.numerator % (p * p) for p in primes)
            for v_cum in all_cum(t, a):
                pi = fold(w, v_cum)
                require(pi is not None, 'declared local sample nonsingular')
                dv = weight_den(pi)
                v = [v_cum[k + 1] - v_cum[k] for k in range(t)]
                for p in primes:
                    if dv % p:
                        require(rho(v) % p == 0, 'l-integral weights force l | rho(v)')
                    if simple:
                        require((dv % p != 0) == (rho(v) % p == 0), 'exact equivalence')
                    cases += 1
    require(cases == 15206, 'complete D-integral case count')
    print('L1073 cases:', cases)


def l1075() -> None:
    """Complete short cycles of x -> (3x+59)/2^e and every fold failing at 5."""
    d = 59
    found = set()
    for k in range(1, 7):
        for total in range(k, 6 * k):
            den = 2**total - 3**k
            if den <= 0:
                continue
            for w in words(k, total):
                if (d * rho(w)) % den:
                    continue
                if any(w == w[p:] + w[:p] for p in range(1, k) if k % p == 0):
                    continue
                found.add(min(tuple(w[i:] + w[:i]) for i in range(k)))
    expected = {
        (2,),
        (1, 1, 1, 1, 1, 5),
        (1, 1, 1, 2, 1, 4),
        (1, 1, 1, 3, 1, 3),
        (1, 1, 1, 4, 1, 2),
        (1, 1, 2, 2, 2, 2),
        (1, 2, 1, 2, 1, 3),
    }
    require(found == expected, 'complete 3x+59 cycles of odd period at most six')
    require([rho(v) for v in words(3, 5)] == [19, 23, 31, 29, 37, 49], 'half numerators')
    require(all(rho(v) % 5 for v in words(3, 5)), 'no half word divisible by 5')
    profiles = []
    for w in sorted(expected - {(2,)}):
        w = list(w)
        xs = rotations(w, d)
        require(all(x.denominator == 1 and x > 0 for x in xs), 'actual 3x+59 cycle')
        profiles.append(tuple(abs(h) for h in heights(w)[:3]))
        for v_cum in all_cum(3, 5):
            pi = fold(w, v_cum)
            require(weight_den(pi) % 5 == 0, 'every fold has 5 in its denominator')
            check_fold(w, v_cum, pi, d)
    require(
        profiles == [(2, 2, 2), (2, 1, 1), (2, 0, 0), (2, 1, 1), (1, 0, 1), (1, 0, 1)],
        'profiles include constant H=2 and a single excursion',
    )


def l1076() -> None:
    """Odd last height change: c is not 3-integral or is divisible by 3."""
    count = 0
    for h in range(-4, 6):
        for n in range(2, 7):
            for e in product(range(1, 5), repeat=n):
                for delta in (-3, -1, 1, 3):
                    f = list(e)
                    f[0] += -delta
                    f[-1] += delta
                    if min(f) < 1:
                        continue
                    c = (F(rho(list(e))) + F(2) ** h * rho(f)) / (1 + F(2) ** h)
                    if h % 2:
                        require(c.denominator % 3 == 0, 'odd h: c not 3-integral')
                    else:
                        require(c.numerator % 3 == 0, 'even h: 3 divides c')
                    require(decode(c, n, sum(e)) is None, 'no literal replacement block')
                    count += 1
    print('L1076 blocks:', count)


W1016 = [2, 1, 2, 1, 2, 1, 4, 2, 1, 3, 1, 1, 1, 1, 1, 1, 1, 2, 3, 1]


W915 = literal(
    [1, 2, 2, 1, 2, 2, 1, 2, 2],
    [0, 2, 1, 0, 1, 0, 0, 0, 1, 0],
    [0, 2, 1, 2, 2, 1, 0, 0, 0, 0],
)


W2337 = literal(
    [1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2],
    [0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0],
)


C1 = [
    [1, 1, 1, 1, 1, 5],
    [1, 1, 1, 2, 1, 4],
    [1, 1, 1, 3, 1, 3],
    [1, 1, 1, 4, 1, 2],
    [1, 1, 2, 2, 2, 2],
    [1, 2, 1, 2, 1, 3],
]


def decode(c, n, total):
    """Recover n-1 letters from rho, then the last letter from the total."""
    if c.denominator != 1:
        return None
    c, u = c.numerator, []
    for left in range(n, 1, -1):
        rem = c - 3 ** (left - 1)
        if rem <= 0:
            return None
        e = (rem & -rem).bit_length() - 1
        if e < 1:
            return None
        u.append(e)
        c = rem >> e
    if c != 1 or total <= sum(u):
        return None
    u.append(total - sum(u))
    return u


def check_decoder():
    count = 0
    for n in range(1, 7):
        for total in range(n, n + 7):
            for cuts in combinations(range(1, total), n - 1):
                c = (0, *cuts, total)
                w = [c[j + 1] - c[j] for j in range(n)]
                require(decode(F(rho(w)), n, total) == w, 'decoder round trip')
                count += 1
    print('decoder positive controls', count)


def block_tests():
    for label, w in [('10,16', W1016), ('9,15', W915), ('23,37', W2337)]:
        k, t = len(w), len(w) // 2
        hs, ww = heights(w), w * 3
        count = oddlast = 0
        hits = []
        for start in range(k):
            for n in range(1, t + 1):
                end = start + n
                h = hs[start]
                if hs[end % k] != h:
                    continue
                if all(abs(hs[(start + i) % k]) == abs(h) for i in range(n + 1)):
                    continue
                e, f = ww[start:end], ww[start + t:end + t]
                c = (rho(e) + F(2) ** h * rho(f)) / (1 + F(2) ** h)
                u = decode(c, n, sum(e))
                count += 1
                oddlast += (h - hs[(end - 1) % k]) % 2
                if u is not None:
                    require(rho(u) == c and sum(u) == sum(e), 'replacement exact')
                    hits.append((start, n, h, u))
        print('replacement blocks', label, 'count', count, 'odd last', oddlast, 'hits', hits)
        half_hits = []
        for start in range(t):
            p = ww[start:start + t]
            q = ww[start + t:start + 2 * t]
            h = hs[start]
            c = (rho(p) + F(2) ** h * rho(q)) / (1 + F(2) ** h)
            v = decode(c, t, sum(w) // 2)
            if v is not None:
                half_hits.append((start, v))
        print('complete half-block decoder', label, 'cuts', t, 'hits', half_hits)
        require(not half_hits, 'fixtures defeat all-cut half-block coverage over rational words')


def control_crossings():
    for w in C1:
        _, xs = cycle(w)
        hs = heights(w)
        rs = [xs[i] - F(2) ** hs[i] * xs[(i + 3) % 6] for i in range(6)]
        cs = []
        for i, r in enumerate(rs):
            if r > 0 > rs[(i + 1) % 6]:
                bound = (F(2) ** hs[i] - 1) / 3
                require(0 < r < bound <= 1, 'forcing-one exclusion')
                require((59 * r).denominator == 1 and 0 < 59 * r < 59 * bound, 'forcing-59 control')
                cs.append((i, hs[i], str(r), str(59 * r)))
        require(cs, 'crossing exists')
        print('C1 crossing phase,h,R,R59', w, cs)


def dyadic(n):
    n = abs(n)
    return n > 0 and n & (n - 1) == 0


def determinant_strata():
    hits = []
    cases = 0
    for h in range(9):
        for a in range(2, 25):
            for e in range(1, a):
                # Four-letter realization with h0=h, h1=h+1.
                w = [e, a + h - e, e + 1, a - h - e - 1]
                if min(w) < 1:
                    continue
                val = 2 ** a * (1 + 2 ** h) ** 2 - 2 ** (2 * e) * (1 + 2 ** (h + 1)) ** 2
                predicted = (h == 1 and a == 2 * e) or (h == 0 and a in (2 * e + 1, 2 * e - 2))
                require(dyadic(val) == predicted, 'adjacent-profile classification')
                require(heights(w)[:2] == [h, h + 1], 'profile realization')
                cases += 1
                if dyadic(val):
                    hits.append((h, a, e))
    print('adjacent-profile S-unit determinant:', cases, 'cases;', len(hits), 'hits; first', hits[:12])


def odd_step(x):
    r = 3 * x + 1
    e = (r & -r).bit_length() - 1
    return r >> e, e


def padded_excursion():
    # H=3, one adjacent up/down excursion, two equal-height padding steps.
    # The target exponents are literal, not the average at intermediate phases.
    count = 0
    for u in range(1, 9):
        for z in range(2, 10):
            e = [u, 4, 1, z]
            f = [u + 1, 3, 1, z]
            v = [u, 3, 3, z - 1]
            c = F(rho(e) + 8 * rho(f), 9)
            require(c == rho(v), 'padded excursion numerator identity')
            require(sum(e) == sum(f) == sum(v), 'padded excursion slope identity')
            require(decode(c, 4, sum(e)) == v, 'padded excursion decodes')
            count += 1
    print('padded H=3 excursion identity checked:', count)
    xs, ys = [3395], [209]
    for e, f in zip([1, 4, 1, 2], [2, 3, 1, 2]):
        xx, ee = odd_step(xs[-1])
        yy, ff = odd_step(ys[-1])
        require((ee, ff) == (e, f), 'actual integer excursion letters')
        xs.append(xx)
        ys.append(yy)
    zs = [
        F(xs[0] + 8 * ys[0], 9),
        F(xs[1] + 16 * ys[1], 9),
        F(2 * xs[2] + 16 * ys[2] - 1, 9),
        F(xs[3] + 8 * ys[3] - 3, 18),
        F(xs[4] + 8 * ys[4], 9),
    ]
    require(zs == [563, 845, 317, 119, 179], 'affine corrected integer path')
    for z0, z1, v in zip(zs, zs[1:], [1, 3, 3, 1]):
        require((3 * z0 + 1) == 2 ** v * z1, 'corrected literal step')
    print('integer padded excursion', list(zip(xs, ys)), '->', list(map(int, zs)))
    for u in range(1, 5):
        for v in range(2, 6):
            for b in range(3, 7):
                e, f = [u, v, 1, 1, b], [u + 1, v - 1, 1, 1, b]
                target = [u, 1, v - 1, 4, b - 2]
                require(F(rho(e) + 2 * rho(f), 3) == rho(target), 'padded H=1 identity')
                require(sum(e) == sum(f) == sum(target), 'H=1 total')
    print('padded H=1 identity checked: 64 cases')
    for u in range(1, 4):
        for z in range(2, 5):
            for b in ([], [1], [2], [1, 2], [2, 1, 3]):
                p = [u, 4, 1, z] + b + [7]
                q = [u + 1, 3, 1, z] + b + [1]
                v = [u, 3, 3, z - 1] + b + [4]
                require(rho(p) + 8 * rho(q) == 9 * rho(v), 'general global template concatenation')
                w = p + q
                require(sum(abs(h) == 4 for h in heights(w)) == 2, 'two exceptional height positions')
                require(all(w != w[i:] + w[:i] for i in range(1, len(w))), 'template primitive')
    for r in range(3, 7):
        p = [1, 4, 1, 2] + [1] * r + [7]
        q = [2, 3, 1, 2] + [1] * r + [1]
        v = [1, 3, 3, 1] + [1] * r + [4]
        w = p + q
        t, a = len(p), sum(v)
        require(len(q) == t and sum(w) == 2 * a and 2 ** a > 3 ** t and a < 2 * t, 'nontrivial positive cell')
        require(len(set(map(abs, heights(w)))) > 1, 'not constant magnitude')
        _, xs = cycle(w)
        _, ys = cycle(v)
        require(F(xs[0] + 8 * xs[t], 9) == ys[0], 'assembled half fold')
        require((rho(p) + 8 * rho(q)) == 9 * rho(v), 'whole half-intercept identity')
        print('assembled padded example t,a', (t, a), 'r', r, 'z0', ys[0], 'minimum source', min(xs), 'D,M residues', rho(w) % (2 ** a - 3 ** t), rho(w) % (2 ** a + 3 ** t))
        if r == 6:
            base_heights = heights(w)
            for copies in (2, 3, 5):
                repeated = w * copies
                repeated_heights = heights(repeated)
                _, rep_values = cycle(repeated)
                require(rep_values == xs * copies, 'repeated source has same primitive orbit')
                if copies % 2 == 0:
                    require(set(repeated_heights) == {0}, 'even repetition does not activate fold')
                else:
                    require(repeated_heights == base_heights * copies, 'odd repeated height profile')
                    _, rep_target = cycle(v * copies)
                    require(rep_target == ys * copies, 'target primitive-period bound survives repetition')


def no_all_one_padding():
    for n in range(2, 41):
        e, f = [1, 2] + [1] * (n - 2), [2, 1] + [1] * (n - 2)
        for h in (1, 2, 3, 4):
            c = F(rho(e) + 2 ** h * rho(f), 1 + 2 ** h)
            require(rho(e) < c < rho(f), 'strictly between the top adjacent numerators')
            require(decode(c, n, n + 1) is None, 'no all-one padding')
            for j in range(1, n):
                w = [1] * n
                w[j] = 2
                require(rho(w) <= rho(e), 'all other literal numerators lie below')
    xs, ys = [347], [41]
    for ee, ff in zip([1, 2, 1, 1], [2, 1, 1, 1]):
        x, e = odd_step(xs[-1])
        y, f = odd_step(ys[-1])
        require((e, f) == (ee, ff), 'integer negative control exponents')
        xs.append(x)
        ys.append(y)
    require(F(xs[0] + 8 * ys[0], 9) == 75, 'integer averaged start')
    require(F(xs[-1] + 8 * ys[-1], 9) == 193, 'integer averaged end')
    require(2 ** 5 * 193 == 3 ** 4 * 75 + 101, 'forbidden block intercept')
    require(decode(F(101), 4, 5) is None, 'integer endpoint repair still fails')
    print('all-one padding obstruction checked through n=40; integer pairs', list(zip(xs, ys)), 'average endpoints 75 -> 193, intercept 101')


def retained_rule_scope():
    def matches(h, e, f):
        if h < 0:
            h, e, f = -h, f, e
        h3 = h == 3 and len(e) >= 4 and e[1:3] == [4, 1] and e[3] >= 2 and f[:4] == [e[0] + 1, 3, 1, e[3]]
        h1 = h == 1 and len(e) >= 5 and e[1] >= 2 and e[2:4] == [1, 1] and e[4] >= 3 and f[:5] == [e[0] + 1, e[1] - 1, 1, 1, e[4]]
        return h3, h1
    for label, w in [('10,16', W1016), ('9,15', W915), ('23,37', W2337)]:
        hs, t, ww = heights(w), len(w) // 2, w * 3
        found = [(i, matches(hs[i], ww[i:i + 5], ww[i + t:i + t + 5])) for i in range(len(w))]
        require(not any(any(z) for _, z in found), 'named fixtures outside new block templates')
        print('new H=3/H=1 template occurrences', label, 'zero')
    xs, ys, hs, es, fs = [329], [41], [3], [], []
    for _ in range(6):
        x, e = odd_step(xs[-1])
        y, f = odd_step(ys[-1])
        xs.append(x)
        ys.append(y)
        es.append(e)
        fs.append(f)
        hs.append(hs[-1] + f - e)
    require(hs == [3, 3, 3, 3, 1, 0, -1], 'retained local height list')
    require(not any(any(matches(hs[i], es[i:], fs[i:])) for i in range(6)), 'retained local pair outside new templates')
    print('retained (329,41) local failure: neither new template applies')


def denominator_controls():
    # Compute the explicit word directly from its exponents.
    w = [3, 2, 1, 1, 1, 1, 4, 1, 1]
    D, xs = cycle(w)
    require(D == 13085 and primitive_length(w) == 9, 'source cell and primitivity')
    require(min(xs) > 3 and {x.denominator for x in xs} == {2617}, 'source rational domain')
    require(2617 == 32 ** 2 + 32 * 27 + 27 ** 2, 'cyclotomic source denominator')
    for r, total in [(3, 5), (6, 10)]:
        d = 2 ** total - 3 ** r
        require(gcd(d, 2617) == 1, 'coprime shorter conductor')
        targets = [(v, rho(v)) for v in words(r, total)]
        require(len(targets) == (6 if r == 3 else 126), 'complete word count')
        require(all(n % d != 0 for _, n in targets), 'no shorter integer target in this cell')
        require(all(2617 % F(n, d).denominator != 0 for _, n in targets), 'no S-unit affine target at either eligible period')
        print('same-slope target cell', (r, total), 'complete targets', len(targets), 'affine matches 0')
    print('rational denominator fixture:', w, 'minimum', str(min(xs)), 'denominator 2617')

    # Independent check of the all-period maximum control. Every
    # denominator dividing q is represented by an odd numerator over q.
    q, bound = 2617, 21209
    c = [1, 2, 1, 2, 2, 1, 2, 2, 2]
    _, cs = cycle(c)
    numerators = [10339, 16817, 13267, 21209, 16561, 13075, 20921, 16345, 12913]
    require(cs == [F(n, q) for n in numerators], 'terminal rational fixture')
    require(primitive_length(c) == 9 and max(cs) == F(bound, q), 'primitive source maximum')
    next_state = {}
    for n in range(1, bound, 2):
        y = 3 * n + q
        next_state[n] = y >> ((y & -y).bit_length() - 1)
    require(len(next_state) == 10604, 'complete odd numerator graph')
    outcomes, distance, cycles = {}, {}, set()
    for start in next_state:
        n, path, positions = start, [], {}
        while n in next_state and n not in outcomes and n not in positions:
            positions[n] = len(path)
            path.append(n)
            n = next_state[n]
        if n in positions:
            loop = path[positions[n]:]
            cycles.add(tuple(sorted(loop)))
            for v in loop:
                outcomes[v], distance[v] = 'cycle', 0
            path = path[:positions[n]]
        elif n not in next_state:
            outcomes[n], distance[n] = 'exit', 0
        for v in reversed(path):
            outcomes[v] = outcomes[next_state[v]]
            distance[v] = distance[next_state[v]] + 1
    require(cycles == {(q,)}, 'only trivial cycle below source maximum')
    exit_rank = max(distance[n] for n in next_state if outcomes[n] == 'exit')
    require(exit_rank == 144, 'independent exit-rank cross-check')
    print('all-period rational maximum control: 10604 states, sole cycle', cycles, 'maximum exit rank', exit_rank)

    controls = [
        (3, -1, [5, 7], [1, 2]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [13, 33, 83], [1, 1, 5]),
        (5, 1, [17, 43, 27], [1, 3, 3]),
        (3, 1, [-1], [1]),
        (3, 1, [-5, -7], [1, 2]),
        (3, 1, [-17, -25, -37, -55, -41, -61, -91], [1, 1, 1, 2, 1, 1, 4]),
    ]
    for multiplier, forcing, values, exponents in controls:
        for i, (x, e) in enumerate(zip(values, exponents)):
            require(multiplier * x + forcing == 2 ** e * values[(i + 1) % len(values)], 'control literal recurrence')
        require(gcd(len(values), sum(exponents)) == 1, 'primitive control has no balanced proper split')
        if multiplier == 3:
            require(2 ** sum(exponents) - 3 ** len(values) < 0, 'sign control fails positive conductor')
        else:
            require(multiplier != 3, 'multiplier control is outside the 3-intertwiner')
    print('seven integer sign/multiplier controls preserved')


def cycle(w):
    return 2 ** sum(w) - 3 ** len(w), rotations(w)


def primitive_length(w):
    for p in range(1, len(w) + 1):
        if len(w) % p == 0 and w == w[:p] * (len(w) // p):
            return p
    raise ValueError('missing word period')


def l1074():
    w, v = [1] * 11 + [9], [1, 2, 2]
    pi = [F(n, 255) for n in [128, 64, 0, 32, 16, 0, 8, 4, 0, 2, 1, 0]]
    xs, zs = rotations(w), rotations(v)
    require(primitive_length(w) == 12 and zs[0] == F(23, 5), 'primitive nonhalf fixture')
    vcum = [0, 1, 3, 5]
    for k in range(4):
        weights = [pi[q] * F(2) ** (sum((w * 3)[q:q + k]) - vcum[k]) for q in range(12)]
        require(sum(weights) == 1, 'nonhalf row mass one')
        require(sum(weights[q] * xs[(q + k) % 12] for q in range(12)) == zs[k % 3], 'nonhalf literal value')
        if k == 3:
            require(all(weights[q] == pi[(q + 3) % 12] for q in range(12)), 'formal three-step row closure')
    xs = rotations([1, 3])
    z = 2 * xs[0] - xs[1]
    require(z == F(-1, 7) and -4 * z == 3 * z + 1, 'difference fold is a signed step')
    require(gcd(2 ** 20 - 3 ** 12, 2 ** 15 - 3 ** 9) == 5, 'eligible target meets minus factor')
    require(gcd(2 ** 20 - 3 ** 12, 2 ** 15 + 3 ** 9) == 59, 'eligible target meets plus factor')


def smooth23(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


QUOTIENTS = [
    (W1016, 7, 1, 61, [1, 2, 2, 2, 1, 3, 1, 1, 1, 2],
     F(121471, 6487), F(258589, 6487), -3, F(-9, 8),
     [(1,61),(0,46),(1,69),(0,26),(1,39),(1,59),(3,89),(3,137),(3,209),(3,317),(4,479)]),
    (W2337, 5, 3, 473, [1,1,1,2,1,2,1,2,2,3,1,2,3,4,1,1,3,1,1,1,1,1,1],
     F(853870071403,43295774645), F(2666596434811,43295774645), 1, F(1),
     [(3,473),(3,713),(3,1073),(3,1613),(4,2423),(3,1821),(4,2735),(3,2055),
      (3,1543),(3,1159),(4,871),(3,657),(4,989),(6,1491),(7,567),(6,457),
      (6,717),(8,1107),(6,447),(5,351),(4,271),(3,207),(2,157),(2,237)]),
]


def l1079():
    for w, cut, s0, b0, v, x0, z0, h0, raw_r, expected in QUOTIENTS:
        xs, zs, hs = rotations(w), rotations(v), heights(w)
        t, k = len(v), len(w)
        require(k == 2 * t and sum(w) == 2 * sum(v), 'quotient halves totals')
        require(primitive_length(w) == k and primitive_length(v) == t, 'actual primitive periods')
        require(xs[cut] == x0 and zs[0] == z0, 'exact quotient values')
        require(hs[cut] == h0 and xs[cut] - F(2) ** h0 * xs[cut + t] == raw_r, 'raw inverse lift relation')
        s, b, states = s0, F(b0), []
        for i in range(t + 1):
            x = xs[(cut + i) % k]
            require((x + b) / F(2) ** s == zs[i % t], 'literal quotient at every phase')
            require(s >= 0 and b.denominator == 1 and b > 0, 'positive integral carry state')
            states.append((s, b))
            if i < t:
                e = w[(cut + i) % k]
                b, s = (3 * b + F(2) ** s - 1) / 2 ** e, s + v[i] - e
        require(states == expected, 'complete retained carry table')
        require(s == s0 - h0 and F(2) ** h0 * b == b0 + raw_r, 'twisted carry boundary')
        require(1 + b0 > 2 ** s0, 'positive source cannot lift target one')
        if s0 == 3:
            require((w * 2)[cut:cut + 3] == [1,1,1] and b0 % 8 == 1, 'source inverse congruence modulo eight')
        else:
            require(s0 == 1 and b0 % 2 == 1, 'odd source inverse congruence modulo two')
        # Transport the original sum-coordinate boundary around the entire half.
        original_v = v[-4:] + v[:-4]
        q, d, c = 81, 0, F(-902 if t == 10 else -882)
        c0 = c
        target = rotations(original_v)
        for i in range(t + 1):
            j = (cut + i) % k
            h = hs[j]
            S = 2 ** max(-h,0) * xs[j] + 2 ** max(h,0) * xs[(j + t) % k]
            require((F(2) ** d * S - c) / q == target[i % t], 'formal sum boundary value')
            require(smooth23((F(2) ** d / q).denominator) and smooth23((c / q).denominator), 'only dyadic and triadic coefficient denominators')
            if i < t:
                alpha = w[j] + min(hs[(j+1) % k],0) - min(h,0)
                next_d = d + alpha - original_v[i]
                next_c = (3 * c + F(2) ** d * (1 + 2 ** abs(h)) - q) / 2 ** original_v[i]
                require(2 ** original_v[i] * F(2) ** next_d == F(2) ** (d + alpha), 'formal slope equation')
                require(-2 ** original_v[i] * next_c == -3 * c + q - F(2) ** d * (1 + 2 ** abs(h)), 'formal constant equation')
                d, c = next_d, next_c
        require(d == 0 and c == c0, 'formal sum coefficients close')


def l1080():
    # Bezout construction, including arbitrary compatible reduced denominators.
    for q in range(1, 81):
        if gcd(q, 6) != 1:
            continue
        for n in range(1, q + 2):
            if gcd(n, q) != 1:
                continue
            for r in range(1, q + 1):
                if q % r:
                    continue
                for m in (1, r + 1, 2 * r + 1):
                    a = (m * (q // r) * pow(n, -1, q)) % q if q > 1 else 0
                    b = (m * (q // r) - a * n) // q
                    require(a * F(n, q) + b == F(m, r), 'integer affine reachability')
                    z = F(m, r)
                    if z > 1:
                        s = 1
                        while True:
                            k = (2 ** s * m * (q // r) * pow(n, -1, q)) % q if q > 1 else 0
                            k = k or q
                            slope = F(k, 2 ** s)
                            offset = z - slope * F(n, q)
                            if offset > 1:
                                break
                            s += 1
                        require(slope > 0 and offset.denominator & (offset.denominator - 1) == 0, 'positive dyadic affine map after target selection')
    # The restricted pure-power criterion is checked on complete finite rings.
    for D in range(1, 40):
        if gcd(D,6) != 1:
            continue
        units2, units3 = {pow(2,i,D) for i in range(1, 2*D+1)}, {pow(3,i,D) for i in range(1,2*D+1)}
        for F0 in range(D):
            orbit = {u * v * F0 % D for u in units2 for v in units3}
            for target in range(D):
                congruence = any((v * target - u * F0) % D == 0 for u in units2 for v in units3)
                require(congruence == (target in orbit), 'pure-power orbit criterion')


def l1081():
    w = [1,2,2,2,4,1,1,1,1,1]
    xs, hs = rotations(w), heights(w)
    numerators = [41297,62195,46771,35203,26527,5005,7757,11885,18077,27365]
    require(xs == [F(n,499) for n in numerators] and min(xs) > 10, 'positive rational sum counterfeit')
    require(primitive_length(w) == 10 and hs == [3,3,2,1,0,-3,-3,-2,-1,0], 'primitive changing-height word')
    S, U, alphas, Q = [], [], [], []
    for i,h in enumerate(hs):
        S.append(2 ** max(-h,0) * xs[i] + 2 ** max(h,0) * xs[(i+5)%10])
        U.append(2 ** max(-h,0) * xs[i] - 2 ** max(h,0) * xs[(i+5)%10])
        alphas.append(w[i] + min(hs[(i+1)%10],0) - min(h,0))
        Q.append(1 + 2 ** abs(h))
    require(S == [163,249,189,143,108] * 2, 'entire sum loop integral')
    require(U[:5] == [F(n,499) for n in [1257,139,-769,-951,-838]], 'missing difference integrality')
    require(U[5:] == [-u for u in U[:5]], 'difference antiperiod')
    require(alphas[:5] == [1,2,2,2,1] and Q[:5] == [9,9,5,3,2], 'normalized forcing')
    for i in range(10):
        require(2 ** alphas[i] * S[(i+1)%10] == 3 * S[i] + Q[i], 'closed constrained sum equation')
    targets = list(words(5,8))
    require(len(targets) == 35 and all(rho(v) % 13 for v in targets), 'complete target exclusion')
    require(gcd(499,13) == 1 and rotations(w,499) == numerators, 'forcing 499 integer control')


def diagnostic_checks():
    check_decoder()
    block_tests()
    control_crossings()
    determinant_strata()
    retained_rule_scope()
    denominator_controls()
    xs, ys = [3,5,1], [17,13,5]
    averages = [F(37,3), F(57,5), F(11,3)]
    for i,h in enumerate([1,2,1]):
        require(F(xs[i] + 2 ** h * ys[i],1+2 ** h) == averages[i], 'rounding control averages')
    require(odd_step(13)[0] != 11 and odd_step(11)[0] != 3, 'nearest odd rounding fails map preservation')


def run_checks(selection=None):
    checks = {
        'L1072': l1072, 'L1073': l1073, 'L1074': l1074, 'L1075': l1075,
        'L1076': l1076, 'L1077': padded_excursion, 'L1078': no_all_one_padding,
        'L1079': l1079, 'L1080': l1080, 'L1081': l1081,
        'diagnostics': diagnostic_checks,
    }
    for name in checks if selection is None else selection:
        print('Checking', name)
        checks[name]()
    return checker.finish()
