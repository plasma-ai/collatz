#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on L583 as of 2026-07-31.

This is deliberately not a port of the author's typed-ladder/forward-word
driver.  It discovers convergents by an exact Stern--Brocot walk, constructs
the characteristic word from its right endpoint backwards, and checks the
claimed plateau boundaries and cell inequalities directly.
"""

from __future__ import annotations

import argparse


def below_log2_3(h: int, q: int) -> bool:
    """Exact test h/q < log_2(3)."""
    return (1 << h) < 3**q


def convergents(max_h: int = 2_000_000) -> list[tuple[int, int]]:
    """Discover convergents of log_2(3) via direction changes in Stern--Brocot."""
    left, right = (1, 1), (2, 1)
    out = [left, right]
    previous_direction = None
    while max(left[0], right[0]) <= max_h:
        mid = (left[0] + right[0], left[1] + right[1])
        direction = "left" if below_log2_3(*mid) else "right"
        if previous_direction is not None and direction != previous_direction:
            endpoint = left if previous_direction == "left" else right
            if endpoint != out[-1]:
                out.append(endpoint)
        if direction == "left":
            left = mid
        else:
            right = mid
        previous_direction = direction
    return out


def floor_log3_2pow(n: int) -> int:
    """Return max j with 3^j <= 2^n, using exact binary search once."""
    lo, hi = 0, n + 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3**mid <= (1 << n):
            lo = mid
        else:
            hi = mid - 1
    return lo


def canonical_word_reverse(length: int) -> bytearray:
    """Build W[0:length) backwards, unlike the author's forward power walk."""
    e = floor_log3_2pow(length)
    p3 = 3**e
    p2 = 1 << length
    out = bytearray(length)
    for n in range(length - 1, -1, -1):
        p2 >>= 1
        old_e = e
        if p3 > p2:
            e -= 1
            p3 //= 3
        out[n] = old_e - e
    assert e == 0 and p3 == 1 and p2 == 1
    return out


def mid_profile(h: int, q: int) -> bytearray:
    return bytearray(
        (2 * q * (n + 1) - 1) // (2 * h)
        - (2 * q * n - 1) // (2 * h)
        for n in range(h)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-h", type=int, required=True)
    args = parser.parse_args()
    if args.max_h < 2_000_000:
        parser.error("--max-h must be at least 2000000 for the pinned-prefix check")
    conv = convergents(args.max_h)
    expected_prefix = [
        (1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41),
        (84, 53), (485, 306), (1054, 665), (24727, 15601),
        (50508, 31867), (125743, 79335), (176251, 111202),
        (301994, 190537),
    ]
    assert conv[: len(expected_prefix)] == expected_prefix, conv[: len(expected_prefix)]
    assert all(abs(a * d - c * b) == 1 for (a, b), (c, d) in zip(conv, conv[1:]))
    print(f"PASS exact Stern--Brocot discovery: {len(conv)} convergents; pinned prefix agrees")

    # Check the universal fixed-phase assertion on every discovered
    # supercritical rung whose successor is available and h <= 176251.
    tested = []
    for (h, q), (hp, qp) in zip(conv, conv[1:]):
        if not below_log2_3(h, q) or h > 176251:
            continue
        n_window = h + hp - 2
        w = canonical_word_reverse(n_window + 2)
        c = mid_profile(h, q)
        bad = [n for n in range(n_window + 2) if w[n] != c[n % h]]
        assert bad == [0, n_window + 1], ((h, q), bad[:20])
        tested.append((h, q, hp, qp, n_window))
    assert len(tested) == 7
    print("PASS reverse-generated W: fixed-phase defects are exactly 0,N+1 on seven swept rungs")

    # Independent boundary calculations for Theorems C/U.  A false expected
    # point, or changing any exponent by one, makes these assertions fail.
    expected_enter = {(19, 12): 67, (84, 53): 490, (1054, 665): 24737}
    for h, q, hp, qp, n_window in tested:
        if hp < 8:
            continue
        d = 3**q - (1 << h)
        m = qp * ((1 << (hp - 2)) - 2 * q)
        b_safe = (m - 1).bit_length() - 1
        c_upper = q * 3**q
        assert d * (1 << b_safe) + c_upper < (1 << n_window)
        assert b_safe >= hp - 2
        if (h, q) in expected_enter:
            # h'' is the following convergent numerator.
            i = conv.index((h, q))
            hpp = conv[i + 2][0]
            lam = n_window + hpp + hp - 1
            b = 0
            while d * (3 * (1 << (b + 1)) + lam + 1) + c_upper < (1 << n_window):
                b += 1
            assert b == expected_enter[(h, q)], ((h, q), b)
            assert d * (3 * (1 << b) + lam + 1) + c_upper < (1 << n_window)
            assert not d * (3 * (1 << (b + 1)) + lam + 1) + c_upper < (1 << n_window)
    print("PASS exact independent boundaries: B_safe and entering points 67/490/24737")
    print("NEGATIVE CONTROL: each asserted next-bit boundary fails, so the leg is non-tautological")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
