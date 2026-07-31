#!/usr/bin/env python3
"""Exact block/continued-fraction attack on D1.

The author certificate chooses the first eligible rung greedily.  This script
uses fixed translated blocks of length 665 (the denominator of the certified
convergent 1054/665), chooses the *last* exact window hit in each block, and
checks the ladder and rational 2-adic test seeds.  No logarithmic floating point
arithmetic is used: window membership is checked with integer powers.
"""

from __future__ import annotations

from fractions import Fraction


def rung(k: int) -> tuple[int, int, int]:
    t = 3**k
    a = t.bit_length()
    d = (1 << a) - t
    return a, d, (1 << a) // d


def residue_fraction(v: Fraction, a: int, d: int) -> int:
    m = 1 << a
    r = (v.numerator * pow(v.denominator, -1, m)) % m
    return ((d * r) % m) % d


def block_last_ladder() -> list[tuple[int, int, int, int]]:
    # 485/306 < log_2(3) < 1054/665, determinant one and exact signs.
    assert 3**306 < 2**485
    assert 3**665 > 2**1054
    assert 1054 * 306 - 485 * 665 in (-1, 1)
    ladder = []
    for n in range(2, 14):
        lo = 1000 * n + 1
        hi = lo + 665
        hits = []
        t = 3**lo
        for k in range(lo, hi + 1):
            a = t.bit_length()
            d = (1 << a) - t
            q = (1 << a) // d
            # Equivalent exact density window:
            # 4n/(4n-1) < 2^A/3^K < n/(n-1).
            in_open_window = ((4 * n - 1) * (1 << a) > 4 * n * t
                              and (n - 1) * (1 << a) < n * t)
            if d > 1 and in_open_window:
                assert n <= q <= 4 * n
                hits.append((a, k, d, q))
            t *= 3
        assert hits, (n, lo, hi)
        ladder.append(hits[-1])
    return ladder


def main() -> int:
    ladder = block_last_ladder()
    assert all(ladder[i][0] < ladder[i + 1][0]
               for i in range(len(ladder) - 1))
    assert all(ladder[i + 1][3] < (1 << ladder[i][0])
               for i in range(len(ladder) - 1))
    assert all(row[3] >= i + 2 for i, row in enumerate(ladder))
    print("PASS CF_block_last_spread_ladder", {
        "block_width": 665,
        "selection": "last hit, not greedy first hit",
        "rows_A_K_Q": [(a, k, q) for a, k, _, q in ladder],
        "T_finite_targets": True,
        "S": True,
    })

    # Exact NatKR samples.  For n<=13, every rung from target n onward has
    # Q>=n, hence the residue is zero.  Non-natural Z_2 rationals below are
    # nonzero on every selected rung.
    natural_rows = {}
    for n in range(14):
        flags = [residue_fraction(Fraction(n), a, d) == 0
                 for a, _, d, _ in ladder]
        start = max(0, n - 2)
        assert all(flags[start:])
        natural_rows[n] = flags
    nonnaturals = (Fraction(-1), Fraction(1, 3), Fraction(-1, 3),
                   Fraction(5, 3), Fraction(-5, 3))
    nonnatural_rows = {}
    for v in nonnaturals:
        flags = [residue_fraction(v, a, d) == 0 for a, _, d, _ in ladder]
        assert not any(flags)
        nonnatural_rows[str(v)] = flags
    print("PASS NatKR_exact_rational_samples", {
        "naturals": natural_rows,
        "nonnaturals_zero_flags": nonnatural_rows,
    })

    # Negative controls name concrete failing inputs.
    bad_a, bad_d, bad_q = rung(1)
    assert not (13 <= bad_q <= 52)
    print("NEGATIVE_CONTROL PASS K1_fails_target_n13", (bad_a, 1, bad_q))
    assert residue_fraction(Fraction(1, 3), *[(a, d) for a, _, d, _ in ladder][-1]) != 0
    print("NEGATIVE_CONTROL PASS labeling_1_over_3_natural_would_fail")
    print("PASS spread/NatKR harness")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
