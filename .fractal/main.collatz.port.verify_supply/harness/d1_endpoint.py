"""D1: symbolic-boundary consequences and modular-inverse counterexample hunt."""

from __future__ import annotations

from collections import Counter

from common import MASK, V, conductor

SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17),
         (46, 29), (65, 41), (84, 53), (149, 94))
EXPECTED_RATIO_MILLI = (15875, 19843, 6449, 1732, 4804,
                        3137, 1447, 265, 1185)


def endpoint_read(A: int, D: int, R: int) -> tuple[bool, int, int, int]:
    """Return read?, h0, normalized x', and B_h0 without recurrence."""
    h0 = (R & -R).bit_length() - 1
    X = (D * R) % (1 << A)
    xprime = X >> h0
    assert X == xprime << h0 and xprime & 1
    base = (-X) % D
    B = 0 if D == 1 else base * pow(2, -h0, D) % D
    m = (1 << A) + R
    tape = h0 >= V and ((m >> (h0 - V)) & MASK) == (1 << V)
    return tape and (B & 1) == 1 and (B << V) < D, h0, xprime, B


def witness(A: int, K: int) -> dict[str, object]:
    D = conductor(A, K)
    xprime = 2 * D - 1
    assert xprime < (1 << (A - V))
    modulus = 1 << (A - V)
    rho = (xprime * pow(D, -1, modulus)) % modulus
    R = rho << V
    m = (1 << A) + R
    X = (D * R) % (1 << A)
    base = (-X) % D
    reads: list[int] = []
    dips: list[int] = []
    carries: dict[int, int] = {}
    for h in range(A + 1):
        B = base * pow(2, -h, D) % D
        carries[h] = B
        if h >= V and B & 1 and (B << V) < D:
            dips.append(h)
            if ((m >> (h - V)) & MASK) == (1 << V):
                reads.append(h)
    h0 = (R & -R).bit_length() - 1
    return {
        "rung": (A, K), "D": D, "sign": "3^K>2^A" if 3**K > 2**A
        else "3^K<2^A", "h0": h0, "carry_h0": carries[h0],
        "reads": tuple(reads), "dips": tuple(dips), "R": R,
    }


def hostile_grid(A: int) -> tuple[int, ...]:
    scale = 1 << A
    center = scale // 127
    candidates = {1, 3, 5, scale - 1, scale + 1}
    for delta in range(-9, 10):
        d = center + delta
        if d > 0:
            candidates.add(d if d & 1 else d + 1)
    return tuple(sorted(candidates))


def run() -> dict[str, object]:
    cells = 0
    forbidden: list[tuple[int, int, int]] = []
    allowed_samples: list[tuple[int, int, int, int]] = []
    coefficient_128_kills: list[tuple[int, int, int]] = []
    clip_cases = Counter()
    for A in range(1, 19):
        for D in hostile_grid(A):
            for R in range(1, 1 << A):
                cells += 1
                reads, h0, _xp, B = endpoint_read(A, D, R)
                if h0 < V:
                    clip_cases["h0<v"] += 1
                if reads and 127 * D >= (1 << A):
                    forbidden.append((A, D, R))
                if reads and 127 * D < (1 << A) and len(allowed_samples) < 8:
                    allowed_samples.append((A, D, R, B))
                # A coefficient-128 mutation strengthens the necessary
                # inequality incorrectly.  A real read in its narrow gap kills
                # that mutation on an actual state.
                if reads and 128 * D >= (1 << A):
                    coefficient_128_kills.append((A, D, R))
    assert not forbidden, forbidden[:3]
    assert allowed_samples, "the sweep must exercise the read side"
    assert coefficient_128_kills, "boundary mutation had no failing input"

    ratio_milli = tuple(127000 * conductor(A, K) // (1 << A)
                        for A, K in SPINE)
    failures = tuple(r for r in SPINE
                     if 127 * conductor(*r) < (1 << r[0]))
    assert ratio_milli == EXPECTED_RATIO_MILLI, ratio_milli
    assert failures == ((84, 53),), failures

    w84 = witness(84, 53)
    assert (w84["h0"], w84["carry_h0"], w84["reads"], w84["dips"]) == \
        (6, 1, (6, 35, 57), (6, 35, 57))
    w233 = witness(233, 147)
    assert (w233["sign"], w233["h0"], w233["carry_h0"]) == \
        ("3^K<2^A", 6, 1)
    assert 6 in w233["reads"] and 127 * w233["D"] < (1 << 233)

    blocked = []
    for A, K in SPINE:
        if (A, K) == (84, 53):
            continue
        D = conductor(A, K)
        # Below the readability clip the construction is blocked before its
        # bit-length condition is even meaningful.
        blocked.append((A, K, A < V or
                        2 * D - 1 >= (1 << (A - V))))
    assert all(flag for _A, _K, flag in blocked)

    result = {
        "hostile_cells": cells,
        "forbidden_reads": len(forbidden),
        "allowed_read_samples": allowed_samples,
        "coefficient_128_mutation_kills": len(coefficient_128_kills),
        "clip_cases": dict(clip_cases),
        "spine_ratio_milli": ratio_milli,
        "spine_failures": failures,
        "witness_84_53": w84,
        "witness_233_147": w233,
    }
    print("D1 PASS", result)
    return result


if __name__ == "__main__":
    run()
