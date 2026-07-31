#!/usr/bin/env python3
"""Independent integer-prefix census and attack on the claimed floor direction."""

from __future__ import annotations

import argparse


CAP_NUM = 153391691602650261472
CAP_DEN = 10**20
EXPECTED = {4: 6, 8: 42, 16: 2835, 20: 27689}


def count_integer(n: int) -> int:
    # B=b/3^f.  This uses integer cross multiplication and an explicit stack,
    # not Fraction arithmetic or the author's recursive function.
    total = 0
    stack = [(0, 0, 0)]
    while stack:
        i, f, b = stack.pop()
        if i == n:
            total += 1
            continue
        stack.append((i + 1, f + 1, 3 * b))
        even_b = b + (1 << i)
        if even_b * CAP_DEN <= CAP_NUM * 3**f:
            stack.append((i + 1, f, even_b))
    return total


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=20)
    parser.add_argument("--mutate-expected", action="store_true")
    args = parser.parse_args()
    if not 4 <= args.max_n <= 24:
        raise SystemExit("max-n outside audited bound 4..24")

    rows = {}
    for n, expected in EXPECTED.items():
        if n > args.max_n:
            continue
        got = count_integer(n)
        want = expected + (1 if args.mutate_expected and n == 16 else 0)
        if got != want:
            raise AssertionError(f"P({n})={got}, expected {want}")
        rows[n] = got

    # The implication used for horn 2 is invalid from the stated premise.
    # At n=4 the necessary budget language has six words, while the hypothetical
    # actual language {1111} satisfies the same necessary condition and needs
    # one parity cylinder.  Thus "actual subset of P" does not imply
    # "certificate leaves >= |P|"; an extendability/equality hypothesis is
    # missing.  This is a logical countermodel, not a claimed Collatz class.
    p4 = count_integer(4)
    actual_language = {(1, 1, 1, 1)}
    if not len(actual_language) == 1 < p4:
        raise AssertionError("horn-direction countermodel did not separate")
    print(f"PASS prefix_census_integer rows={rows}")
    print(
        "FINDING horn_floor_direction P(4)=6 but a one-word actual subset "
        "satisfies the stated necessary budget premise and needs one cylinder; "
        "the P(n) leaf floor requires an unstated extendability/equality theorem"
    )


if __name__ == "__main__":
    main()
