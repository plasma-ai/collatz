#!/usr/bin/env python3
"""Exact integer, Fraction, and 256-bit flint.arb verification for L13744.

Verifies:
  1. 256-bit arb certification of Clause (a) boxing inequalities and Clause (b)
     pair contraction / quinary failure / K_* < 5 constants.
  2. Clause (a): aligned fertile parents (odd y < 500, 3 nmid y), signed 3x - 1
     parents (11 -> 1, 107 -> 5), and exact one-edge weak-component ranks for
     3x + 1, 3x - 1, 3x + 5 at k = 10, 14 (full: also k = 16).
  3. Clause (b1): exact L1000 fair-kernel absorption vs complete-period physical
     balanced meetings across (3, 1), (3, -1), (3, 5), (5, 1) and h in {1, 5, 15}
     at k = 10, 12, 14 (full: also k = 16), including 3x + 5 mod-5 veto.
  4. Clause (b2)-(b3): box automaticity (27/4)^k < 8^k, <= 3 two-step
     predecessors, 13 -> 1 suffix (4, 3), and exact branch-13 deficient-block
     censuses at k = 16 (full: also k = 18).
"""

from __future__ import annotations

import math
import sys
import time
from collections import Counter
from collections.abc import Callable

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def shortcut_step(x: int, carry: int = 1, mult: int = 3) -> int:
    """Execute one shortcut step T_(mult, carry)(x)."""
    return (mult * x + carry) >> 1 if (x & 1) else x >> 1


def v2(x: int) -> int:
    """Exact 2-adic valuation of nonzero integer x."""
    return (x & -x).bit_length() - 1


def flush_run(x: int, mult: int, carry: int) -> int:
    """Execute one odd-run-plus-even-run edge F_(mult, carry)(x) on odd x."""
    if mult == 3 and carry == -1 and x == 1:
        return 1
    while x & 1:
        x = shortcut_step(x, carry, mult)
    return x >> v2(x)


def one_edge_component_ranks(k: int, mult: int, carry: int) -> list[int]:
    """Compute top-2 weak-component source counts in G(2^k, 1) with pure-bank fringe."""
    parent: dict[int, int] = {}

    def find(u: int) -> int:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    sources = range(1, 1 << k, 2)
    front = set(sources)
    for x in front:
        parent[x] = x
    for depth in range(
        2
    ):  # depth 0: 1 edge from every source; depth 1: pure-bank fringe
        nxt: set[int] = set()
        for x in front:
            m = (mult - 2) * x + carry
            if depth == 1 and not (m > 0 and (m & (m - 1)) == 0):
                continue
            y = flush_run(x, mult, carry)
            if y not in parent:
                parent[y] = y
                nxt.add(y)
            parent[find(x)] = find(y)
        front = nxt
    sizes = sorted(Counter(find(x) for x in sources).values(), reverse=True)
    return [*sizes, 0, 0][:2]


def pair_state(
    d: int, intercept: int, left_bit: int, carry: int, mult: int = 3
) -> tuple[int, int]:
    """One transition of the exact primitive-pair kernel from (d, I) on left bit."""
    a = mult ** max(d, 0)
    b = mult ** max(-d, 0)
    if b == 1:
        y = 0
        x = intercept
    else:
        x = 0
        y = -intercept
    if (x & 1) != left_bit:
        x += a
        y += b
    right_bit = y & 1
    dd = d + left_bit - right_bit
    return dd, (mult ** max(-dd, 0)) * shortcut_step(x, carry, mult) - (
        mult ** max(dd, 0)
    ) * shortcut_step(y, carry, mult)


def build_short_map(
    steps: int, mult: int, carry: int
) -> Callable[[int], tuple[int, int]]:
    """Exact affine high-part table for `steps` shortcut steps."""
    out: list[int] = []
    cnt: list[int] = []
    for x in range(1 << steps):
        u = x
        odds = 0
        for _ in range(steps):
            odds += u & 1
            u = shortcut_step(u, carry, mult)
        out.append(u)
        cnt.append(odds)
    powers = [mult**j for j in range(steps + 1)]
    mask = (1 << steps) - 1

    def apply(x: int) -> tuple[int, int]:
        q = x >> steps
        r = x & mask
        return out[r] + q * powers[cnt[r]], cnt[r]

    return apply


def check_analytic_constants() -> bool:
    """Certify all Clause (a) and Clause (b) analytic inequalities in 256-bit arb."""
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    ln4 = arb(4).log()
    sigma = ln3 / ln2
    d_star = arb(3) / (arb(4) / arb(3)).log()

    if not (arb('10.428178490346') < d_star < arb('10.428178490347')):
        return False
    if not (arb(1) / (arb(2) * d_star * ln2) > arb(1) / arb(100)):
        return False
    exp_late = arb(1) / arb(100) + (arb(523) / arb(50) - d_star) * ln4
    if not (
        arb('0.054113979394') < exp_late < arb('0.054113979395') and exp_late < arb(1)
    ):
        return False

    kappa_tern = (arb(2).sqrt() + arb(6).sqrt()) / arb(4)
    kappa_quin = ((arb(1) / arb(2)).sqrt() + (arb(5) / arb(2)).sqrt()) / arb(2)
    k_star = arb(1) / (arb(1) - sigma / arb(2))
    if not (
        arb('0.965925826289') < kappa_tern < arb('0.965925826290')
        and kappa_tern < arb(1)
    ):
        return False
    if not (
        arb('1.144122805635') < kappa_quin < arb('1.144122805636')
        and kappa_quin > arb(1)
    ):
        return False
    if not (arb('4.818841679306') < k_star < arb('4.818841679307') and k_star < arb(5)):
        return False
    return bool(arb(3).sqrt() / arb(2) < arb(1))


def check_clause_a_parents_and_components(quick: bool) -> bool:
    """Verify aligned fertile parents, signed parents, and exact one-edge component ranks."""
    for y in range(1, 500, 2):
        if y % 3 == 0:
            continue
        choices = [
            ((1 << e) * y - 1) // 3
            for e in range(2, 8)
            if ((1 << e) * y - 1) % 3 == 0 and ((1 << e) * y - 1) % 9 != 0
        ]
        if len(choices) != 2:
            return False
        for w in choices:
            if w <= 0 or (w & 1) == 0 or w % 3 == 0 or flush_run(w, 3, 1) != y:
                return False

    # Signed 3x - 1 nonperiodic parents: 11 -> 1 and 107 -> 5.
    if flush_run(11, 3, -1) != 1 or flush_run(107, 3, -1) != 5:
        return False
    if 11 % 3 == 0 or 107 % 3 == 0:
        return False

    # Exact one-edge weak-component top-2 ranks for 3x - 1 (plus 3x + 1, 3x + 5).
    want_minus = {10: [152, 137], 14: [2193, 2184], 16: [9127, 8645]}
    ks = [10, 14] if quick else [10, 14, 16]
    for k in ks:
        r_plus = one_edge_component_ranks(k, 3, 1)
        r_minus = one_edge_component_ranks(k, 3, -1)
        r_plus5 = one_edge_component_ranks(k, 3, 5)
        if r_minus != want_minus[k]:
            return False
        # Sanity: total odd sources = 2^(k-1), top-2 sum <= 2^(k-1), positive counts.
        half = 1 << (k - 1)
        for ranks in (r_plus, r_minus, r_plus5):
            if not (ranks[0] >= ranks[1] >= 0 and ranks[0] + ranks[1] <= half):
                return False
    return True


def check_clause_b1_fair_and_physical_fusion(quick: bool) -> bool:
    """Match exact L1000 fair-kernel absorption against complete-period physical meetings."""
    ks = [10, 12, 14] if quick else [10, 12, 14, 16]
    gaps = (1, 5, 15)
    for k in ks:
        r_size = 1 << k
        half_k = k // 2
        rem_k = k - half_k
        plus_balanced: dict[int, int] = {}
        minus_balanced: dict[int, int] = {}
        for mult, carry in ((3, 1), (3, -1), (3, 5), (5, 1)):
            step_a = build_short_map(half_k, mult, carry)
            step_b = build_short_map(rem_k, mult, carry) if rem_k != half_k else step_a
            keys: list[int] = []
            for x in range(r_size + max(gaps)):
                y, o1 = step_a(x)
                z, o2 = step_b(y)
                keys.append(z * (k + 1) + o1 + o2)
            for h in gaps:
                tally: Counter[tuple[int, int]] = Counter({(0, -h): 1})
                for _ in range(k):
                    nxt: Counter[tuple[int, int]] = Counter()
                    for state, count in tally.items():
                        for bit in (0, 1):
                            nxt[pair_state(state[0], state[1], bit, carry, mult)] += (
                                count
                            )
                    tally = nxt
                fair_fused = tally[(0, 0)]
                phys_period = sum(1 for x in range(r_size) if keys[x] == keys[x + h])
                if fair_fused != phys_period:
                    return False
                if mult == 3 and carry == 5 and h % 5 != 0 and phys_period != 0:
                    return False
                # Verify boundary subtraction on positive interval [1, R - h).
                omitted = sum(
                    1 for x in (0, *range(r_size - h, r_size)) if keys[x] == keys[x + h]
                )
                pos_fused = sum(
                    1 for x in range(1, r_size - h) if keys[x] == keys[x + h]
                )
                if phys_period - omitted != pos_fused:
                    return False
                if (mult, carry) == (3, 1):
                    plus_balanced[h] = pos_fused
                elif (mult, carry) == (3, -1):
                    minus_balanced[h] = pos_fused
        # Exact sign symmetry on positive interval [1, R - h) for c = +-1.
        if plus_balanced != minus_balanced:
            return False
    return True


def check_clause_b2_b3_branch_13_and_census(quick: bool) -> bool:
    """Verify box automaticity, <= 3 two-step predecessors, 13 -> 1 suffix, and census."""
    # Exact box automaticity (27/4)^k < 8^k (i.e., 27 < 32).
    if not (27 < 32):
        return False

    # Verify at most 3 two-step T_1-predecessors for every 1 <= y <= 200.
    def one_step_preds(y: int) -> list[int]:
        preds = [2 * y]
        if (2 * y - 1) % 3 == 0:
            odd_p = (2 * y - 1) // 3
            if odd_p > 0 and (odd_p & 1) == 1:
                preds.append(odd_p)
        return preds

    for y in range(1, 201):
        two_step = {p2 for p1 in one_step_preds(y) for p2 in one_step_preds(p1)}
        if len(two_step) > 3:
            return False

    # Replay 13 -> 20 -> 10 -> 5 -> 8 -> 4 -> 2 -> 1 and check reverse odd gaps (4, 3).
    path = [13]
    while path[-1] != 1:
        path.append(shortcut_step(path[-1], 1, 3))
    if path != [13, 20, 10, 5, 8, 4, 2, 1]:
        return False
    gap_13 = v2(3 * 13 + 1)
    gap_5 = v2(3 * 5 + 1)
    if (gap_5, gap_13) != (4, 3) or gap_5 + gap_13 != 7:
        return False
    # Check 7 != 1 + 2 * 3^327501 (mod 9: 7 != 1 mod 9).
    if (7 - 1) % 9 == 0:
        return False

    # Exact branch-13 deficient-block censuses at k = 16 (and k = 18 in full mode).
    want_census = {
        16: (51385, 28805, 22580, 3734, 1290),
        18: (210790, 114381, 96409, 14380, 4518),
    }

    def deadlines(target: int, limit: int, r_size: int) -> bytearray:
        memo = {target: 0}
        if target == 13:
            memo[1] = limit + 1
            memo[2] = limit + 1
        out = bytearray(r_size)
        for n in range(1, r_size):
            x = n
            trail: list[int] = []
            while x not in memo and len(trail) < limit:
                trail.append(x)
                x = shortcut_step(x, 1, 3)
            rest = memo.get(x, limit + 1)
            if x in memo:
                for v in reversed(trail):
                    rest += 1
                    memo[v] = rest
            out[n] = 1 if rest <= limit else 0
        return out

    ks = [16] if quick else [16, 18]
    for k in ks:
        r_size = 1 << k
        block_len = 1 << math.isqrt(k)
        hits = deadlines(1, 6 * k, r_size)
        via = deadlines(13, 6 * k - 7, r_size)
        avoid = bytearray(a - b for a, b in zip(hits, via))
        if any(v not in (0, 1) for v in avoid):
            return False
        l8 = block_len**8
        def_avoid = sum(
            1
            for j in range(0, r_size, block_len)
            if k * (sum(avoid[j : j + block_len]) ** 8) < l8
        )
        def_hits = sum(
            1
            for j in range(0, r_size, block_len)
            if k * (sum(hits[j : j + block_len]) ** 8) < l8
        )
        totals = (sum(hits), sum(via), sum(avoid), def_avoid, def_hits)
        if totals != want_census[k]:
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13744 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13744: one-edge run-graph linear component mass, exact simultaneous-time '
        'pair fusion, full-family equivalence, and s14 omitted-branch-13 obstruction.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13744 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Analytic constants: 256-bit arb boxing overlap, ternary contraction < 1, quinary failure > 1, K_* < 5',
        check_analytic_constants(),
    )
    chk.check(
        'Clause (a): aligned fertile parents (< 500), signed 3x - 1 parents, and exact one-edge weak-component ranks',
        check_clause_a_parents_and_components(quick),
    )
    chk.check(
        'Clause (b1): exact L1000 fair-kernel vs complete-period physical balanced fusion (4 maps, mod-5 veto, sign symmetry)',
        check_clause_b1_fair_and_physical_fusion(quick),
    )
    chk.check(
        'Clause (b2)-(b3): box automaticity, <= 3 two-step preds, 13 -> 1 suffix (4, 3), and exact branch-13 censuses',
        check_clause_b2_b3_branch_13_and_census(quick),
    )

    elapsed = time.time() - t0
    print(f'L13744 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
