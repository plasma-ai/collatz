#!/usr/bin/env python3
"""Endpoint-first reproduction of THEOREM A on overlapping subwindows."""

from __future__ import annotations

import argparse


def composite_data(w: tuple[int, ...]) -> tuple[int, int]:
    """Return (O,C) by the closed position-sum, not the carry recurrence."""
    positions = [j for j, b in enumerate(w) if b]
    O = len(positions)
    C = sum((1 << j) * 3 ** (O - r - 1) for r, j in enumerate(positions))
    return O, C


def endpoint_first_seed(w: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Solve the terminal endpoint modulo 3^O, then invert all branches."""
    n = len(w)
    O, C = composite_data(w)
    p = 3**O
    two_n = 1 << n
    y0 = (C * pow(two_n, -1, p)) % p
    lower = (C + two_n - 1) // two_n
    jump = (lower - y0 + p - 1) // p if lower > y0 else 0
    y = y0 + jump * p
    numerator = two_n * y - C
    assert numerator % p == 0
    m_formula = numerator // p
    assert 0 <= m_formula < two_n

    x = y
    for bit in reversed(w):
        if bit:
            num = 2 * x - 1
            assert num % 3 == 0
            x = num // 3
            assert x >= 0 and x & 1
        else:
            x *= 2
            assert x & 1 == 0
    assert x == m_formula
    return m_formula, y, O, C


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--qmax", type=int, default=10)
    ap.add_argument("--rmax", type=int, default=12)
    ap.add_argument("--delete-plus-one", action="store_true")
    a = ap.parse_args()
    assert 0 <= a.qmax <= 20 and 1 <= a.rmax <= 20

    windows = nonmaximal = eq6_bad = eq7_bad = digit_bad = 0
    index_bad = exit_index_bad = backward_bad = 0
    for q in range(a.qmax + 1):
        for r in range(1, a.rmax + 1):
            w = tuple([0] * q + [1] * r + [0])
            solved: dict[int, tuple[int, int, int, int]] = {}
            for n in range(len(w) + 1):
                try:
                    solved[n] = endpoint_first_seed(w[:n])
                except AssertionError:
                    backward_bad += 1
                    raise
            for offset in range(r):
                t = q + offset
                for D in range(1, r - offset + 1):
                    windows += 1
                    if offset != 0 or D != r:
                        nonmaximal += 1
                    Rt, yt, O, C = solved[t]
                    RN = solved[t + D][0]
                    assert RN >= Rt and (RN - Rt) % (1 << t) == 0
                    F = (RN - Rt) >> t
                    plus = 0 if a.delete_plus_one else 1
                    predF = (-(yt + plus) * pow(3, -O, 1 << D)) % (1 << D)
                    predR = (-(C + (plus << t)) *
                             pow(3, -O, 1 << (t + D))) % (1 << (t + D))
                    eq6_bad += F != predF
                    eq7_bad += RN != predR
                    for j in range(D):
                        Rj = solved[t + j][0]
                        Rj1 = solved[t + j + 1][0]
                        eps = (Rj1 - Rj) >> (t + j)
                        digit_bad += eps != ((F >> j) & 1)

                    # Cylinder uniqueness: independently solved target residue
                    # occurs once among the free high-bit completions.
                    hits = sum(Rt + (h << t) == RN for h in range(1 << D))
                    index_bad += hits != 1
                    if t + D < len(w) and w[t + D] == 0:
                        RN0 = solved[t + D + 1][0]
                        hits0 = sum(Rt + (h << t) == RN0
                                    for h in range(1 << (D + 1)))
                        exit_index_bad += hits0 != 1

    triples = {}
    for word in ((1, 0, 1, 0), (0, 1, 1, 0)):
        s2 = endpoint_first_seed(word[:2])
        s3 = endpoint_first_seed(word[:3])
        s4 = endpoint_first_seed(word)
        triples["".join(map(str, word[:2]))] = (
            s2[2], s2[3], s2[1], (s3[0] - s2[0]) >> 2, s4[0]
        )
    witness_ok = triples == {
        "10": (1, 1, 1, 0, 1),
        "01": (1, 2, 2, 1, 6),
    }

    total_bad = (eq6_bad + eq7_bad + digit_bad + index_bad +
                 exit_index_bad + backward_bad + (not witness_ok))
    print(f"PATTERN_WORDS={(a.qmax + 1) * a.rmax}")
    print(f"ALL_ONE_SUBWINDOWS={windows}")
    print(f"NONMAXIMAL_OR_OVERLAPPING={nonmaximal}")
    print(f"BACKWARD_RECONSTRUCTION_BAD={backward_bad}")
    print(f"EQ6_BAD={eq6_bad} EQ7_BAD={eq7_bad} DIGIT_BAD={digit_bad}")
    print(f"INDEX_BAD={index_bad} EXIT_INDEX_BAD={exit_index_bad}")
    print(f"SAME_TRIPLE_ROWS={triples} WITNESS_OK={int(witness_ok)}")
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--delete-plus-one")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

