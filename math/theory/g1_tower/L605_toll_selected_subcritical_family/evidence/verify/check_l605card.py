#!/usr/bin/env python3
"""Independent exact checks for the restricted L605 family.

The author constructs d0=24 schedules with built-in modular inverses and cylinder
formulas.  This route selects gaps by an explicit precision-doubling Hensel
inverse over a grid of
initial depths, computes clearance as an actual suffix maximum, evolves the
height/carry bounds with Fraction, and searches prefix realizers by extending
the least representative one binary digit at a time.  Those primitives are
structurally disjoint from the author's generation route.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut(x)
    return tuple(out)


def inverse_odd_hensel(coefficient: int, exponent: int) -> int:
    """Inverse modulo 2^exponent by precision doubling, not built-in pow."""
    assert coefficient & 1 and exponent >= 1
    inverse = 1
    precision = 1
    while precision < exponent:
        precision = min(2 * precision, exponent)
        mask = (1 << precision) - 1
        inverse = (inverse * (2 - coefficient * inverse)) & mask
    assert (coefficient * inverse) % (1 << exponent) == 1
    return inverse


def solve_residue_hensel(d: int, g: int, d_next: int) -> int:
    carry = (1 << g) - 1
    exponent = g + d_next
    modulus = 1 << exponent
    coefficient = 3**d
    r = (-carry * inverse_odd_hensel(coefficient, exponent)) % modulus
    assert (coefficient * r + carry) % modulus == 0
    assert 0 < r < (1 << exponent) and r & 1
    return r


def build_schedule(c: int, d0: int, runs: int) -> tuple[list[int], list[int]]:
    assert c in (0, 2) and d0 >= 24 and runs >= 2
    depths = [d0]
    for _ in range(runs - 1):
        depths.append(ceil_div(4 * depths[-1], 3))
    gaps: list[int] = []
    for d, d_next in zip(depths, depths[1:]):
        base = ceil_div(d, 4) + c
        r0 = solve_residue_hensel(d, base, d_next)
        if r0 >= (1 << base):
            gaps.append(base)
        else:
            r1 = solve_residue_hensel(d, base + 1, d_next)
            assert r1 >= (1 << (base + 1))
            gaps.append(base + 1)
    return depths, gaps


def starts(depths: list[int], gaps: list[int]) -> tuple[list[int], list[int]]:
    t = 0
    O = 0
    ts: list[int] = []
    Os: list[int] = []
    for i, d in enumerate(depths):
        ts.append(t)
        Os.append(O)
        O += d
        t += d
        if i < len(gaps):
            t += gaps[i]
    return ts, Os


def exact_suffix_clearance(
    depths: list[int], ts: list[int], i: int
) -> int:
    exit_time = ts[i] + depths[i]
    return max(
        [0]
        + [3 * depths[j] - 2 * (ts[j] - exit_time) for j in range(i + 1, len(depths))]
    )


def analyze_schedule(
    c: int, d0: int, runs: int = 26, require_subcritical_hit: bool = True
) -> dict[str, object]:
    depths, gaps = build_schedule(c, d0, runs)
    ts, Os = starts(depths, gaps)
    scores = [3 * d - 2 * t for d, t in zip(depths, ts)]
    assert all(a > b for a, b in zip(scores, scores[1:]))

    clearances: list[int] = []
    active = 0
    fallback = 0
    margins: list[int] = []
    A = Fraction(1)
    carry_height = Fraction(0)
    floors: list[Fraction] = []
    for i, (d, g, d_next) in enumerate(zip(depths, gaps, depths[1:])):
        base = ceil_div(d, 4) + c
        fallback += int(g == base + 1)
        r = solve_residue_hensel(d, g, d_next)
        assert r >= (1 << g)
        active += 1

        q_suffix = exact_suffix_clearance(depths, ts, i)
        q_first = 3 * d_next - 2 * g
        assert q_suffix == q_first > 0
        clearances.append(q_suffix)

        assert (1 << (d + g + 1)) < 3**d
        old_A = A
        carry_height += old_A * (1 - Fraction(2, 3) ** d)
        A *= Fraction(1 << (d + g), 3**d)
        assert A < old_A / 2 and carry_height < 2

        margin = (3 ** Os[i]).bit_length() - 1 - ts[i] - d
        margins.append(margin)
        floors.append(Fraction(1 << (ts[i] + d + g), 3 ** Os[i]))
    # Check the ratio identities once both adjacent floor entries exist.
    for i in range(len(floors) - 1):
        ratio = floors[i + 1] / floors[i]
        assert ratio == Fraction(1 << (depths[i + 1] + gaps[i + 1]), 3 ** depths[i])
        assert ratio**3 >= Fraction(32, 27) ** depths[i]

    nonnegative = [i for i, value in enumerate(margins) if value >= 0]
    if require_subcritical_hit:
        assert nonnegative
    if nonnegative:
        assert nonnegative == list(range(nonnegative[0], len(gaps)))
    assert clearances[-1] > clearances[0]
    assert floors[-1] > floors[0]
    return {
        "c": c,
        "d0": d0,
        "pairs": len(gaps),
        "active": active,
        "fallback": fallback,
        "first_subcritical": nonnegative[0] if nonnegative else None,
        "first_clearance": clearances[0],
        "last_clearance": clearances[-1],
        "first_floor_bits": floor_log2_fraction(floors[0]),
        "last_floor_bits": floor_log2_fraction(floors[-1]),
    }


def floor_log2_fraction(value: Fraction) -> int:
    assert value > 0
    n, d = value.numerator, value.denominator
    estimate = n.bit_length() - d.bit_length()
    if estimate >= 0:
        return estimate if n >= (d << estimate) else estimate - 1
    return estimate if (n << (-estimate)) >= d else estimate - 1


def schedule_word(depths: list[int], gaps: list[int]) -> tuple[int, ...]:
    out: list[int] = []
    for i, d in enumerate(depths):
        out.extend([1] * d)
        if i < len(gaps):
            out.extend([0] * gaps[i])
    return tuple(out)


def incremental_representatives(word: tuple[int, ...]) -> list[int]:
    """Search the two compatible lifts at every new parity bit."""
    r = 0
    reps = [r]
    for n, target in enumerate(word):
        candidates = (r, r + (1 << n))
        matches = [m for m in candidates if parity_word(m, n + 1) == word[: n + 1]]
        assert len(matches) == 1
        r = matches[0]
        reps.append(r)
    return reps


def matches_prefix(seed: int, word: tuple[int, ...]) -> bool:
    x = seed
    for target in word:
        if (x & 1) != target:
            return False
        x = shortcut(x)
    return True


def search_realizers() -> dict[str, object]:
    details: list[dict[str, int]] = []
    for c in (0, 2):
        for d0 in (24, 25):
            depths, gaps = build_schedule(c, d0, 7)
            word = schedule_word(depths, gaps)
            reps = incremental_representatives(word)
            assert all(a <= b for a, b in zip(reps, reps[1:]))
            hits = [m for m in range(1 << 16) if matches_prefix(m, word)]
            assert hits == []
            details.append(
                {
                    "c": c,
                    "d0": d0,
                    "prefix_length": len(word),
                    "least_representative_bits": reps[-1].bit_length(),
                    "realizers_below_2^16": len(hits),
                }
            )
    return {"prefix_searches": details}


def check_saturation_search_primitive() -> int:
    checks = 0
    for N in (32, 64, 96):
        for offset in (1, 3, 5):
            seed = (1 << N) - offset
            word = parity_word(seed, N + 4)
            reps = incremental_representatives(word)
            assert all(r == seed for r in reps[N:])
            checks += 1
    return checks


def negative_control() -> None:
    # Named false boundary: ATS0 with d0=24 is still super-critical at pair 19;
    # the exact first nonnegative margin is pair 20.
    depths, gaps = build_schedule(0, 24, 26)
    ts, Os = starts(depths, gaps)
    i = 19
    assert 3 ** Os[i] >= (1 << (ts[i] + depths[i])), "EXPECTED RED: ATS0 pair 19"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    if args.negative_control:
        negative_control()
        return 0

    assert 3**12 > 2**19
    assert 2**5 > 3**3
    targeted = [analyze_schedule(c, 24) for c in (0, 2)]
    assert [item["first_subcritical"] for item in targeted] == [20, 23]
    grid = [
        analyze_schedule(c, d0, 14, require_subcritical_hit=False)
        for c in (0, 2)
        for d0 in range(24, 41)
    ]
    searches = search_realizers()
    saturation = check_saturation_search_primitive()
    print(f"targeted d0=24 schedules = {targeted}")
    print(f"uniformity grid schedules = {len(grid)} (c=0,2; d0=24..40)")
    print(f"direct candidate-search results = {searches}")
    print(
        "saturation search controls = "
        f"{saturation} (2^N-1, 2^N-3, 2^N-5; N=32,64,96)"
    )
    print("L605CARD INDEPENDENT EXACT CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
