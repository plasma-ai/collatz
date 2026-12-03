"""Grader's exact model check of finding F2: L13549 clause (a) as stated yields routing words.

Small parameters stand in for b = 327500, N = 240000: L = 2*3^(b+1), A = L + 1,
d = 2N, K = N*A, H = q + d, F_a(z) = (9z + 2^a + 3)/2^A, I_e(x) = (2^e x - 1)/3.
For every unit residue y mod 3^q, every target t prime to 3 with t <= T_MAX (even t
included) and every label word (a_1, ..., a_N) in [1, L]^N it checks exactly that

  (C1) F_(a_N)(...F_(a_1)(z)...) = t (mod 3^H), computed in Z/3^H, for the lifts
       z = y and z = y + 3^q of y,

holds if and only if

  (C2) the inverse route from t (blocks a_N first, a_1 last; block a applies
       I_(A-a), then I_a) consists of integers and ends at a source = y (mod 3^q).

Every route with (C2) is then checked for what Sections 12 and 13 use: the points
after t are positive, odd and prime to 3; the valuations lie in [1, L] and sum to
K; C^(K+d)(source) = t and S^d(source) = odd part of t; 2^(K-2d) t <= source and
3^d source < 2^K t; distinct words have distinct sources; at most one source is
S-periodic.  Exact integer and Fraction arithmetic throughout; any failed check
raises.  Usage: python routing_translation_model.py
"""

from fractions import Fraction

T_MAX = 80


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def syracuse(n):
    n = 3 * n + 1
    while n % 2 == 0:
        n //= 2
    return n


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def s_periodic(n, cap=10_000):
    seen = set()
    x = n
    for _ in range(cap):
        if x in seen:
            return x == n
        seen.add(x)
        x = syracuse(x)
    raise RuntimeError(f'S-orbit of {n} not resolved within {cap} steps')


def check(b, N, q):
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d = 2 * N
    K = N * A
    H = q + d
    mod_h = 3 ** H
    mod_q = 3 ** q
    inv_two_a = pow(2, -A, mod_h)

    def forward(word, z):
        for a in word:
            z = (9 * z + 2 ** a + 3) * inv_two_a % mod_h
        return z

    def route(word, t):
        points, gaps = [Fraction(t)], []
        for a in reversed(word):
            for e in (A - a, a):
                points.append((2 ** e * points[-1] - 1) / 3)
                gaps.append(e)
        return points, gaps

    # F_a inverts the two inverse steps I_a after I_(A-a), as rational maps.
    for a in range(1, L + 1):
        for x in (Fraction(7), Fraction(-5, 9), Fraction(22, 3)):
            inner = (2 ** (A - a) * x - 1) / 3
            outer = (2 ** a * inner - 1) / 3
            assert (9 * outer + 2 ** a + 3) / 2 ** A == x, (a, x)

    words = [()]
    for _ in range(N):
        words = [w + (a,) for w in words for a in range(1, L + 1)]
    units = [y for y in range(1, mod_q) if y % 3]
    targets = [t for t in range(1, T_MAX + 1) if t % 3]
    routed = 0
    smallest = None
    for y in units:
        for t in targets:
            sources = []
            for word in words:
                c1 = all(forward(word, z) == t % mod_h for z in (y, y + mod_q))
                points, gaps = route(word, t)
                integral = all(p.denominator == 1 for p in points)
                c2 = integral and int(points[-1]) % mod_q == y
                assert c1 == c2, (b, N, q, y, t, word)
                if not c2:
                    continue
                xs = [int(p) for p in points]
                source = xs[-1]
                assert all(x > 0 and x % 2 == 1 and x % 3 != 0 for x in xs[1:])
                assert all(1 <= e <= L for e in gaps) and sum(gaps) == K
                z = source
                for _ in range(K + d):
                    z = collatz(z)
                assert z == t
                z = source
                for _ in range(d):
                    z = syracuse(z)
                assert z == odd_part(t)
                assert 2 ** (K - 2 * d) * t <= source and 3 ** d * source < 2 ** K * t
                sources.append(source)
            assert len(set(sources)) == len(sources)
            assert sum(s_periodic(s) for s in sources) <= 1
            routed += len(sources)
            smallest = len(sources) if smallest is None else min(smallest, len(sources))
    print(f'b={b} N={N} q={q} (L={L}, A={A}, d={d}, K={K}, H={H}): {len(words)} words x '
          f'{len(units)} cylinders x {len(targets)} targets; (C1) <=> (C2) everywhere; '
          f'{routed} routes checked; fewest routes for one (y, t): {smallest}')


check(0, 3, 1)
check(0, 3, 2)
check(1, 2, 2)
check(1, 2, 1)
check(0, 4, 1)
check(1, 3, 1)
print('all checks pass')
