#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on the pinned WELD package.

This does not use the author's parity-prefix carry enumeration.  At (19,12) it
enumerates canonical numerators directly, and it enumerates the all-zero band
from the inverse residue ``nu``.  At (65,41) it verifies a single closed-form
counterexample certificate to the claimed principal-sheet forcing.
"""

from __future__ import annotations

import argparse
from math import gcd
from pathlib import Path


def subgroup_two(modulus: int) -> set[int]:
    values: set[int] = set()
    value = 1
    while value not in values:
        values.add(value)
        value = (2 * value) % modulus
    if value != 1:
        raise AssertionError("doubling orbit did not close at 1")
    return values


def digits_and_states(numerator: int, denominator: int, length: int) -> tuple[list[int], list[int]]:
    digits: list[int] = []
    states: list[int] = [numerator]
    state = numerator
    for _ in range(length):
        digit = state & 1
        digits.append(digit)
        state = (state - digit * denominator) // 2
        states.append(state)
    return digits, states


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--expect-family", type=int, default=249_944)
    parser.add_argument("--expect-minus", type=int, default=182)
    parser.add_argument("--expect-nonunit", type=int, default=74)
    parser.add_argument("--expect-counter-x", type=int, default=408_327_914_157_482_536)
    args = parser.parse_args()

    failures: list[str] = []

    def check(label: str, condition: bool, detail: str) -> None:
        print(("PASS " if condition else "FAIL ") + label + " :: " + detail)
        if not condition:
            failures.append(label)

    # Direct-numerator enumeration at (19,12), rather than the author's
    # parity-prefix/carry recursion.
    a4, k4, a_prev4 = 19, 12, 8
    modulus4 = 1 << a4
    d4 = abs(modulus4 - 3**k4)
    principal4 = subgroup_two(d4)
    minus4 = {(-x) % d4 for x in principal4}
    base4 = pow(13, -1, d4)
    plus_family4 = {(base4 * x) % d4 for x in principal4}
    family4 = plus_family4 | {(-x) % d4 for x in plus_family4}

    family_count = sum(1 for xhat in range(modulus4) if xhat % d4 in family4)
    check(
        "A1 direct-numerator family census",
        family_count == args.expect_family,
        f"observed={family_count}, expected={args.expect_family}",
    )

    split = {"principal": 0, "minus": 0, "nonunit": 0, "other_unit": 0}
    for nu in range(1 << a_prev4):
        xhat = (nu * d4) % modulus4
        residue = xhat % d4
        if residue in principal4:
            split["principal"] += 1
        elif residue in minus4:
            split["minus"] += 1
        elif gcd(residue, d4) != 1:
            split["nonunit"] += 1
        else:
            split["other_unit"] += 1
    check(
        "A2 inverse-residue all-zero-band census",
        split
        == {
            "principal": 0,
            "minus": args.expect_minus,
            "nonunit": args.expect_nonunit,
            "other_unit": 0,
        },
        f"observed={split}",
    )
    check(
        "A3 exact rung-(19,12) sheet minima",
        min(principal4) == 1 and min(minus4) == 11,
        f"m(principal)={min(principal4)}, m(minus)={min(minus4)}",
    )

    # Closed certificate at the next band.  The actual positive integer seed
    # 5704 supplies the unique parity prefix with inverse residue 5704.
    a5, k5, a_prev5 = 65, 41, 19
    modulus5 = 1 << a5
    d5 = abs(modulus5 - 3**k5)
    nu5 = 5704
    xhat5 = (nu5 * d5) % modulus5
    exponent5 = 2_401_340_274_730_607
    check(
        "A4 canonical-numerator certificate",
        d5 == 420_491_770_248_316_829 and xhat5 == args.expect_counter_x,
        f"D={d5}, Xhat={xhat5}, expected_Xhat={args.expect_counter_x}",
    )
    check(
        "A5 principal-coset membership certificate",
        pow(2, exponent5, d5) == xhat5 % d5,
        f"2^{exponent5} mod D={pow(2, exponent5, d5)}",
    )

    digits5, states5 = digits_and_states(xhat5, d5, a5)
    preperiod_end = next(
        i for i, state in enumerate(states5) if -d5 < state < 0
    )
    expected_state19 = -(65 << 46)
    check(
        "A6 the principal-sheet word has an all-zero [19,65) band",
        nu5 < (1 << a_prev5) and not any(digits5[a_prev5:a5]),
        f"nu={nu5}<2^19; band_ones={sum(digits5[a_prev5:a5])}",
    )
    check(
        "A7 periodic-state certificate defeats the forcing threshold",
        preperiod_end == 4
        and states5[a_prev5] == expected_state19
        and 65 * (1 << 46) < d5,
        "preperiod_end="
        f"{preperiod_end}, state_19={states5[a_prev5]}, "
        f"65*2^46={65 * (1 << 46)}<D={d5}",
    )

    summary = (f"CHECKS=7 FAILURES={len(failures)}\n"
               + "RESULT " + ("PASS" if not failures else "FAIL") + "\n")
    print(summary, end="")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "result.txt"
    target.write_text(summary)
    if target.read_text() != summary:
        print("FAIL output read-back")
        return 1
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
