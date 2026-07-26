#!/usr/bin/env python3
"""Evidence for L146 (additive sign datum).

What this checks
----------------
1. P1 (backward-pointwise), all four instance maps (3,+1), (3,-1),
   (5,+1), (5,-1): every even z in range that satisfies the branch
   congruence z == c (mod q) carries exactly one odd preimage
   u = (z - c)/q under the odd step, with exact displacement
   u - z/q = -c/q; completeness both ways (the branch set equals
   the brute image sweep of z = qu + c over odd u).
2. P2 (chain-cocycle), all four maps, exhaustive backward-chain
   enumeration over a stated box: the cleared law
   q^r v_r prod(q v_j + c) = 2^E v_0 prod(q v_j) holds exactly on
   every chain; the cocycle's side of 1 equals sign(c) on every
   chain; a corrupted-chain probe (one exponent bumped) is
   rejected -- the identity checker can fail.
3. P3 (orbit-affine), all four maps: the display
   x_j 2^{e_j} = q^{a_j} x_0 + c rho_j holds exactly along 64-step
   orbits of small and large seeds; rho > 0 from the first odd
   step on; rho is word-determined and c-free (recomputing rho
   from the recorded parity word alone, with no map data,
   reproduces the in-orbit value).
4. Proposition 1: (b) forward/backward agreement -- on every
   enumerated chain the forward P3 segment from v_r lands on v_0
   with 2^E v_0 = q^r v_r + c rho exactly; (a) recoverability --
   c = 2^sigma v_j - q v_{j+1} recovers c from every single odd
   step of every enumerated chain.
5. Cylinder normal form (the swap's footing), both signs, both q:
   the first-N-parities map class -> word is a bijection
   (Z/2^N) -> {0,1}^N under the shortcut map, N up to 8 (quick)
   or 12 (full).
6. Value-dependence and coordinates: the same-word pair (1,1) vs
   (7,9) at (3,+1) carries P = 4/3 vs 28/27 (P_F is not word
   data); the instance values delta_F = -1/3, +1/3, -1/5 are
   pairwise distinct while the bare sign bit collides on
   C vs M_{5,+1} (delta_F, not c, is the object).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

MAPS = ((3, 1), (3, -1), (5, 1), (5, -1))


# ---------------------------------------------------------------- steps

def charter_step(x, q, c):
    """One charter-form step of M_{q,c}."""
    return x // 2 if x % 2 == 0 else q * x + c


def shortcut_step(x, q, c):
    """One shortcut step: odd x -> (qx+c)/2, even x -> x/2."""
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


# ------------------------------------------------------ chain enumeration

def odd_children(v, q, c, smax):
    """All (u, s) with u odd >= 1 and q*u + c = 2^s * v, 1 <= s <= smax."""
    out = []
    z = v
    for s in range(1, smax + 1):
        z = z * 2
        if (z - c) % q == 0:
            u = (z - c) // q
            if u >= 1 and u % 2 == 1:
                out.append((u, s))
    return out


def enumerate_chains(q, c, v0max, rmax, smax):
    """Yield (values [v0..vr], exponents [s0..s_{r-1}]), r >= 1, over
    the exhaustive box: odd roots v0 <= v0max, r <= rmax, s <= smax."""
    stack = [([v0], []) for v0 in range(1, v0max + 1, 2)]
    while stack:
        vals, sigs = stack.pop()
        if len(vals) - 1 >= 1:
            yield vals, sigs
        if len(vals) - 1 < rmax:
            for (u, s) in odd_children(vals[-1], q, c, smax):
                stack.append((vals + [u], sigs + [s]))


# --------------------------------------------------------------- legs

def check_p1(checker, zmax):
    """Leg 1: branch nodes, unique odd preimage, displacement,
    completeness against the brute image sweep."""
    for (q, c) in MAPS:
        ok = True
        for z in range(2, zmax + 1, 2):
            if (z - c) % q == 0:
                u = (z - c) // q
                if q * u + c != z or u % 2 != 1 or u < 1:
                    ok = False
                    break
                if Fraction(u) - Fraction(z, q) != Fraction(-c, q):
                    ok = False
                    break
        checker.check(f'P1 ({q},{c:+d}) branch congruence, unique odd '
                      f'preimage, displacement -c/q, z <= {zmax}', ok)
        image = set()
        u = 1
        while q * u + c <= zmax:
            image.add(q * u + c)
            u += 2
        complete = all(((z - c) % q == 0) == (z in image)
                       for z in range(2, zmax + 1, 2))
        checker.check(f'P1 ({q},{c:+d}) completeness: branch set == '
                      f'odd-u image sweep, z <= {zmax}', complete)


def check_p2_and_prop1(checker, v0max, rmax, smax):
    """Legs 2 and 4: cleared law, side of 1, corrupted probe,
    forward/backward agreement, one-step recoverability."""
    for (q, c) in MAPS:
        n = 0
        cleared = side = agree = recover = True
        for vals, sigs in enumerate_chains(q, c, v0max, rmax, smax):
            n += 1
            r, E = len(vals) - 1, sum(sigs)
            v0, vr = vals[0], vals[-1]
            lhs, rhs = q ** r * vr, 2 ** E * v0
            pnum = pden = 1
            for vj in vals[1:]:
                lhs *= q * vj + c
                rhs *= q * vj
                pnum *= q * vj + c
                pden *= q * vj
            if lhs != rhs:
                cleared = False
            if (pnum > pden) != (c > 0):
                side = False
            # Prop 1(b): forward P3 segment from vr retraces the chain
            x, a, e, rho = vr, 0, 0, 0
            valid = True
            for j in range(r - 1, -1, -1):
                if x % 2 != 1:
                    valid = False
                    break
                rho = q * rho + 2 ** e
                a += 1
                x = q * x + c
                for _ in range(sigs[j]):
                    if x % 2 != 0:
                        valid = False
                        break
                    x //= 2
                    e += 1
            if not (valid and x == v0 and a == r and e == E
                    and 2 ** E * v0 == q ** r * vr + c * rho):
                agree = False
            # Prop 1(a): one odd step determines c
            for j in range(r):
                if 2 ** sigs[j] * vals[j] - q * vals[j + 1] != c:
                    recover = False
        checker.check(f'P2 ({q},{c:+d}) cleared law on {n} chains '
                      f'(box v0 <= {v0max}, r <= {rmax}, s <= {smax})',
                      cleared and n > 0)
        checker.check(f'P2 ({q},{c:+d}) cocycle side of 1 == sign(c) '
                      f'on all {n} chains', side)
        checker.check(f'Prop 1(b) ({q},{c:+d}) forward/backward '
                      f'agreement, 2^E v0 = q^r vr + c rho', agree)
        checker.check(f'Prop 1(a) ({q},{c:+d}) c recovered from every '
                      f'single odd step', recover)
    # corrupted-chain probe: the identity checker must reject a chain
    # whose exponent word is off by one halving
    vals, sigs = next(iter(enumerate_chains(3, 1, 7, 3, 6)))
    bad = list(sigs)
    bad[0] += 1
    lhs, rhs = 3 ** (len(vals) - 1) * vals[-1], 2 ** sum(bad) * vals[0]
    for vj in vals[1:]:
        lhs *= 3 * vj + 1
        rhs *= 3 * vj
    checker.check('P2 corrupted-chain probe rejected (exponent bumped)',
                  lhs != rhs)


def check_p3(checker, nsteps=64):
    """Leg 3: orbit-affine display, rho positivity, c-freeness of rho."""
    seeds = list(range(1, 200, 2)) + [10 ** 6 + 1, 10 ** 9 + 7]
    for (q, c) in MAPS:
        display = positive = wordfree = True
        for x0 in seeds:
            x, a, e, rho = x0, 0, 0, 0
            word = []
            for _ in range(nsteps):
                word.append(x % 2)
                if x % 2 == 1:
                    rho = q * rho + 2 ** e
                    a += 1
                else:
                    e += 1
                x = charter_step(x, q, c)
                if x * 2 ** e != q ** a * x0 + c * rho:
                    display = False
                if a >= 1 and rho <= 0:
                    positive = False
            # rho from the parity word alone (no map run, no x0, no c)
            a2 = e2 = rho2 = 0
            for bit in word:
                if bit:
                    rho2 = q * rho2 + 2 ** e2
                    a2 += 1
                else:
                    e2 += 1
            if rho2 != rho:
                wordfree = False
        checker.check(f'P3 ({q},{c:+d}) orbit-affine display exact, '
                      f'{nsteps} steps, {len(seeds)} seeds', display)
        checker.check(f'P3 ({q},{c:+d}) rho > 0 from first odd step',
                      positive)
        checker.check(f'P3 ({q},{c:+d}) rho reproduced from parity '
                      f'word alone (c-free)', wordfree)


def check_cylinders(checker, nmax):
    """Leg 5: class -> word bijection mod 2^N, shortcut map, both
    signs and both q."""
    for (q, c) in MAPS:
        ok = True
        for N in range(1, nmax + 1):
            words = set()
            for cls in range(1, 2 ** N + 1):
                x, w = cls, 0
                for _ in range(N):
                    w = (w << 1) | (x & 1)
                    x = shortcut_step(x, q, c)
                words.add(w)
            if len(words) != 2 ** N:
                ok = False
                break
        checker.check(f'CYL ({q},{c:+d}) class->word bijection mod 2^N, '
                      f'N <= {nmax}', ok)


def check_coordinates(checker):
    """Leg 6: value-dependence pair and delta_F coordinates."""
    ok = True
    for (v0, v1) in ((1, 1), (7, 9)):
        ok = ok and 3 * v1 + 1 == 4 * v0 and v1 % 2 == 1
    p_a = Fraction(3 * 1 + 1, 3 * 1)
    p_b = Fraction(3 * 9 + 1, 3 * 9)
    checker.check('same-word pair (1,1)/(7,9) at (3,+1): P = 4/3 vs '
                  '28/27, distinct (P_F is value data)',
                  ok and p_a == Fraction(4, 3)
                  and p_b == Fraction(28, 27) and p_a != p_b)
    deltas = [Fraction(-c, q) for (q, c) in ((3, 1), (3, -1), (5, 1))]
    bare = [inst[1] for inst in ((3, 1), (3, -1), (5, 1))]
    checker.check('delta_F coordinates -1/3, +1/3, -1/5 pairwise '
                  'distinct; bare bit collides on C vs M_{5,+1}',
                  len(set(deltas)) == 3 and bare[0] == bare[2])


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L146 (additive sign datum): P1-P3, Proposition 1, '
        'cylinder footing, coordinates.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_p1(checker, zmax=4000 if quick else 20000)
    check_p2_and_prop1(checker,
                       v0max=21 if quick else 41,
                       rmax=4 if quick else 5,
                       smax=5 if quick else 6)
    check_p3(checker)
    check_cylinders(checker, nmax=8 if quick else 12)
    check_coordinates(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
