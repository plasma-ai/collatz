#!/usr/bin/env python3
"""Exact checks for L13774: the mantissa-rank structure of a cycle.

The claim is about cycles of the odd map F(x) = (3x + 1)/2^(v_2(3x + 1)) with
at least two states. No such cycle is known, so no instance of the cycle
clauses can be tested. The program checks the finite facts the statement and
the proof rely on, in exact integer arithmetic:

  1. Lists (clause A, list part). On every pair of odd integers below a bound
     with distinct successors greater than 1, and on seeded longer lists with
     built-in nests: the corrections are dyadic cells, nested or disjoint; a
     nest has the form y = 2^h x + j with 0 < 3j + 1 < 2^h; and the lift is
     P(i) = i + A_0 + d_i - h_i.
  2. Cycles of 3x + d, with the actual clock (clauses A and B, proof steps).
     On every cycle with at least two states found for odd d in a range: the
     mean displacement of the lift is A; the lift is the translation by A
     after N adjacent exchanges, each changing the number of cycles of the
     rank permutation by one; N >= gcd(K, A) - 1 with equal parity; and on
     the cycles with N = 1 the adjacent pairs, the exchange after K/2 steps
     and the identity d S = -(2^(A/2) + 3^(K/2)) (U_(i+1) - U_i).
  3. Negative controls on those cycles for d > 1: laminarity fails, the raw
     clock fails, the divisibility of clause B by 2^(A/2) + 3^(K/2) fails, and
     the divisibility of a full-return forcing by 2^A - 3^K fails.
  4. Clause C, the lists: two lists of 17 odd integers and one orbit segment
     of 17 odd states lie in the relaxed class, and each of their 272 forcing
     sums has stripped numerator above 2^27 - 3^17 = 5077565.
  5. Clause C, record pairs: the pairs are recomputed by integer comparisons,
     and on words of record pairs the arcs of the rational cycle are pairwise
     disjoint and the lift is the translation by A; controls in two coprime
     pairs that are not record pairs.

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/evidence/main.py

The full run takes a few seconds; ``--quick`` takes under a second and
reports its reduced ranges. Arithmetic is exact: Python integers only.
"""

from __future__ import annotations

import itertools
import math
import time

from tools import Checker, evidence_parser

# the two lists of clause C, in mantissa order
LIST_ONE = (
    265, 139, 577, 151, 79, 641, 167, 175, 91,
    371, 193, 205, 431, 217, 115, 485, 247,
)  # fmt: skip
LIST_TWO = (
    2119, 17665, 4423, 2305, 583, 4807, 2497, 1399, 11527,
    2887, 3073, 12437, 6337, 1591, 799, 6535, 1639,
)  # fmt: skip
# the successors of the first list, in the same order
LIST_ONE_SUCCESSORS = (
    199, 209, 433, 227, 119, 481, 251, 263, 137,
    557, 145, 77, 647, 163, 173, 91, 371,
)  # fmt: skip
# the start of the orbit segment of clause C
SEGMENT_START = 73254049
# the divisor 2^27 - 3^17 of clause C
DIVISOR_17 = 5077565
# the record pairs (K, ceil(K log_2 3)) with K <= 700
RECORD_PAIRS = (
    (1, 2), (3, 5), (5, 8), (17, 27), (29, 46), (41, 65),
    (94, 149), (147, 233), (200, 317), (253, 401), (306, 485),
)  # fmt: skip


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    if n <= 0:
        msg = f'v2 requires a positive integer, got {n}'
        raise ValueError(msg)
    return (n & -n).bit_length() - 1


def odd_step(x: int, d: int = 1) -> int:
    """Return the odd part of 3x + d."""
    n = 3 * x + d
    return n >> v2(n)


def floor_log2(n: int, q: int) -> int:
    """Return floor(log_2(n/q)) for positive integers n and q."""
    m = n.bit_length() - q.bit_length()
    if (n << max(-m, 0)) < (q << max(m, 0)):
        m -= 1
    return m


def strip_23(n: int) -> int:
    """Return |n| with every factor 2 and 3 removed, and 0 for n = 0."""
    n = abs(n)
    if n == 0:
        return 0
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n


def count_cycles(perm: list[int]) -> int:
    """Return the number of cycles of a permutation of range(len(perm))."""
    seen = [False] * len(perm)
    count = 0
    for start in range(len(perm)):
        if seen[start]:
            continue
        count += 1
        i = start
        while not seen[i]:
            seen[i] = True
            i = perm[i]
    return count


class Lift:
    """The mantissa ranks of K sources n/q and the lift of their successors.

    The sources are the rationals ``n/q`` for ``n`` in ``sources``, with one
    odd denominator ``q``; the successor of a source x is the rational
    ``s/q`` with ``2^e s = 3n + dq``, the image of x under x -> 3x + d
    divided by a power of two. Ranks run over the sources sorted by mantissa
    U = x / 2^floor(log_2 x), and index i + K stands for twice the value at
    index i. All values are kept as integers on the common scale
    ``q * 2^M``:

    - ``z[i]`` is the mantissa U_i, in [q 2^M, q 2^(M+1));
    - ``w[i]`` is the precision C_i = 2^(-floor(log_2 x_i)), times 2^M;
    - the correction of rank i is [3 z[i], 3 z[i] + d q w[i]);
    - ``lift[i]`` is the index P(i) of its right end among the lifted
      successor mantissas.
    """

    def __init__(
        self: Lift,
        sources: list[int],
        successors: list[int],
        d: int = 1,
        q: int = 1,
    ) -> None:
        """Sort the sources by mantissa and compute the lift."""
        count = len(sources)
        logs = [floor_log2(n, q) for n in sources]
        logs_s = [floor_log2(n, q) for n in successors]
        top = max(logs + logs_s)
        scaled = [n << (top - m) for n, m in zip(sources, logs)]
        order = sorted(range(count), key=lambda t: scaled[t])
        self.count = count
        self.d = d
        self.q = q
        self.top = top
        self.x = [sources[t] for t in order]
        self.y = [successors[t] for t in order]
        self.logs = [logs[t] for t in order]
        self.z = [scaled[t] for t in order]
        self.w = [1 << (top - logs[t]) for t in order]
        scaled_s = [successors[t] << (top - logs_s[t]) for t in order]
        self.distinct = len(set(self.z)) == count and len(set(scaled_s)) == count
        rank_s = {value: r for r, value in enumerate(sorted(set(scaled_s)))}
        self.pi = [rank_s[value] for value in scaled_s]
        self.right = [3 * z + d * q * w for z, w in zip(self.z, self.w)]
        self.raw = [floor_log2(3 * z, q) - top for z in self.z]
        self.band = [floor_log2(r, q) - top for r in self.right]
        # the right end is the lifted mantissa of the successor
        self.consistent = all(
            self.right[i] == scaled_s[i] << self.band[i] for i in range(count)
        )
        self.lift = [self.pi[i] + count * self.band[i] for i in range(count)]

    def lifted(self: Lift, i: int) -> int:
        """Return P(i) for any integer index i."""
        turns, r = divmod(i, self.count)
        return self.lift[r] + turns * self.count

    def precision(self: Lift, i: int) -> int:
        """Return 2^M C_i for an index i >= 0."""
        turns, r = divmod(i, self.count)
        return self.w[r] << turns

    def mantissa(self: Lift, i: int) -> int:
        """Return q 2^M U_i for an index i >= 0."""
        turns, r = divmod(i, self.count)
        return self.z[r] << turns

    def mean_displacement(self: Lift) -> tuple[int, int]:
        """Return the quotient and remainder of sum(P(i) - i) by K."""
        total = sum(self.lift[i] - i for i in range(self.count))
        return divmod(total, self.count)

    def inversions(self: Lift) -> tuple[list[int], list[int], list[tuple[int, int]]]:
        """Return the counts d_i, h_i and the inverted pairs of the lift.

        A pair is (i, j) with 0 <= i < K, j > i and P(j) < P(i); d_i counts
        the pairs that start at i, and h_i the indices j < i with P(j) > P(i).
        """
        count = self.count
        disp = [self.lift[i] - i for i in range(count)]
        spread = max(disp) - min(disp)
        below = [0] * count
        above = [0] * count
        pairs = []
        for i in range(count):
            for j in range(i + 1, i + spread + 1):
                if self.lifted(j) < self.lift[i]:
                    below[i] += 1
                    pairs.append((i, j))
            for j in range(i - spread, i):
                if self.lifted(j) > self.lift[i]:
                    above[i] += 1
        return below, above, pairs

    def cells(self: Lift) -> tuple[list[int], list[int], list[tuple[int, int]], int]:
        """Compare every correction with every other one and every translate.

        Returns, for the K corrections on the cover: the number of
        corrections properly inside each, the number properly containing
        each, the nests as pairs (outer rank, inner rank), and the number of
        unordered pairs that meet without one containing the other.
        """
        count = self.count
        reach = (2 + self.d).bit_length() + 1
        inside = [0] * count
        outside = [0] * count
        nests = []
        crossing = 0
        for i in range(count):
            left_i = (3 * self.z[i]) << reach
            right_i = self.right[i] << reach
            for j in range(count):
                for turn in range(-reach, reach + 1):
                    if j == i and turn == 0:
                        continue
                    left_j = (3 * self.z[j]) << (reach + turn)
                    right_j = self.right[j] << (reach + turn)
                    if right_j <= left_i or right_i <= left_j:
                        continue
                    if left_i < left_j and right_j < right_i:
                        inside[i] += 1
                        nests.append((i, j))
                    elif left_j < left_i and right_i < right_j:
                        outside[i] += 1
                    else:
                        crossing += 1
        return inside, outside, nests, crossing // 2

    def forcing(self: Lift, i: int, steps: int) -> tuple[int, int]:
        """Return 2^M sum_t 3^(steps-1-t) C_(P^t(i)) and the index P^steps(i)."""
        total = 0
        for _ in range(steps):
            total = 3 * total + self.precision(i)
            i = self.lifted(i)
        return total, i


def find_cycles(d: int, seed_max: int, steps: int = 400) -> list[tuple[int, ...]]:
    """Return the cycles of x -> odd part of 3x + d met from odd seeds.

    Each odd seed up to ``seed_max`` is followed for at most ``steps`` odd
    steps and dropped if it passes 2^64. A cycle is listed once, from its
    least state.
    """
    found: dict[tuple[int, ...], None] = {}
    for seed in range(1, seed_max + 1, 2):
        x = seed
        index: dict[int, int] = {}
        path = []
        closed = False
        for t in range(steps):
            if x in index:
                closed = True
                break
            if x >> 64:
                break
            index[x] = t
            path.append(x)
            x = odd_step(x, d)
        if not closed:
            continue
        cycle = path[index[x] :]
        k = cycle.index(min(cycle))
        found[tuple(cycle[k:] + cycle[:k])] = None
    return list(found)


def check_lists(chk: Checker, *, quick: bool) -> None:
    """Check clause A on lists: dyadic cells, laminarity and the lift."""
    bound = 200 if quick else 800
    eligible = 0
    nested = 0
    ok_cell = ok_laminar = ok_formula = ok_nest = ok_clock = True
    for a, b in itertools.combinations(range(3, bound, 2), 2):
        fa, fb = odd_step(a), odd_step(b)
        if fa == 1 or fb == 1 or fa == fb:
            continue
        eligible += 1
        s = Lift([a, b], [fa, fb])
        ok_clock = ok_clock and s.distinct and s.consistent and s.raw == s.band
        # each correction is the dyadic cell [3x, 3x + 1) in units of C
        ok_cell = ok_cell and all(
            (3 * s.z[i]) % s.w[i] == 0 and s.right[i] - 3 * s.z[i] == s.w[i]
            for i in range(2)
        )
        below, above, _ = s.inversions()
        inside, outside, nests, crossing = s.cells()
        ok_laminar = ok_laminar and crossing == 0
        clock = sum(s.raw)
        ok_formula = ok_formula and inside == below and outside == above
        ok_formula = ok_formula and all(
            s.lift[i] == i + clock + inside[i] - outside[i] for i in range(2)
        )
        for outer, inner in nests:
            nested += 1
            x, y = s.x[outer], s.x[inner]
            # y = 2^h x + j with j < 2^h, so h is the difference of bit lengths
            h = y.bit_length() - x.bit_length()
            j = y - (x << h)
            good = h >= 3 and j % 2 == 1 and 0 < 3 * j + 1 < (1 << h)
            ok_nest = ok_nest and good and y > 8 * x
    want = (4534, 26) if quick else (77693, 212)
    chk.check(
        f'pairs below {bound}: corrections are dyadic cells and the raw clock is the actual clock',
        ok_cell and ok_clock,
    )
    chk.check(
        f'pairs below {bound}: {want[0]} eligible pairs, no two cells cross',
        ok_laminar and eligible == want[0],
        f'eligible={eligible}',
    )
    chk.check(
        f'pairs below {bound}: P(i) = i + A_0 + d_i - h_i with the cell counts',
        ok_formula,
    )
    chk.check(
        f'pairs below {bound}: {want[1]} nests, each y = 2^h x + j with 0 < 3j + 1 < 2^h and h >= 3',
        ok_nest and nested == want[1],
        f'nested={nested}',
    )

    # seeded lists with chains of nests
    trials = 40 if quick else 2000
    state = 20261210
    built = 0
    deepest = 0
    total_nests = 0
    ok_long = True
    while built < trials:
        values = []
        for _ in range(3):
            state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            x = 2 * ((state >> 33) % 2000) + 3
            values.append(x)
            for _ in range(3):
                state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
                h = 3 + (state >> 40) % 3
                j = 2 * ((state >> 20) % (((1 << h) - 2) // 6 + 1)) + 1
                if 3 * j + 1 < (1 << h):
                    x = (x << h) + j
                    values.append(x)
        for _ in range(4):
            state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            values.append(2 * ((state >> 30) % 100000) + 3)
        values = sorted(set(values))
        successors = [odd_step(x) for x in values]
        if 1 in successors or len(set(successors)) < len(values):
            continue
        built += 1
        s = Lift(values, successors)
        below, above, _ = s.inversions()
        inside, outside, nests, crossing = s.cells()
        clock = sum(s.raw)
        ok_long = ok_long and s.distinct and s.consistent and s.raw == s.band
        ok_long = ok_long and all(
            (3 * s.z[i]) % s.w[i] == 0 and s.right[i] - 3 * s.z[i] == s.w[i]
            for i in range(s.count)
        )
        ok_long = ok_long and crossing == 0 and inside == below and outside == above
        ok_long = ok_long and all(
            s.lift[i] == i + clock + inside[i] - outside[i] for i in range(s.count)
        )
        deepest = max(deepest, max(outside))
        total_nests += len(nests)
    want_long = (3, 393) if quick else (4, 19795)
    chk.check(
        f'{trials} seeded lists with chains of nests: dyadic cells, laminar, and the lift formula holds',
        ok_long,
    )
    chk.check(
        f'the seeded lists reach depth {want_long[0]} and hold {want_long[1]} nests',
        (deepest, total_nests) == want_long,
        f'depth={deepest}, nests={total_nests}',
    )


def sort_by_exchanges(s: Lift, clock: int) -> tuple[int, bool, int]:
    """Sort the lift down to the translation by adjacent exchanges.

    Returns the number of exchanges, whether every exchange changed the
    number of cycles of the rank permutation by exactly one, and the number
    of cycles at the end.
    """
    count = s.count
    values = [s.lift[i] - clock for i in range(count)]
    shift = clock % count
    cycles = count_cycles([(v + shift) % count for v in values])
    steps = 0
    by_one = True
    while True:
        for k in range(count):
            nxt = values[k + 1] if k + 1 < count else values[0] + count
            if values[k] > nxt:
                break
        else:
            break
        if k + 1 < count:
            values[k], values[k + 1] = values[k + 1], values[k]
        else:
            values[k], values[0] = values[0] + count, values[k] - count
        steps += 1
        now = count_cycles([(v + shift) % count for v in values])
        by_one = by_one and abs(now - cycles) == 1
        cycles = now
    return steps, by_one and values == list(range(count)), cycles


def check_single_nest(
    s: Lift, clock: int, pair: tuple[int, int]
) -> tuple[bool, bool, int]:
    """Check clause B on a cycle of 3x + d with one inverted pair.

    Returns whether every structural conclusion and the weighted identity
    hold, whether 2^(A/2) + 3^(K/2) divides the stripped forcing sum of some
    pair, and the first stripped forcing sum.
    """
    count = s.count
    p, j = pair
    if j != p + 1 or count % 2 or clock % 2 or math.gcd(count, clock) != 2:
        return False, False, 0
    half, a = count // 2, clock // 2
    plus = (1 << a) + 3**half
    ok = plus % 2 == 1 and plus % 3 != 0
    unit = False
    covered = set()
    first = 0
    for t in range(half):
        i = p + t * clock
        covered.update((i % count, (i + 1) % count))
        low, end_low = s.forcing(i, half)
        high, end_high = s.forcing(i + 1, half)
        # the ends are exchanged after K/2 steps
        ok = ok and end_low == i + 1 + a * count and end_high == i + a * count
        gap = s.mantissa(i + 1) - s.mantissa(i)
        ok = ok and gap > 0
        # d q S = -(2^a + 3^(K/2)) (U_(i+1) - U_i), on the scale q 2^M
        ok = ok and s.d * s.q * (high - low) == -plus * gap
        stripped = strip_23(high - low)
        ok = ok and stripped > 0
        ok = ok and stripped % (plus // math.gcd(plus, s.d)) == 0
        unit = unit or stripped % plus == 0
        if t == 0:
            first = stripped
    return ok and len(covered) == count, unit, first


def check_cycles(chk: Checker, *, quick: bool) -> None:
    """Check the proof steps of clauses A and B on cycles of 3x + d."""
    d_max, seed_max = (35, 201) if quick else (151, 1001)
    found = 0
    single = 0
    crossing_cycles = 0
    clock_cycles = 0
    ok_mean = ok_bound = ok_formula = ok_sort = ok_full = True
    ok_single = True
    unit_holds = 0
    witness_11 = None
    witness_7 = None
    full_5 = {}
    for d in range(1, d_max + 1, 2):
        for cycle in find_cycles(d, seed_max):
            count = len(cycle)
            if count < 2:
                continue
            found += 1
            s = Lift(list(cycle), [odd_step(x, d) for x in cycle], d)
            clock = sum(v2(3 * x + d) for x in cycle)
            ok_mean = ok_mean and s.distinct and s.consistent
            ok_mean = ok_mean and s.mean_displacement() == (clock, 0)
            below, above, pairs = s.inversions()
            n_inv = len(pairs)
            g = math.gcd(count, clock)
            ok_bound = ok_bound and n_inv >= g - 1 and (n_inv - g + 1) % 2 == 0
            ok_formula = ok_formula and all(
                s.lift[i] == i + clock + below[i] - above[i] for i in range(count)
            )
            steps, by_one, cycles_end = sort_by_exchanges(s, clock)
            ok_sort = ok_sort and by_one and steps == n_inv and cycles_end == g
            ok_sort = ok_sort and count_cycles(s.pi) == 1
            _, _, _, crossing = s.cells()
            crossing_cycles += crossing > 0
            clock_cycles += s.raw != s.band
            # the cycle equation on the cover: d q W_i = (2^A - 3^K) U_i
            big = (1 << clock) - 3**count
            sums = []
            for i in range(count):
                total, end = s.forcing(i, count)
                ok_full = ok_full and end == i + clock * count
                ok_full = ok_full and d * total == big * s.z[i]
                sums.append(total)
            if d == 5:
                least = min(
                    strip_23((sums[j % count] << (j // count)) - sums[i])
                    for i in range(count)
                    for j in range(i + 1, i + count)
                )
                full_5[cycle[0]] = (count, clock, big, least)
            if n_inv == 1:
                single += 1
                ok, unit, first = check_single_nest(s, clock, pairs[0])
                ok_single = ok_single and ok
                unit_holds += unit
                if d == 11 and cycle[0] == 13:
                    witness_11 = (count, clock, first, crossing)
                if d == 7 and cycle[0] == 5:
                    witness_7 = (count, clock, sum(s.raw), first)
    want = (35, 7, 16, 18) if quick else (244, 32, 156, 156)
    chk.check(
        f'3x + d, odd d <= {d_max}, seeds <= {seed_max}: {want[0]} cycles with K >= 2, mean displacement A',
        ok_mean and found == want[0],
        f'found={found}',
    )
    chk.check(
        'on each: P(i) = i + A + d_i - h_i with the inversion counts',
        ok_formula,
    )
    chk.check(
        'on each: N adjacent exchanges reach the translation by A, each changing the cycle count by one',
        ok_sort,
    )
    chk.check(
        'on each: N >= gcd(K, A) - 1 and N = gcd(K, A) - 1 mod 2',
        ok_bound,
    )
    chk.check(
        'on each: d W_i = (2^A - 3^K) U_i for the full-return sums',
        ok_full,
    )
    chk.check(
        f'{want[1]} cycles have N = 1: gcd 2, adjacent pair, partition, exchange after K/2 steps, weighted identity',
        ok_single and single == want[1],
        f'single={single}',
    )
    chk.check(
        'witness, 3x + 11 through 13: K = 8, A = 14, stripped forcing 19, five crossings',
        witness_11 == (8, 14, 19, 5),
        f'{witness_11}',
    )
    # negative controls: what the unit offset gives must fail for d > 1
    chk.check(
        f'control: the cells of {want[2]} of these cycles cross (laminarity fails for d > 1)',
        crossing_cycles == want[2] and want[2] > 0,
        f'crossing={crossing_cycles}',
    )
    chk.check(
        f'control: the raw clock differs from the actual clock on {want[3]} of these cycles',
        clock_cycles == want[3] and want[3] > 0,
        f'clock={clock_cycles}',
    )
    chk.check(
        'control, 3x + 7 through 5: K = 2, A = 4, raw clock 3, stripped forcing 1 not divisible by 7',
        witness_7 == (2, 4, 3, 1),
        f'{witness_7}',
    )
    chk.check(
        'control: on the cycles with N = 1, 2^(A/2) + 3^(K/2) divides the stripped forcing of no pair',
        unit_holds == 0 and single > 0,
        f'unit_holds={unit_holds}',
    )
    want_5 = {
        19: (3, 5, 5, 1),
        23: (3, 5, 5, 1),
        187: (17, 27, DIVISOR_17, 1015513),
        347: (17, 27, DIVISOR_17, 1015513),
    }
    chk.check(
        'control, 3x + 5: the least stripped full-return forcing is not a multiple of 2^A - 3^K',
        full_5 == want_5 and all(v[3] % v[2] for v in full_5.values()),
        f'{full_5}',
    )


def relaxed_profile(sources: tuple[int, ...] | list[int]) -> dict[str, object]:
    """Return the facts of clause C for a list of odd integers."""
    count = len(sources)
    successors = [odd_step(x) for x in sources]
    s = Lift(list(sources), successors)
    clock = sum(s.raw)
    in_class = (
        len(set(sources)) == count
        and all(x > 1 and x % 2 == 1 and x % 3 != 0 for x in sources)
        and len(set(successors)) == count
        and min(successors) > 1
        and s.distinct
        and s.consistent
        and count_cycles(s.pi) == 1
        and (1 << clock) > 3**count
    )
    # the successor of rank i against the source at rank pi(i)
    for i in range(count):
        y, x = s.y[i], s.x[s.pi[i]]
        same_length = y.bit_length() == x.bit_length()
        same_half = (y >> (y.bit_length() - 2)) == (x >> (x.bit_length() - 2))
        in_class = in_class and same_length and same_half
    sums = []
    returns = True
    for i in range(count):
        total, end = s.forcing(i, count)
        returns = returns and end == i + clock * count
        sums.append(total)
    stripped = {
        (i, j): strip_23((sums[j % count] << (j // count)) - sums[i])
        for i in range(count)
        for j in range(i + 1, i + count)
    }
    _, _, pairs = s.inversions()
    _, _, _, crossing = s.cells()
    return {
        'ordered': s.x == list(sources),
        'in_class': in_class and returns,
        'clock': clock,
        'translation': all(s.lift[i] == i + clock for i in range(count)),
        'inversions': len(pairs),
        'crossing': crossing,
        'exact': sum(s.y[i] == s.x[s.pi[i]] for i in range(count)),
        'pairs': len(stripped),
        'least': min(stripped.values()),
        'where': sorted(k for k, v in stripped.items() if v == min(stripped.values())),
        'successors': successors,
    }


def check_forcing_lists(chk: Checker) -> None:
    """Check the lists of clause C against the divisor 2^27 - 3^17."""
    chk.check(
        '2^27 - 3^17 = 5077565, and 17 is odd, so only full returns exist',
        DIVISOR_17 == (1 << 27) - 3**17,
    )
    one = relaxed_profile(LIST_ONE)
    chk.check(
        'first list: 17 states in mantissa order, in the relaxed class, A = 27, P(i) = i + 27, no nest',
        one['ordered'] is True
        and one['in_class'] is True
        and one['clock'] == 27
        and one['translation'] is True
        and one['inversions'] == 0
        and one['crossing'] == 0,
        f'{one}',
    )
    chk.check(
        'first list: successors as stated on the card',
        one['successors'] == list(LIST_ONE_SUCCESSORS),
    )
    chk.check(
        'first list: 272 forcing sums, least stripped numerator 6108389 > 5077565, at (1, 3), (4, 6), (11, 13)',
        one['pairs'] == 272
        and one['least'] == 6108389
        and one['least'] > DIVISOR_17
        and one['where'] == [(1, 3), (4, 6), (11, 13)],
        f'least={one["least"]}, where={one["where"]}',
    )
    two = relaxed_profile(LIST_TWO)
    chk.check(
        'second list: in mantissa order, in the relaxed class, A = 27, P(i) = i + 27, no nest',
        two['ordered'] is True
        and two['in_class'] is True
        and two['clock'] == 27
        and two['translation'] is True
        and two['inversions'] == 0
        and two['crossing'] == 0,
        f'{two}',
    )
    chk.check(
        'second list: 272 forcing sums, least stripped numerator 5948261 > 5077565, at (14, 16)',
        two['pairs'] == 272
        and two['least'] == 5948261
        and two['least'] > DIVISOR_17
        and two['where'] == [(14, 16)],
        f'least={two["least"]}, where={two["where"]}',
    )
    segment = [SEGMENT_START]
    for _ in range(17):
        segment.append(odd_step(segment[-1]))
    three = relaxed_profile(segment[:17])
    chk.check(
        'orbit segment from 73254049: 17 odd states, the next is 70482797, 16 successors are states of the list',
        segment[17] == 70482797 and three['exact'] == 16,
        f'{segment[17]}, exact={three["exact"]}',
    )
    chk.check(
        'orbit segment: in the relaxed class, A = 27, P(i) = i + 27, no nest, least stripped numerator 6108389 > 5077565',
        three['in_class'] is True
        and three['clock'] == 27
        and three['translation'] is True
        and three['inversions'] == 0
        and three['crossing'] == 0
        and three['pairs'] == 272
        and three['least'] == 6108389
        and three['least'] > DIVISOR_17,
        f'{three}',
    )
    # control: a list of the class on which the estimate holds
    small = relaxed_profile((35, 23, 61))
    chk.check(
        'control, the list 35, 23, 61: in the class with A = 5, divisor 5, and a stripped numerator 1 < 5',
        small['ordered'] is True
        and small['in_class'] is True
        and small['clock'] == 5
        and small['least'] == 1
        and (0, 2) in small['where'],
        f'{small}',
    )


def record_pairs(k_max: int) -> list[tuple[int, int]]:
    """Return the pairs (K, ceil(K log_2 3)) with a record residual, K <= k_max.

    The residual 2^A / 3^K of K is compared with the least earlier one by
    integers: 2^A 3^k < 2^a 3^K.
    """
    records: list[tuple[int, int]] = []
    for count in range(1, k_max + 1):
        clock = (3**count).bit_length()
        if not records:
            records.append((count, clock))
            continue
        k, a = records[-1]
        if (1 << clock) * 3**k < (1 << a) * 3**count:
            records.append((count, clock))
    return records


def word_numerators(word: list[int]) -> list[int]:
    """Return the numerators over 2^A - 3^K of the rational cycle of a word."""
    count = len(word)
    out = []
    for r in range(count):
        rotated = word[r:] + word[:r]
        total = 0
        prefix = 0
        for t in range(count):
            total += 3 ** (count - 1 - t) << prefix
            prefix += rotated[t]
        out.append(total)
    return out


def word_lift(word: list[int], *, cleared: bool) -> tuple[Lift, bool]:
    """Return the lift of the rational cycle of a word, and its sanity.

    With ``cleared`` false the states are the rationals n/(2^A - 3^K) under
    3x + 1; with ``cleared`` true they are the integers of the cycle of
    3x + q, q the reduced denominator.
    """
    count = len(word)
    clock = sum(word)
    big = (1 << clock) - 3**count
    nums = word_numerators(word)
    sane = big > 0 and all(n % 2 == 1 for n in nums) and len(set(nums)) == count
    sane = sane and all(
        3 * nums[t] + big == nums[(t + 1) % count] << word[t] for t in range(count)
    )
    if cleared:
        common = math.gcd(big, *nums)
        states = [n // common for n in nums]
        s = Lift(states, states[1:] + states[:1], big // common, 1)
    else:
        s = Lift(nums, nums[1:] + nums[:1], 1, big)
    sane = sane and s.distinct and s.consistent
    sane = sane and s.mean_displacement() == (clock, 0)
    return s, sane


def disjoint_translation(s: Lift, clock: int) -> bool:
    """Return whether no two arcs meet and the lift is the translation."""
    inside, outside, _, crossing = s.cells()
    return (
        crossing == 0
        and not any(inside)
        and not any(outside)
        and all(s.lift[i] == i + clock for i in range(s.count))
    )


def sample_words(count: int, clock: int, number: int) -> list[list[int]]:
    """Return seeded words of K positive exponents with sum A, and two fixed ones."""
    words = [
        [1] * (count - 1) + [clock - count + 1],
        [(t + 1) * clock // count - t * clock // count for t in range(count)],
    ]
    state = 1000003 * count + clock
    for _ in range(number):
        word = [1] * count
        for _ in range(clock - count):
            state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            word[(state >> 33) % count] += 1
        words.append(word)
    return words


def all_words(count: int, clock: int) -> list[list[int]]:
    """Return every word of ``count`` positive exponents with sum ``clock``."""
    words = []
    for cuts in itertools.combinations(range(1, clock), count - 1):
        ends = (0, *cuts, clock)
        words.append([ends[t + 1] - ends[t] for t in range(count)])
    return words


def check_record_pairs(chk: Checker, *, quick: bool) -> None:
    """Check clause C on record pairs and its controls."""
    records = record_pairs(700)
    chk.check(
        'the record pairs with K <= 700, by integer comparisons, are the eleven listed',
        tuple(records) == RECORD_PAIRS,
        f'{records}',
    )
    chk.check(
        'each record pair has gcd(K, A) = 1 and 2^A > 3^K',
        all(math.gcd(k, a) == 1 and (1 << a) > 3**k for k, a in records),
    )
    # K (A - K log_2 3) > 1 exactly when 2^(K A - 1) > 3^(K K)
    wide = [(k, a) for k, a in records if (1 << (k * a - 1)) > 3 ** (k * k)]
    chk.check(
        'A - K log_2 3 > 1/K at the record pairs (29, 46), (94, 149), (147, 233), (200, 317), (253, 401) only',
        wide == [(29, 46), (94, 149), (147, 233), (200, 317), (253, 401)],
        f'{wide}',
    )
    plan = [(3, 5, None), (5, 8, None), (17, 27, 20 if quick else 1000)]
    if not quick:
        plan += [(29, 46, 300), (41, 65, 150), (94, 149, 30), (147, 233, 6)]
    for count, clock, number in plan:
        if number is None:
            words = all_words(count, clock)
            label = f'all {len(words)} words'
        else:
            words = sample_words(count, clock, number)
            label = f'{len(words)} words'
        ok = True
        denominators = set()
        for word in words:
            s, sane = word_lift(word, cleared=False)
            ok = ok and sane and disjoint_translation(s, clock)
            if count <= 17:
                t, sane = word_lift(word, cleared=True)
                ok = ok and sane and disjoint_translation(t, clock)
                denominators.add(t.d)
        chk.check(
            f'record pair ({count}, {clock}), {label}: arcs pairwise disjoint and P(i) = i + {clock}',
            ok,
        )
        if count <= 17:
            chk.check(
                f'record pair ({count}, {clock}): the same after clearing the denominator, every offset above 1',
                ok and min(denominators) > 1,
                f'{sorted(denominators)[:4]}',
            )
    # controls: coprime pairs that are not record pairs
    crossing_words = 0
    words = all_words(4, 7)
    for word in words:
        s, _ = word_lift(word, cleared=False)
        _, _, _, crossing = s.cells()
        crossing_words += crossing > 0
    chk.check(
        'control, the pair (4, 7): the arcs of 12 of the 20 words cross, those of the other 8 are disjoint',
        len(words) == 20 and crossing_words == 12,
        f'{crossing_words} of {len(words)}',
    )
    counts = []
    for word in ([1, 1, 1, 1, 5], [1, 1, 1, 4, 2]):
        s, sane = word_lift(word, cleared=False)
        _, _, pairs = s.inversions()
        counts.append((sane, len(pairs)))
    chk.check(
        'control, the pair (5, 9): the words 11115 and 11142 have 2 and 0 inverted pairs',
        counts == [(True, 2), (True, 0)],
        f'{counts}',
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13774 checks and return the process exit code."""
    parser = evidence_parser(
        'Check L13774: mantissa ranks of a cycle, the single-nest return, and the limits of the structure.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13774 checks [{"quick" if quick else "full"}]')
    if quick:
        print(
            '  reduced ranges: pairs below 200, 40 seeded lists, d <= 35 with '
            'seeds <= 201, record pairs up to K = 17'
        )

    check_lists(chk, quick=quick)
    check_cycles(chk, quick=quick)
    check_forcing_lists(chk)
    check_record_pairs(chk, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
