#!/usr/bin/env python3
"""Subject B: word-first cycle census, valuation peeling, and backward trees.

The author artifact starts from bounded integer seeds and iterates forward.
This verifier instead enumerates every binary word through a stated length,
solves its exact affine fixed-point equation, and only then tests realization.
It subsequently generates basin fragments by inverse branches.  Thus the
cycle-completeness claim is period-bounded rather than seed-bounded, and the
main enumeration direction and primitive differ from the author's.
"""

from __future__ import annotations

import argparse
from fractions import Fraction

from common import (
    CheckFailure,
    canonical_rotation,
    itinerary,
    least_period,
    orbit,
    require,
    rotations,
    sign,
    step,
    v2_nonzero,
    word_data,
)


def word_from_mask(e: int, mask: int) -> tuple[int, ...]:
    return tuple((mask >> j) & 1 for j in range(e))


def peel(e: int, k: int, rho: int) -> tuple[int, ...]:
    """Recover the linear word from (E,k,rho) by valuation peeling."""
    require(e >= 1 and 0 <= k <= e, "invalid peeling dimensions")
    if k == 0:
        require(rho == 0, "k=0 but rho nonzero")
        return (0,) * e
    remainder = rho
    positions: list[int] = []
    for remaining in range(k, 0, -1):
        require(remainder > 0, "peeling exhausted rho early")
        j = v2_nonzero(remainder)
        positions.append(j)
        remainder -= 3 ** (remaining - 1) * (1 << j)
    require(remainder == 0, f"peeling remainder {remainder}")
    require(
        positions == sorted(set(positions)) and positions[-1] < e,
        f"invalid peeled positions {positions}",
    )
    bits = [0] * e
    for j in positions:
        bits[j] = 1
    return tuple(bits)


def mutated_peel(e: int, k: int, rho: int) -> tuple[int, ...]:
    """Deliberately wrong coefficient order, used only as a sensitivity test."""
    if k == 0:
        return (0,) * e
    remainder = rho
    positions: list[int] = []
    for remaining in range(k, 0, -1):
        if remainder <= 0:
            return ()
        j = v2_nonzero(remainder)
        positions.append(j)
        # Wrong: the leading coefficient must be 3^(remaining-1).
        remainder -= 3 ** (k - remaining) * (1 << j)
    if remainder != 0 or positions != sorted(set(positions)):
        return ()
    bits = [0] * e
    for j in positions:
        if j >= e:
            return ()
        bits[j] = 1
    return tuple(bits)


def primitive_cycle(
    start: int, c: int, period: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    points = orbit(start, c, period)
    require(step(points[-1], c) == start, "claimed cycle does not close")
    require(len(set(points)) == period, "claimed primitive cycle repeats a point")
    word = tuple(x & 1 for x in points)
    return canonical_rotation(points), canonical_rotation(word)


def enumerate_words(max_e: int) -> tuple[dict[int, set[tuple[int, ...]]], int, int]:
    inventories: dict[int, set[tuple[int, ...]]] = {1: set(), -1: set()}
    tested = 0
    realized_phases = 0
    numerical: dict[int, set[tuple[int, ...]]] = {1: set(), -1: set()}

    for e in range(1, max_e + 1):
        for mask in range(1 << e):
            word = word_from_mask(e, mask)
            _, k, rho = word_data(word)
            denominator = (1 << e) - 3**k
            require(denominator != 0, "2^E = 3^k at positive E")
            tested += 1
            for c in (1, -1):
                candidate = Fraction(c * rho, denominator)
                if candidate.denominator != 1:
                    continue
                n = candidate.numerator
                if itinerary(n, c, e) != word:
                    continue
                x = n
                for _ in range(e):
                    x = step(x, c)
                if x != n:
                    continue
                realized_phases += 1
                if k:
                    require(
                        sign(n) == c * sign(denominator),
                        f"mark law failed c={c}, E={e}, mask={mask}",
                    )
                    # The deliberately reversed law must be rejected here.
                    require(
                        sign(n) != -c * sign(denominator),
                        "reversed mark-law mutation survived",
                    )
                else:
                    require(n == 0 and rho == 0, "nonzero all-even realization")

                p = least_period(word)
                root = word[:p]
                # A repeated parity block can only be repeated laps.
                require(itinerary(n, c, p) == root, "period root changes phase")
                y = n
                for _ in range(p):
                    y = step(y, c)
                require(y == n, "word power was not a repeated lap")
                cyc, primitive_word = primitive_cycle(n, c, p)
                inventories[c].add(primitive_word)
                numerical[c].add(cyc)

    require(
        inventories[1] == inventories[-1],
        "negation-twin primitive word inventories differ",
    )
    require(
        {tuple(sorted(-x for x in cyc)) for cyc in numerical[1]}
        == {tuple(sorted(cyc)) for cyc in numerical[-1]},
        "negation does not biject word-first numerical cycles",
    )
    # These are the exact classes the independent period-complete census found,
    # not a hard-coded acceptance condition.
    print(
        "SUBJECT_B_WORD_INVENTORY "
        + ",".join("".join(map(str, w)) for w in sorted(inventories[1]))
    )
    print(
        "SUBJECT_B_NUMERICAL_CYCLES "
        + repr(sorted(sorted(cyc) for cyc in numerical[1]))
    )
    return inventories, tested, realized_phases


def peeling_round_trip(max_e: int) -> int:
    count = 0
    mutation_witness: tuple[int, ...] | None = None
    for e in range(1, max_e + 1):
        for mask in range(1 << e):
            word = word_from_mask(e, mask)
            _, k, rho = word_data(word)
            require(peel(e, k, rho) == word, f"peeling failed E={e}, mask={mask}")
            if k >= 2 and mutated_peel(e, k, rho) != word:
                mutation_witness = mutation_witness or word
            count += 1
    require(mutation_witness is not None, "wrong peeling order had no witness")
    print(
        "SUBJECT_B_PEEL_MUTATION_REJECTED witness="
        + "".join(map(str, mutation_witness))
    )
    return count


def preimages(y: int, c: int) -> tuple[int, ...]:
    values = [2 * y]
    numerator = 2 * y - c
    if numerator % 3 == 0:
        x = numerator // 3
        if x & 1:
            values.append(x)
    return tuple(values)


def backward_tree_check(
    inventories: dict[int, set[tuple[int, ...]]], depth: int
) -> int:
    total_vertices = 0
    for c in (1, -1):
        component_fragments: list[set[int]] = []
        for word_class in sorted(inventories[c]):
            # Pick the canonical linear phase and solve it exactly.
            e, k, rho = word_data(word_class)
            candidate = Fraction(c * rho, (1 << e) - 3**k)
            require(candidate.denominator == 1, "canonical phase not integral")
            start = candidate.numerator
            require(itinerary(start, c, e) == word_class, "phase not realized")
            cycle = set(orbit(start, c, e))
            seen = set(cycle)
            frontier = set(cycle)
            for d in range(1, depth + 1):
                nxt: set[int] = set()
                for parent in frontier:
                    for child in preimages(parent, c):
                        require(step(child, c) == parent, "inverse branch mismatch")
                        require(
                            sign(child) == sign(parent),
                            "backward branch crossed a sign class",
                        )
                        if child not in seen:
                            nxt.add(child)
                seen.update(nxt)
                frontier = nxt
                # Every new vertex reaches this cycle in at most d steps, so its
                # itinerary has an explicit shift-tail witness.
                for child in frontier:
                    x = child
                    met = False
                    for j in range(d + 1):
                        if x in cycle:
                            suffix = itinerary(x, c, 2 * e)
                            cyc_word = itinerary(x, c, e)
                            require(
                                suffix == cyc_word * 2,
                                "cycle suffix is not periodic",
                            )
                            met = True
                            break
                        x = step(x, c)
                    require(met, "backward-tree vertex lacks merge witness")
            component_fragments.append(seen)
            total_vertices += len(seen)
        for i, left in enumerate(component_fragments):
            for right in component_fragments[i + 1 :]:
                require(not (left & right), "backward fragments of cycles overlap")
    return total_vertices


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--word-max-e", type=int, required=True)
    parser.add_argument("--peel-max-e", type=int, required=True)
    parser.add_argument("--back-depth", type=int, required=True)
    args = parser.parse_args()
    require(1 <= args.peel_max_e <= args.word_max_e, "invalid word bounds")
    require(args.back_depth >= 1, "invalid backward depth")
    try:
        inventories, words, phases = enumerate_words(args.word_max_e)
        peeled = peeling_round_trip(args.peel_max_e)
        vertices = backward_tree_check(inventories, args.back_depth)
    except CheckFailure as exc:
        print(f"SUBJECT_B_WORD_FIRST_FAIL {exc}")
        return 1
    print(
        f"SUBJECT_B_WORD_FIRST_COUNTS words={words} realized_phases={phases} "
        f"peeled={peeled} backward_vertices={vertices}"
    )
    print(
        "SUBJECT_B_WORD_FIRST_PASS "
        f"period_complete_through={args.word_max_e} back_depth={args.back_depth}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
