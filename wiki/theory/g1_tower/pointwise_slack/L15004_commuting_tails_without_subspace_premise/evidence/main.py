"""Check the constants and finite instances of L15004 exactly.

Run from the repository root with uv run --no-sync python and the path of
this file.

Each mode takes a few seconds; --quick drops the source for the word
(40,4) and runs every other check in full. Arithmetic is exact: Python
integers and fractions, with log2(3) and ln(2) enclosed by certified
rationals.

Checked:
1. The cutoff K0=3171. The inequality 49K>=13300 log2(K/log2 3)
   +1000 log2 720, raised to integer powers, holds at K=3171, its left
   minus right side increases for K>=3171, and it fails at K=3170.
   The same comparison with 720/ln(2) in place of 720 holds first at
   K=3183.
2. The enumeration of Section 6 of the proof, which the claim uses.
   Every pair D>=1, 2<=K<=3271 with 3^D<2^K and
   (2^K-3^D)^1000<=2^(951K) is found; the proof needs K<=3170. The pairs
   with D>=2 are the 33 listed there, the largest (46,73), and D=1 adds
   three. For K<=300 a scan of every D, without the stopping rule, gives
   the same pairs. For each pair the largest admissible bank is computed;
   the banks above one that are prime to six are 5, 7, 11 and 13. Each
   pair with its largest bank satisfies 2^(49K) b^1000<720^1000 D^13300.
3. The nonzero branch. From explicit sources, every continuation by
   edges with the same ratio C/R is searched exhaustively; each reached
   prefix satisfies the identity 2^B(Qm+P)=3^E(Qb+P), and the largest
   reached clock sum B is at most v2(Qb+P)-1. The search allows total
   clocks above that bound. For the fixed point one
   and source 1+2^60 the bound 59 is attained.

Not checked: the effective measure of L328, which is an input, and
the deductive steps of the proof, which are on the proof page.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from fractions import Fraction as F

from tools import Checker, evidence_parser

K0 = 3171
KMAX = K0 + 100
SCAN_KMAX = 300

# The 33 pairs (D,K) listed in Section 6 of the proof.
PAIRS = [
    (2, 4), (2, 5), (3, 5), (3, 6), (4, 7), (4, 8), (5, 8), (5, 9),
    (6, 10), (6, 11), (7, 12), (8, 13), (8, 14), (9, 15), (10, 16), (10, 17),
    (11, 18), (12, 20), (13, 21), (14, 23), (15, 24), (16, 26), (17, 27),
    (18, 29), (20, 32), (22, 35), (25, 40), (27, 43), (29, 46), (34, 54),
    (39, 62), (41, 65), (46, 73),
]  # fmt: skip

# Largest bank the floor admits, for the pairs where it is at least five.
LARGE_BANKS = {
    (3, 5): 5, (5, 8): 15, (10, 16): 5, (17, 27): 10, (29, 46): 8, (41, 65): 9
}  # fmt: skip

# log2(3) lies between these convergents: 2^1054<3^665, 3^306<2^485.
A_LO = F(1054, 665)
A_HI = F(485, 306)


def ln2_bounds(n: int = 40) -> tuple[F, F]:
    """Enclose ln 2 by the series sum 1/(k 2^k) and a geometric tail."""
    partial = sum((F(1, k * 2**k) for k in range(1, n + 1)), F(0))
    return partial, partial + F(1, (n + 1) * 2**n)


def cutoff_holds(k: int, c: F, a: F) -> bool:
    """Return whether 2^(49k) a^13300 >= c^1000 k^13300 exactly."""
    left = 2 ** (49 * k) * a.numerator**13300 * c.denominator**1000
    right = c.numerator**1000 * k**13300 * a.denominator**13300
    return left >= right


def floor_ok(c: int, k: int) -> bool:
    """Return whether c^1000 <= 2^(951k), screening by bit length."""
    bits = c.bit_length()
    if 1000 * (bits - 1) > 951 * k:
        return False
    if 1000 * bits <= 951 * k:
        return True
    return c**1000 <= 2 ** (951 * k)


def floor_root(k: int) -> int:
    """Return the largest integer c with c^1000 <= 2^(951k)."""
    lo, hi = 1, 2 ** (951 * k // 1000 + 1)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**1000 <= 2 ** (951 * k):
            lo = mid
        else:
            hi = mid
    return lo


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def loop_census(kmax: int) -> list[tuple[int, int]]:
    """Return every (D,K), D>=1, 2<=K<=kmax, of a self-loop at bank one."""
    pairs = []
    p2, p3, d = 2, 1, 0
    for k in range(2, kmax + 1):
        p2 *= 2
        while 3 * p3 < p2:
            p3 *= 3
            d += 1
        # 2^K-3^D grows as D falls, so stop at the first failure
        q, e = p3, d
        while e >= 1 and floor_ok(p2 - q, k):
            pairs.append((e, k))
            q //= 3
            e -= 1
    return pairs


def loop_scan(kmax: int) -> list[tuple[int, int]]:
    """Return the pairs of loop_census by testing every D for each K."""
    return [
        (d, k)
        for k in range(2, kmax + 1)
        for d in range(1, k)
        if 3**d < 2**k and floor_ok(2**k - 3**d, k)
    ]


def commuting_search(
    b: int,
    p: int,
    q: int,
    kmax: int,
    edges: Callable[[int, int], Iterable[tuple[int, int, int]]],
) -> tuple[set[tuple[int, int, int]], bool]:
    """Explore every continuation from b by edges with C/R=P/Q.

    Returns the reached (bank, B, E) triples and whether each satisfied
    the prefix identity. ``edges(m, room)`` yields the candidate (D,K,C)
    with K<=room; a step is kept when the next bank is an integer prime
    to six.
    """
    u = q * b + p
    seen = {(b, 0, 0)}
    stack = [(b, 0, 0)]
    identity = True
    while stack:
        m, bb, ee = stack.pop()
        for d, k, c in edges(m, kmax - bb):
            num = 3**d * m + c
            if num % 2**k:
                continue
            nxt = (num >> k, bb + k, ee + d)
            if nxt[0] % 2 and nxt[0] % 3 and nxt not in seen:
                identity &= 2 ** nxt[1] * (q * nxt[0] + p) == 3 ** nxt[2] * u
                seen.add(nxt)
                stack.append(nxt)
    return seen, identity


def main() -> int:
    """Run the threshold, census and nonzero-branch checks."""
    args = evidence_parser('Check the L15004 constants and instances.').parse_args()
    checker = Checker()

    # 1. certified enclosures and the cutoff
    checker.check('log2 3 enclosure', 2**1054 < 3**665 and 3**306 < 2**485)
    ln2_lo, ln2_hi = ln2_bounds()
    checker.check('ln 2 enclosure', F(6931, 10**4) < ln2_lo and ln2_hi < F(6932, 10**4))
    chord_const = F(720)
    checker.check('cutoff holds at K0=3171', cutoff_holds(K0, chord_const, A_LO))
    checker.check('cutoff fails at 3170', not cutoff_holds(K0 - 1, chord_const, A_HI))
    # increment 49-13300 log2(1+1/K)>=49-13300/(K ln 2)>0 for K>=K0
    checker.check('increment positive', F(13300) / (K0 * F(5, 8)) < 49)
    checker.check('ln 2 > 5/8', ln2_lo > F(5, 8))
    weaker_lo = F(720) / F(6932, 10**4)
    weaker_hi = F(720) / F(6931, 10**4)
    checker.check(
        'constant 720/ln 2 first at 3183',
        cutoff_holds(3183, weaker_hi, A_LO) and not cutoff_holds(3182, weaker_lo, A_HI),
    )

    # 2. self-loops at bank one and at the largest admissible bank
    census = loop_census(KMAX)
    checker.check(
        f'every D agrees with the stopping rule for K<={SCAN_KMAX}',
        loop_scan(SCAN_KMAX)
        == sorted((e for e in census if e[1] <= SCAN_KMAX), key=lambda e: (e[1], e[0])),
    )
    pairs = [e for e in census if e[0] >= 2]
    checker.check(
        'the 33 self-loop pairs are the listed ones',
        len(pairs) == len(PAIRS) == 33 and sorted(pairs) == sorted(PAIRS),
        str(len(pairs)),
    )
    checker.check('largest pair (46,73)', max(pairs, key=lambda e: e[1]) == (46, 73))
    checker.check(
        'D=1 adds (1,2), (1,3), (1,4)',
        sorted(e for e in census if e[0] == 1) == [(1, 2), (1, 3), (1, 4)],
    )
    worst = True
    banks = {}
    for d, k in pairs:
        c1 = 2**k - 3**d
        bmax = floor_root(k) // c1
        worst &= (
            bmax >= 1 and floor_ok(c1 * bmax, k) and not floor_ok(c1 * (bmax + 1), k)
        )
        worst &= 2 ** (49 * k) * bmax**1000 < 720**1000 * d**13300
        banks[d, k] = bmax
    checker.check('every loop obeys the L328 bound at its largest bank', worst)
    checker.check(
        'largest banks of at least five',
        {e: b for e, b in banks.items() if b >= 5} == LARGE_BANKS,
    )
    checker.check(
        'banks prime to six are 1, 5, 7, 11, 13',
        [b for b in range(1, max(banks.values()) + 1) if b % 2 and b % 3]
        == [1, 5, 7, 11, 13],
    )
    # loops per bank on this list; L3802 counts 36, 6, 4 with D=1 allowed
    counts = [sum(b <= m for m in banks.values()) for b in (1, 5, 7, 11, 13)]
    checker.check('loops per bank 33, 6, 4, 1, 1', counts == [33, 6, 4, 1, 1])

    # 3a. fixed point one: P=-1, Q=1, edges are the bank-one loops
    loop_edges = [(d, k, 2**k - 3**d) for d, k in pairs]

    def fixed_one(m: int, room: int) -> list[tuple[int, int, int]]:
        return [e for e in loop_edges if e[1] <= room]

    b = 1 + 2**60
    reached, identity = commuting_search(b, -1, 1, 70, fixed_one)
    top = max(r[1] for r in reached)
    checker.check('fixed point one: identity on every prefix', identity)
    checker.check('fixed point one: bound v2(b-1)-1=59 attained', top == 59, str(top))

    # 3b. equal-clock C=1 words: P/Q=1/R0 with R0=3^k-2^k
    cases = ((3, 3), (12, 10)) if args.quick else ((3, 3), (12, 10), (40, 4))
    for k, j in cases:
        r0 = 3**k - 2**k
        mod = 2 ** (k * j + 1)
        b = (-pow(r0, -1, mod)) % mod
        while b % 3 == 0:
            b += mod
        u = r0 * b + 1

        def same_ratio(m: int, room: int, r0: int = r0) -> list[tuple[int, int, int]]:
            out = []
            for kk in range(2, room + 1):
                # 630/1000<1/log2(3), so this starts below the least D
                dd = (kk * 630) // 1000
                while 3**dd <= 2**kk:
                    dd += 1
                while True:
                    big_r = 3**dd - 2**kk
                    if big_r % r0 == 0:
                        c = big_r // r0
                        if not floor_ok(c, kk):
                            break
                        if c % 2 and c % 3:
                            out.append((dd, kk, c))
                    elif not floor_ok(big_r // r0, kk):
                        break
                    dd += 1
            return out

        reached, identity = commuting_search(b, 1, r0, v2(u) + 4, same_ratio)
        top = max(r[1] for r in reached)
        name = f'C=1 word k={k}, j={j}'
        checker.check(f'{name}: identity on every prefix', identity)
        checker.check(
            f'{name}: k*j<=max B<=v2(U)-1, {len(reached)} prefixes',
            k * j <= top <= v2(u) - 1,
            f'{k * j} {top} {v2(u)}',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
