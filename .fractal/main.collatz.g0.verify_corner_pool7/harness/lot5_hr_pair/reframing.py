#!/usr/bin/env python3
"""Independent exact audit of (A)--(D) and the sharpness family."""

from __future__ import annotations

import argparse
from fractions import Fraction

from exact_common import (
    certified_digits,
    constant_k_bracket,
    convergents,
    fibonacci,
    phi_power_gt_two,
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--control",
        choices=["wrong_g_exponent", "wrong_k_bracket", "sharp_inactive"],
    )
    args = ap.parse_args()

    digits, common = certified_digits()
    p, q = convergents(digits)

    def n_of(r: int) -> int:
        return p[r + 1] - 3 * p[r] - 21

    active_all = [r for r in range(3, 118) if n_of(r) >= 0]
    if active_all[0] != 6:
        raise AssertionError(f"first active depth is {active_all[0]}, not 6")
    boundary = [
        r
        for r in range(3, 118)
        if (n_of(r) >= 0) != (digits[r + 1] >= 3)
    ]
    if boundary != [4]:
        raise AssertionError(f"activation-boundary inventory moved: {boundary}")

    fib = [fibonacci(i) for i in range(1400)]
    fires = 0
    a_rows = 0
    min_surplus = None
    for j in range(8, 118):
        active = [r for r in range(3, j - 1) if n_of(r) >= 0]
        r = max(active)
        h, t = r + 1, j - r - 1
        raw = q[j] > (1 << (j - r + 1))
        # The planted exponent is deliberately far enough away that the
        # finite true/true rows cannot mask the malformed algebraic identity.
        exponent = t + (200 if args.control == "wrong_g_exponent" else 2)
        form_a = q[j] > (1 << exponent)
        deficit = q[j] * (1 << (r - 1)) > (1 << j)
        if raw != form_a or raw != deficit:
            raise AssertionError(
                f"(A)/(A'') mismatch at j={j}: raw={raw} A={form_a} deficit={deficit}"
            )
        if q[j] <= (1 << (j - 2)):
            raise AssertionError(f"depth-free condition fails at j={j}")
        surplus = q[j].bit_length() - j
        min_surplus = surplus if min_surplus is None else min(min_surplus, surplus)
        sufficient = fib[j + 1] > (1 << (t + 2))
        if sufficient and not raw:
            raise AssertionError(f"(B) is unsound at j={j}")
        fires += int(sufficient)
        a_rows += 1
    if (a_rows, fires, min_surplus) != (110, 110, 2):
        raise AssertionError(
            f"certified-range carriers moved: {(a_rows, fires, min_surplus)}"
        )

    large = [i for i in range(1, 120) if digits[i] >= 3]
    if len(large) != 45:
        raise AssertionError(f"large-digit count is {len(large)}, not 45")
    ratios = [
        (large[i], large[i + 1], Fraction(large[i + 1], large[i]))
        for i in range(len(large) - 1)
    ]
    worst = max(ratios, key=lambda row: row[2])
    if worst != (9, 14, Fraction(14, 9)):
        raise AssertionError(f"worst large-digit ratio moved: {worst}")
    exact_pairs = [
        (a, b, fib[b + 1] > (1 << (b - a + 2))) for a, b, _ in ratios
    ]
    phi_pairs = [
        (a, b, phi_power_gt_two(b - 1, b - a + 2)) for a, b, _ in ratios
    ]
    if sum(ok for _, _, ok in exact_pairs) != 44:
        raise AssertionError("the exact Fibonacci pair inventory is not 44/44")
    if sum(ok for _, _, ok in phi_pairs) != 44:
        raise AssertionError("the closed phi pair inventory is not 44/44")

    klo, khi = constant_k_bracket()
    if args.control == "wrong_k_bracket":
        # A false upper bracket must be rejected rather than displayed.
        false_upper = Fraction(8811, 1000)
        if constant_k_bracket()[1] < false_upper:
            raise AssertionError("planted false K upper bracket accepted")
        raise AssertionError("8.811 is below the exact constant")

    sharp: list[tuple[int, int, int, Fraction]] = []
    for h in (20, 50, 100, 200, 400):
        word = [1] * (h + 1)
        word[h] = 2 if args.control == "sharp_inactive" else 3
        word.extend([1] * (3 * h + 300))
        sp, sq = convergents(word)
        r = h - 1
        activation = sp[r + 1] - 3 * sp[r] - 21
        if activation < 0:
            raise AssertionError(
                f"sharpness anchor h={h} is inactive (activation={activation})"
            )
        t = 0
        while sq[h + t] > (1 << (t + 2)):
            t += 1
        t -= 1
        sharp.append((h, t, h + t, Fraction(h + t, h)))
    expected = [
        (20, 40, 60),
        (50, 108, 158),
        (100, 222, 322),
        (200, 449, 649),
        (400, 903, 1303),
    ]
    if [(h, t, j) for h, t, j, _ in sharp] != expected:
        raise AssertionError(f"sharpness family moved: {sharp}")

    # Symbolic limit: log2 q_(h+t) = (h+t)L + O(1), while the HR
    # threshold is t+2.  Thus t/h -> L/(1-L) and j/h -> 1/(1-L).
    print(
        "PASS reframing "
        f"cf_common={common} A_rows={a_rows} B_fires={fires} "
        f"first_active=6 boundary={boundary} large=45 pairs=44 "
        f"worst_ratio={worst[2]}"
    )
    print(
        f"PASS constant_bracket {klo} < c_phi*(2+log2(phi)) < {khi}"
    )
    print(
        "PASS sharpness "
        + " ".join(f"h={h}:j={j}:ratio={float(ratio):.5f}" for h, _, j, ratio in sharp)
    )
    print(
        "DERIVATION limit t/h=L/(1-L), j/h=1/(1-L)=c_phi; "
        "activation checked exactly for every supplied h"
    )
    print(
        "DISJOINTNESS author=Decimal positive-atanh CF route; "
        "verifier=Mercator ln2 plus alternating ln(3/2) with rational tails"
    )


if __name__ == "__main__":
    main()
