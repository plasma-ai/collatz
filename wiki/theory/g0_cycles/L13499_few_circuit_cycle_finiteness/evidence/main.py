#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13499 (few-circuit cycles).

The claim rests on Evertse (1984), Theorem 2, and on L328; this run reruns
neither. It checks the elementary steps of the proof on real orbits and on
cycles of related maps, the constants the proof prints, and two controls.
Integer and rational arithmetic is exact; logarithms are taken in ball
arithmetic (python-flint arb, 256 bits), where a comparison counts only when
it is certain for every real number in the balls.

Checks:

1. Blocks of r = 2, 3, 4, 6 consecutive maximal odd runs from every odd
   start from 3 to 2^15 - 1 and from 2000 random odd starts of 20 to 200
   bits (3 to 2^11 - 1 and 200 random starts with --quick): every
   stretch between runs is a pure even gap with toll 2^G - 1; the hop
   identity; the
   partial sums of Z and the total 2^N a_(r-1); N = sum G + D - d_0; the
   bounds sum G <= D + log2 z, N <= 2D + h, log2 a_(r-1) <= h + b D,
   log2 max Z <= 2h + (2+b) D, and the bit height after the block at most
   h + b D; the product of the parts of Z prime to 6 is at most
   a_0 prod B, and Z_0 is odd.
2. The family of the proof's last section, d_0 = 2..6: the two runs are
   d_0 and d_1 = 2 * 3^(d_0 - 1) - 1 joined by one even letter, and
   D - h > d_0 log2 3 - 1; and z = 2^a - 1 (a = 1..40) has a first run of
   exactly h(z) = a odd letters.
3. The cycle identity and the bound for the least element, on every cycle
   of the maps x -> (3x + q)/2 (x odd), x/2 (x even), q in {1, 5, 7, 11, 13},
   through starts below 4000: 2^n = prod over odd x of (3 + q/x), the least
   element is a circuit start, and x_min < q (120 / ln 2) K^(143/10).
4. The constants of the bound for the least element: 120/ln 2 + 1 < 175,
   log2 175 < 7.7, ln(22 / ln 2) < 7/2, and ln u <= u/2 at its extremal
   point u = 2; and the value 1 / ln(log2 3) in (2.17, 2.18) that the
   card prints.
5. Control, integrality dropped: the rational cycles of the words
   1^k 0 1 0^(n-k-2) (k = 3..80 with n - (k+1) log2 3 >= 1/2) have two
   circuits, a first run of depth k and bit height log2(z + 1) < 2, so at
   r = 2 the run depth exceeds lam h + C for every lam and C, and m = 2
   while K = k + 1 grows.
6. Control, the odd-run identity dropped: the map that multiplies an odd
   x by 5/3 when 3 | x and by 2 otherwise, and an even x by 3/5 when 5 | x
   and by 1/2 otherwise, has for k = 1..29 a cycle through 3^k with one
   circuit and k + 1 odd elements.

What the run does not check: Evertse's theorem and L328, which are consumed
as published and as recorded; and the claim for all orbits and cycles,
which the proof establishes. Finite checks accompany the proof and do not
replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py

Runtime: under 1 s with --quick, about 1 s full.
"""

import random
import sys
from fractions import Fraction
from math import prod

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

SEED = 13499
BLOCK_SIZES = (2, 3, 4, 6)
# check 1: odd starts below 2^START_BITS and RANDOM_STARTS random starts
START_BITS = 15
QUICK_START_BITS = 11
RANDOM_STARTS = 2000
QUICK_RANDOM_STARTS = 200
MAX_STEPS = 100000
# check 3: the maps 3x + q and the starts searched for their cycles
CYCLE_Q = (1, 5, 7, 11, 13)
CYCLE_STARTS = 4000
CYCLE_STEPS = 2000
MEASURE = fmpq(143, 10)


def v2(n: int) -> int:
    """Return the 2-adic valuation of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def runs_from(z: int, r: int) -> tuple[list[int], list[int]] | None:
    """Return the orbit of odd z through r maximal odd runs and their starts."""
    xs, starts = [z], [0]
    while True:
        x = xs[-1]
        nxt = step(x)
        xs.append(nxt)
        if nxt & 1 and not x & 1:
            if len(starts) == r:
                break
            starts.append(len(xs) - 1)
        if len(xs) > MAX_STEPS:
            return None
    return xs, starts


def out_part(n: int) -> int:
    """Return the part of the positive integer n prime to 6."""
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def block_holds(xs: list[int], starts: list[int]) -> bool:
    """Return whether every identity and bound of check 1 holds on one block."""
    r = len(starts)
    z = xs[0]
    d = [v2(xs[c] + 1) for c in starts]
    a = [(xs[c] + 1) >> dc for c, dc in zip(starts, d)]
    exits = [c + dc for c, dc in zip(starts, d)]
    gaps = [starts[i + 1] - exits[i] for i in range(r - 1)]
    ok = all(t & 1 for t in a)
    ok &= all(xs[t] % 2 == 0
              for i in range(r - 1) for t in range(exits[i], starts[i + 1]))
    tolls = [(1 << g) - 1 for g in gaps]
    hops = [gaps[i] + d[i + 1] for i in range(r - 1)]
    for i in range(r - 1):
        ok &= (1 << hops[i]) * a[i + 1] == 3 ** d[i] * a[i] + tolls[i]
    S = [sum(hops[:i]) for i in range(r)]
    N = S[r - 1]
    Z = [3 ** sum(d[: r - 1]) * a[0]]
    for i in range(r - 1):
        Z.append((1 << S[i]) * 3 ** sum(d[i + 1 : r - 1]) * tolls[i])
    partial = 0
    for i in range(r):
        partial += Z[i]
        ok &= partial == (1 << S[i]) * 3 ** sum(d[i : r - 1]) * a[i]
    ok &= sum(Z) == (1 << N) * a[r - 1]
    D = sum(d)
    ok &= N == sum(gaps) + D - d[0]
    ok &= (1 << sum(gaps)) <= (1 << D) * z
    ok &= (1 << N) <= (1 << (2 * D)) * (z + 1)
    ok &= (1 << D) * a[r - 1] <= 3**D * (z + 1)
    ok &= max(Z) <= (z + 1) ** 2 * 2**D * 3**D
    last_exit = xs[exits[r - 1]]
    ok &= (1 << D) * (last_exit + 1) <= 3**D * (z + 1)
    ok &= Z[0] & 1 == 1
    ok &= prod(out_part(t) for t in Z) <= a[0] * prod(tolls)
    return ok


def check_blocks(checker: Checker, rng: random.Random, bits: int, extra: int) -> None:
    """Check 1: identities and bounds on blocks of consecutive runs."""
    starts = list(range(3, 1 << bits, 2))
    starts += [rng.getrandbits(rng.randint(20, 200)) | 1 for _ in range(extra)]
    checked = bad = 0
    for r in BLOCK_SIZES:
        for z in starts:
            got = runs_from(z, r)
            if got is None:
                bad += 1
                continue
            checked += 1
            bad += not block_holds(*got)
    checker.check(
        f"{checked} blocks of 2, 3, 4, 6 consecutive runs: pure-gap tolls,"
        " hop identity, partial sums, size bounds, product",
        (checked > 0) and (bad == 0),
        f"{bad} blocks failed",
    )


def check_family(checker: Checker) -> None:
    """Check 2: the family with D - h unbounded, and the run of 2^a - 1."""
    bad = 0
    for d0 in range(2, 7):
        d1 = 2 * 3 ** (d0 - 1) - 1
        numerator = (1 << (d1 + 1)) - 1
        a0, rest = divmod(numerator, 3**d0)
        z = (a0 << d0) - 1
        got = runs_from(z, 2)
        if rest != 0 or got is None:
            bad += 1
            continue
        xs, starts = got
        exit0 = d0
        bad += not (a0 & 1 and v2(z + 1) == d0 and starts[1] == exit0 + 1
                    and v2(xs[starts[1]] + 1) == d1)
        # D - h > d0 log2 3 - 1  <=>  2^(d1 + 1) > a0 3^d0
        bad += not ((1 << (d1 + 1)) > a0 * 3**d0)
    for a in range(1, 41):
        x, run = (1 << a) - 1, 0
        while x & 1:
            x = step(x)
            run += 1
        bad += run != a
    checker.check(
        "family d_0 = 2..6: runs d_0 and 2 * 3^(d_0 - 1) - 1 after one even"
        " letter, D - h > d_0 log2 3 - 1; and 2^a - 1 has a first run of a",
        bad == 0,
        f"{bad} failures",
    )


def cycles_of(q: int) -> list[list[int]]:
    """Return the cycles of x -> (3x + q)/2, x/2 met from starts below CYCLE_STARTS."""
    found: dict[int, list[int]] = {}
    for start in range(1, CYCLE_STARTS):
        seen: dict[int, int] = {}
        x = start
        for t in range(CYCLE_STEPS):
            if x in seen:
                cycle = []
                y = x
                while True:
                    cycle.append(y)
                    y = (3 * y + q) // 2 if y & 1 else y // 2
                    if y == x:
                        break
                found.setdefault(min(cycle), cycle)
                break
            seen[x] = t
            x = (3 * x + q) // 2 if x & 1 else x // 2
        else:
            raise RuntimeError(
                f"no cycle within {CYCLE_STEPS} steps from {start}")
    return [found[key] for key in sorted(found)]


def check_cycle_identity(checker: Checker) -> None:
    """Check 3: the cycle identity and the bound for the least element."""
    ln2 = arb(2).log()
    total = bad = 0
    for q in CYCLE_Q:
        for cycle in cycles_of(q):
            if any(x % q == 0 for x in cycle) and q > 1:
                continue
            total += 1
            n = len(cycle)
            odd = [x for x in cycle if x & 1]
            K = len(odd)
            bad += not (prod(Fraction(3 * x + q, x) for x in odd) == 2**n)
            x_min = min(cycle)
            before = cycle[(cycle.index(x_min) - 1) % n]
            bad += not (x_min & 1 and before % 2 == 0)
            ceiling = q * 120 / ln2 * (MEASURE * arb(K).log()).exp()
            bad += not bool(x_min < ceiling)
    checker.check(
        f"{total} cycles of 3x + q, q in {CYCLE_Q}, elements prime to q:"
        " 2^n = prod(3 + q/x), least element a circuit start, below"
        " q (120 / ln 2) K^(143/10)",
        (total > 0) and (bad == 0),
        f"{bad} failures",
    )


def check_constants(checker: Checker) -> None:
    """Check 4: the constants of the bound for the least element."""
    ln2 = arb(2).log()
    checker.check("120/ln 2 + 1 < 175", bool(120 / ln2 + 1 < 175))
    checker.check("log2 175 < 7.7, that is 175^10 < 2^77", 175**10 < 2**77)
    checker.check("ln(22 / ln 2) < 7/2", bool((22 / ln2).log() < fmpq(7, 2)))
    checker.check("ln u - u/2 < 0 at its maximum u = 2", bool(arb(2).log() - 1 < 0))
    inverse = 1 / (arb(3).log() / ln2).log()
    checker.check("1 / ln(log2 3) lies in (2.17, 2.18)",
                  bool(inverse > fmpq(217, 100)) and bool(inverse < fmpq(218, 100)))


def check_controls(checker: Checker) -> None:
    """Checks 5 and 6: the two controls."""
    log2_3 = arb(3).log() / arb(2).log()
    hits = bad = 0
    largest_k = 0
    for k in range(3, 81):
        K = k + 1
        n = (3**K).bit_length()
        word = [1] * k + [0, 1] + [0] * (n - k - 2)
        z = Fraction(3 ** (k + 1) - (1 << k), (1 << n) - 3**K)
        x = z
        for bit in word:
            bad += not (x.denominator & 1 and (x.numerator & 1) == bit)
            x = (3 * x + 1) / 2 if bit else x / 2
        bad += x != z
        circuits = sum(1 for i in range(n) if word[i] and not word[i - 1])
        if not bool(n - K * log2_3 >= fmpq(1, 2)):
            continue
        hits += 1
        largest_k = k
        # depth k against bit height: z + 1 < 4, so h < 2
        bad += not (circuits == 2 and v2((z + 1).numerator) == k and z + 1 < 4)
    checker.check(
        f"control: {hits} rational cycles with two circuits, first depth k up"
        f" to {largest_k} and bit height below 2",
        (hits > 0) and (bad == 0),
        f"{bad} failures",
    )

    def conway(v: int) -> int:
        if v & 1:
            return 5 * v // 3 if v % 3 == 0 else 2 * v
        return 3 * v // 5 if v % 5 == 0 else v // 2

    bad = 0
    for k in range(1, 30):
        v = 3**k
        seq = [v]
        while True:
            v = conway(v)
            if v == 3**k:
                break
            seq.append(v)
        odd = [t for t in seq if t & 1]
        runs = sum(1 for i in range(len(seq)) if seq[i] & 1 and not seq[i - 1] & 1)
        bad += not (len(odd) == k + 1 and runs == 1 and len(set(seq)) == len(seq))
    checker.check(
        "control: the map without the odd-run identity has cycles with one"
        " circuit and k + 1 odd elements, k = 1..29",
        bad == 0,
        f"{bad} failures",
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    if args.quick:
        check_blocks(checker, rng, QUICK_START_BITS, QUICK_RANDOM_STARTS)
    else:
        check_blocks(checker, rng, START_BITS, RANDOM_STARTS)
    check_family(checker)
    check_cycle_identity(checker)
    check_constants(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
