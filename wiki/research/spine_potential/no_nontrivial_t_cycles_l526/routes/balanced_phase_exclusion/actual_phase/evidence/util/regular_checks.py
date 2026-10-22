"""Small exact geometry controls for the two-grid regular-tree argument.

These test half-open reflection addresses and the incidence factor two.
They are not an arithmetic supplier for the actual Collatz half-laws.
"""

from fractions import Fraction
from itertools import product


def cell(u: int, size: int, shift: int, index: int) -> frozenset[int]:
    return frozenset((shift + index * size + k) % u for k in range(size))


def pullback_check() -> bool:
    ok = True
    lost_endpoint_detected = False
    for u in (4, 8, 16):
        for size in (2**s for s in range(u.bit_length())):
            for t in range(u):
                for i in range(u // size):
                    standard = cell(u, size, 0, i)
                    left_pullback = frozenset((x - t) % u for x in standard)
                    right_pullback = frozenset((t - x) % u for x in standard)
                    ok &= left_pullback == cell(u, size, -t, i)
                    ok &= right_pullback == cell(u, size, t + 1, -i - 1)
                    lost_endpoint_detected |= right_pullback != cell(u, size, t, -i - 1)
    return ok and lost_endpoint_detected


def regular_trees() -> list[tuple[frozenset[int], tuple[int, ...]]]:
    result = []
    for digits in product(((0,), (1,), (0, 1)), repeat=3):
        points = frozenset(4 * a + 2 * b + c for a, b, c in product(*digits))
        result.append((points, tuple(map(len, digits))))
    return result


def occupied(points: frozenset[int], u: int, size: int, shift: int
             ) -> dict[int, frozenset[int]]:
    indices = {((x - shift) % u) // size for x in points}
    return {i: cell(u, size, shift, i) for i in indices}


def regular_incidence_check() -> bool:
    """All 27 x 27 binary product trees and all eight relative shifts."""
    ok = True
    cases = 0
    u = 8
    for (x, rs), (y0, vs), shift in product(regular_trees(), regular_trees(), range(u)):
        y = frozenset((z + shift) % u for z in y0)
        previous_pairs = None
        previous_r = 1
        previous_w = Fraction(1)
        f, g = 1, 1
        for s in range(4):
            size = u // 2**s
            xs, ys = occupied(x, u, size, 0), occupied(y, u, size, shift)
            pairs = {(i, j) for i in xs for j in ys if xs[i] & ys[j]}
            r = len(pairs)
            w = Fraction(u * r, size * f * g)
            ok &= len(xs) == f and len(ys) == g
            ok &= Fraction(u * len(x & y), len(x) * len(y)) <= size * w
            if previous_pairs is not None:
                child_counts = {pair: 0 for pair in previous_pairs}
                for i, j in pairs:
                    parent = (i // 2, j // 2)
                    ok &= parent in previous_pairs
                    if parent in child_counts:
                        child_counts[parent] += 1
                ok &= r == sum(child_counts.values())
                ok &= all(c <= 2 * min(rs[s - 1], vs[s - 1]) for c in child_counts.values())
                if previous_r:
                    mean = Fraction(r, previous_r)
                    ok &= w == 2 * mean * previous_w / (rs[s - 1] * vs[s - 1])
                    ok &= w <= Fraction(4, max(rs[s - 1], vs[s - 1])) * previous_w
                else:
                    ok &= r == 0
            previous_pairs, previous_r, previous_w = pairs, r, w
            if s < 3:
                f *= rs[s]
                g *= vs[s]
        ok &= r == len(x & y) and w == Fraction(u * len(x & y), len(x) * len(y))
        cases += 1
    # Both occupied first-grid cells meet the one occupied second-grid cell.
    xs, ys = occupied(frozenset((0, 4, 8, 12)), 16, 4, 0), occupied(frozenset((2,)), 16, 4, 1)
    factor_two_witness = sum(bool(i & j) for i in xs.values() for j in ys.values()) == 2
    return ok and cases == 5832 and factor_two_witness
