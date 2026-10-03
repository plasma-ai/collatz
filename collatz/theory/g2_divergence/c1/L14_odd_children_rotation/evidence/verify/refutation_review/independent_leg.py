#!/usr/bin/env python3
"""Reviewer's independent leg for L14 (fresh-context review of 2026-09-18).

Structurally different routes from the author's evidence/main.py:

A. Parameterization (0)/(1)/(2) by FORWARD orbits: for every odd v up to a
   bound, run C forward (3v+1, then halve to the odd part) to find its
   parent u, bucket the v's by u, and compare each bucket with the closed
   form truncated at the bound.  The author scans k backwards from u.
B. Clause (3) by explicit cycle tracing for h <= 12 (author: h <= 7), and
   the order argument through modular exponentiation (pow with modulus)
   instead of big-integer valuations.  The mod-9 case analysis for Q_M is
   checked directly.
C. Valuation identity v_3(4^N - 1) = 1 + v_3(N) for N <= 200000 using the
   test  3^j | 4^N - 1  <=>  pow(4, N, 3^j) == 1  (no big integers).
D. Clause (4) on random u, t (seeded) for h <= 6.
E. Clause (R) with the backward tree built by INVERTING C directly (test
   the candidates n = 2x and n = (x-1)/3 with C(n) == x), never by the
   mod-6 rule; exhaustive over m <= 30 * 2*3^J for D <= 9; minimality
   witnesses for D = 1..9 at 2*3^(J-1) (the author witnesses D = 2..6);
   and the auxiliary fact that dropping the factor 2 (modulus 3^J) fails.
F. Hand tables for D = 1..4 (residue mod 2*3^J -> shape) printed for the
   report.

Exit 0 iff every check passes.
"""

import random
import sys


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def eps(u):
    # least k >= 1 with 2^k u == 1 (mod 3); None when 3 | u
    if u % 3 == 0:
        return None
    return 2 if u % 3 == 1 else 1


def closed_form(u, bound):
    """v_t = (2^(eps+2t) u - 1)/3 for all t with v_t <= bound."""
    e = eps(u)
    out, t = [], 0
    while True:
        v = (2 ** (e + 2 * t) * u - 1) // 3
        if v > bound:
            return out
        out.append(v)
        t += 1


failures = []


def check(name, ok, detail=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        failures.append(name)
    return ok


# ---------------------------------------------------------------- A
def leg_A(V=1_000_000):
    buckets = {}
    for v in range(1, V + 1, 2):
        u = odd_part(3 * v + 1)
        buckets.setdefault(u, []).append(v)
    # every parent is odd, and 3 never divides a parent
    check('A1: every forward parent u is odd', all(u % 2 == 1 for u in buckets))
    check('A2: no forward parent is a multiple of 3 (clause (0))',
          all(u % 3 != 0 for u in buckets))
    # bucket == closed form truncated at V, for every odd u <= V (3 not | u)
    ok = True
    bad = None
    for u in range(1, V + 1, 2):
        if u % 3 == 0:
            if u in buckets:
                ok, bad = False, (u, buckets[u])
                break
            continue
        got = buckets.get(u, [])
        want = closed_form(u, V)
        if got != want:
            ok, bad = False, (u, got[:5], want[:5])
            break
    check(f'A3: forward buckets == closed form for odd u <= {V} (children <= {V})',
          ok, str(bad))
    # the self-loop: 1 is a child of 1 under the definition
    check('A4: 1 is an odd child of 1 (3*1+1 = 2^2 * 1), and children(1) start 1,5,21,85',
          buckets[1][:4] == [1, 5, 21, 85] and odd_part(3 * 1 + 1) == 1)
    # v = u only at u = 1
    check('A5: v = u happens only for u = 1',
          all((u in buckets and u in buckets[u]) == (u == 1) for u in range(1, V + 1, 2)))
    # rotation along forward buckets
    check('A6: rotation v_(t+1) = 4 v_t + 1 along every forward bucket',
          all(b[i + 1] == 4 * b[i] + 1 for b in buckets.values() for i in range(len(b) - 1)))
    # admissible exponents: k = v2(3v+1) for children of u lie in eps + 2Z>=0, and every such k occurs
    ok = True
    for u in (1, 5, 7, 11, 13, 17, 19, 23, 25, 1001, 4999):
        e = eps(u)
        ks = sorted(v3_2(3 * v + 1) for v in buckets[u])
        ok &= ks == list(range(e, e + 2 * len(ks), 2))
    check('A7: exponents k of children are exactly eps, eps+2, eps+4, ... (sample u)', ok)


def v3_2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


# ---------------------------------------------------------------- B, C
def leg_B(h_max=12):
    ok = True
    for h in range(1, h_max + 1):
        mod = 3 ** h
        x, n = 0, 0
        while True:
            x = (4 * x + 1) % mod
            n += 1
            if x == 0:
                break
        ok &= n == mod
    check(f'B1: cycle of 0 under x -> 4x+1 mod 3^h has length 3^h for h <= {h_max}', ok)
    # order argument through pow: sigma^N(x) = 4^N x + (4^N - 1)/3 mod 3^h.
    # sigma^N = id on Z/3^h iff 4^N == 1 (mod 3^(h+1)) [equivalently v3(4^N-1) >= h+1]
    ok = True
    for h in range(1, 20):
        N = 3 ** h
        # 3^h | N  =>  4^N == 1 mod 3^(h+1)
        ok &= pow(4, N, 3 ** (h + 1)) == 1
        # but 3^(h-1) steps do not close: (4^(3^(h-1)) - 1)/3 != 0 mod 3^h
        Nm = 3 ** (h - 1)
        ok &= pow(4, Nm, 3 ** (h + 1)) != 1
        # and the affine iterate really is 4^N x + (4^N-1)/3 (spot x)
        for x in (0, 1, 2, 5, 3 ** h - 1):
            y = x
            for _ in range(min(N, 3 ** 6)):
                y = (4 * y + 1) % 3 ** h
            if N <= 3 ** 6:
                ok &= y == (pow(4, N, 3 ** h) * x + (pow(4, N, 3 ** (h + 1)) - 1) // 3) % 3 ** h
    check('B2: sigma^(3^h) = id and sigma^(3^(h-1)) != id on Z/3^h for h <= 19 (pow route)', ok)
    # the mod-9 case analysis: 4^M mod 9 in {1,4,7}, Q_M == 3 (mod 9)
    ok = True
    for M in range(1, 2000):
        a = pow(4, M, 9)
        ok &= a in (1, 4, 7)
        Q = (a * a + a + 1) % 9
        ok &= Q == 3
    check('B3: 4^M mod 9 in {1,4,7} and Q_M = 4^(2M)+4^M+1 == 3 (mod 9), M < 2000', ok)
    # v_3(Q_M) = 1 exactly, by big integers for small M
    check('B4: v3(Q_M) == 1 exactly for M <= 300',
          all(v3(4 ** (2 * M) + 4 ** M + 1) == 1 for M in range(1, 301)))


def leg_C(n_max=200_000):
    ok = True
    for N in range(1, n_max + 1):
        j = 1 + v3(N)
        # 3^j divides 4^N - 1 and 3^(j+1) does not
        ok &= pow(4, N, 3 ** j) == 1 and pow(4, N, 3 ** (j + 1)) != 1
        if not ok:
            print('   first failure at N =', N)
            break
    check(f'C1: v3(4^N - 1) = 1 + v3(N) for N <= {n_max} (modular pow route)', ok)


# ---------------------------------------------------------------- D
def leg_D(h_max=6, trials=200, seed=20260918):
    rng = random.Random(seed)
    ok = True
    for _ in range(trials):
        u = rng.randrange(1, 10 ** 6, 2)
        if u % 3 == 0:
            continue
        h = rng.randint(1, h_max)
        t = rng.randint(0, 5000)
        w = 3 ** h
        e = eps(u)
        vs = [(2 ** (e + 2 * s) * u - 1) // 3 for s in range(t, t + w)]
        ok &= sorted(v % w for v in vs) == list(range(w))
    check(f'D1: {trials} random (u, t, h <= {h_max}) windows of 3^h children are complete residue systems', ok)


# ---------------------------------------------------------------- E, F
def preimages(x):
    """C-preimages of x in Z>=1, typed, by inverting C directly."""
    out = []
    n = 2 * x
    if C(n) == x:
        out.append(('E', n))
    if (x - 1) % 3 == 0:
        n = (x - 1) // 3
        if n >= 1 and n % 2 == 1 and C(n) == x:
            out.append(('O', n))
    return out


def shape(m, D):
    """Frozen set of admissible typed path words of length <= D above m."""
    words = set()
    frontier = [('', m)]
    for _ in range(D):
        nxt = []
        for w, x in frontier:
            for typ, n in preimages(x):
                nxt.append((w + typ, n))
        frontier = nxt
        words.update(w for w, _ in frontier)
    return frozenset(words)


def J(D):
    return 1 + (D - 1) // 2


def leg_E(D_max=9, reps=30):
    ok_all = True
    for D in range(1, D_max + 1):
        M = 2 * 3 ** J(D)
        table = {}
        ok = True
        for m in range(1, reps * M + 1):
            r = m % M
            s = shape(m, D)
            if r in table:
                if table[r] != s:
                    ok = False
                    print(f'   D={D}: m={m} differs from its class representative mod {M}')
                    break
            else:
                table[r] = s
        ok_all &= ok
    check(f'E1: shape(m, D) is a function of m mod 2*3^J(D) for all m <= 30*2*3^J, D <= {D_max}', ok_all)
    # minimality in the 2*3^j scale: modulus 2*3^(J-1) fails, D = 1..D_max
    wit = {}
    for D in range(1, D_max + 1):
        coarse = 2 * 3 ** (J(D) - 1)
        found = None
        for m in range(1, 60 * coarse):
            if shape(m, D) != shape(m + coarse, D):
                found = (m, m + coarse)
                break
        wit[D] = found
    check(f'E2: witnesses m == m\' (mod 2*3^(J-1)) with different depth-D shapes exist for every D = 1..{D_max}',
          all(wit[D] is not None for D in wit), str(wit))
    print('   witnesses (m, m+coarse):', wit)
    # the factor 2 is needed: modulus 3^J fails for every D
    ok = True
    for D in range(1, D_max + 1):
        M3 = 3 ** J(D)
        ok &= any(shape(m, D) != shape(m + M3, D) for m in range(1, 20 * M3))
    check(f'E3: modulus 3^J (no factor 2) fails for every D <= {D_max}', ok)
    # sanity: the O-rule used by the author (x == 4 mod 6) agrees with direct inversion
    ok = all((x % 6 == 4) == any(t == 'O' for t, _ in preimages(x)) for x in range(1, 100000))
    check('E4: direct C-inversion gives an O-preimage iff x == 4 (mod 6), x < 10^5 (matches L12)', ok)
    ok = all(all((t == 'O') == (n % 2 == 1) for t, n in preimages(x)) for x in range(1, 100000))
    check('E5: O-preimages are odd and E-preimages even, x < 10^5', ok)


def leg_F():
    print('  F: hand tables (residue mod 2*3^J -> shape) for D = 1..4')
    for D in range(1, 5):
        M = 2 * 3 ** J(D)
        print(f'   D={D}, J={J(D)}, M={M}')
        for r in range(M):
            m = r if r else M
            s = sorted(shape(m, D), key=lambda w: (len(w), w))
            print(f'     m == {r:2d} (mod {M}): {" ".join(s)}')


def main():
    leg_A()
    leg_B()
    leg_C()
    leg_D()
    leg_E()
    leg_F()
    if failures:
        print(f'FAILURES ({len(failures)}): {failures}')
        return 1
    print('ALL INDEPENDENT CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
