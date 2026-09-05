#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for frozen claim L568.

Author route (frozen evidence/main.py): iterate the inverse-doubling
``b -> (b + (b mod 2) D) / 2`` recurrence and sample seeded random pairs.

This route is structurally disjoint.  It obtains the periodic word by ordinary
left-to-right binary long division of ``(D-b)/D``.  Complementing and reversing
that real binary period gives the least-significant-first 2-adic period of
``-b/D``.  Independently, it enumerates the coset by *forward* doubling
``b -> 2b mod D``.  It exhausts every unit at every odd ``D <= --max-d`` and
also checks selected S-unit ladder cosets.  It never invokes the author's
inverse-halving recurrence or imports author code.

All load-bearing arithmetic is Python integer arithmetic.  In particular,
``floor(log2(D/m))`` is computed by shifts, not floating point.

Failure inputs:
* a disagreement between the long-division word and forward-coset parity;
* any zero run whose length differs from v_2 of its opening state;
* any failure of the exact z_max bracket or run-closer bijection;
* a failure of the sign-split equivalence or sieve property.

``--negative-control`` corrupts one long-division digit for (D,b)=(7,1).
It exits 0 only when the ordinary checks detect the corruption, demonstrating
that this leg is not decorative.
"""

from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class CaseResult:
    D: int
    b: int
    period: int
    coset_minimum: int
    longest_zero_run: int
    zero_runs: int


def forward_coset(D: int, b: int) -> list[int]:
    """Enumerate b<2> in forward-doubling order."""
    assert D >= 3 and D % 2 == 1 and math.gcd(D, b) == 1
    out: list[int] = []
    seen: set[int] = set()
    x = b % D
    while not out or x != out[0]:
        if x in seen:
            raise AssertionError(f"forward orbit repeated away from start: D={D}, b={b}")
        out.append(x)
        seen.add(x)
        x = (2 * x) % D
    return out


def real_binary_period_of_complement(D: int, b: int) -> list[int]:
    """Long-divide (D-b)/D, returning its purely periodic binary digits."""
    r0 = (D - b) % D
    assert r0 != 0
    digits: list[int] = []
    r = r0
    while not digits or r != r0:
        twice = 2 * r
        digit, r = divmod(twice, D)
        assert digit in (0, 1)
        digits.append(digit)
    return digits


def two_adic_period_from_long_division(
    D: int, b: int, *, corrupt_first_digit: bool = False
) -> list[int]:
    """Recover the 2-adic period of -b/D without inverse halving."""
    real_complement = real_binary_period_of_complement(D, b)
    # 1-(D-b)/D=b/D complements the nonterminating periodic real word.
    # Reversing changes forward powers of 2 to inverse powers.
    digits = [1 - digit for digit in reversed(real_complement)]
    if corrupt_first_digit:
        digits[0] ^= 1
    return digits


def v2_positive(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def cyclic_zero_runs(digits: list[int]) -> list[tuple[int, int]]:
    """Return (opening offset, length) for every maximal cyclic zero block."""
    n = len(digits)
    assert n and any(digits)
    runs: list[tuple[int, int]] = []
    for t in range(n):
        if digits[t] == 0 and digits[(t - 1) % n] == 1:
            length = 0
            while digits[(t + length) % n] == 0:
                length += 1
                if length > n:
                    raise AssertionError("all-zero cyclic word")
            runs.append((t, length))
    return runs


def floor_log2_ratio(D: int, m: int) -> int:
    """Exact floor(log_2(D/m)); equality D=m*2^k is allowed."""
    assert D >= m > 0
    k = max(0, D.bit_length() - m.bit_length())
    while m << k > D:
        k -= 1
    while m << (k + 1) <= D:
        k += 1
    return k


def divisors_gt_one(n: int) -> set[int]:
    """All positive divisors > 1, by exact trial division."""
    out: set[int] = set()
    q = 1
    while q * q <= n:
        if n % q == 0:
            if q > 1:
                out.add(q)
            if n // q > 1:
                out.add(n // q)
        q += 1
    return out


def check_case(
    D: int, b: int, *, corrupt_first_digit: bool = False
) -> CaseResult:
    forward = forward_coset(D, b)
    n = len(forward)
    digits = two_adic_period_from_long_division(
        D, b, corrupt_first_digit=corrupt_first_digit
    )
    if len(digits) != n:
        raise AssertionError(
            f"period mismatch D={D}, b={b}: digits={len(digits)}, coset={n}"
        )

    # At 2-adic offset t, the state is b*2^{-t}; locate it by walking the
    # independently generated forward cycle backward.
    states = [forward[(-t) % n] for t in range(n)]
    parity = [state & 1 for state in states]
    if digits != parity:
        raise AssertionError(
            f"long-division/parity disagreement D={D}, b={b}"
        )

    runs = cyclic_zero_runs(digits)
    for opening, length in runs:
        expected = v2_positive(states[opening])
        if length != expected:
            raise AssertionError(
                f"zero-run law D={D}, b={b}, t={opening}: "
                f"got {length}, expected {expected}"
            )

    m = min(forward)
    if m % 2 != 1:
        raise AssertionError(f"coset minimum is even D={D}, b={b}, m={m}")
    longest = max((length for _, length in runs), default=0)
    expected_longest = floor_log2_ratio(D, m)
    if longest != expected_longest:
        raise AssertionError(
            f"z_max D={D}, b={b}: got {longest}, expected {expected_longest}"
        )
    if not ((m << longest) < D <= (m << (longest + 1))):
        raise AssertionError(f"strict z_max bracket failed D={D}, b={b}, m={m}")

    # A run closes at the first odd state after its zero block.  Verify the
    # claimed bijection as equality of the actual witness sets, not just counts.
    closing_states = {states[(opening + length) % n] for opening, length in runs}
    claimed_closers = {y for y in forward if y % 2 == 1 and 2 * y < D}
    if closing_states != claimed_closers:
        raise AssertionError(
            f"run-closer witness mismatch D={D}, b={b}: "
            f"{sorted(closing_states)} != {sorted(claimed_closers)}"
        )
    if len(closing_states) != len(runs):
        raise AssertionError(f"run-closer map not injective D={D}, b={b}")

    subgroup = set(forward_coset(D, 1))
    coset = set(forward)
    negated = {(-x) % D for x in coset}
    minus_one_in_subgroup = D - 1 in subgroup
    if (coset == negated) != minus_one_in_subgroup:
        raise AssertionError(f"sign-split criterion failed D={D}, b={b}")

    if coset != subgroup:
        bad_divisors = divisors_gt_one(m) & subgroup
        if bad_divisors:
            raise AssertionError(
                f"sieve failed D={D}, b={b}, m={m}, divisors={bad_divisors}"
            )

    return CaseResult(D, b, n, m, longest, len(runs))


def ladder_cases(full: bool) -> list[tuple[int, int, str]]:
    rungs = [
        (5, 3, 1),
        (8, 5, 5),
        (19, 12, 13),
    ]
    if full:
        rungs.append((27, 17, 7153))
    out: list[tuple[int, int, str]] = []
    for A, K, previous in rungs:
        D = abs(2**A - 3**K)
        inv = pow(previous, -1, D)
        out.append((D, inv, f"({A},{K})+"))
        out.append((D, (-inv) % D, f"({A},{K})-"))
    return out


def run(max_d: int, full: bool) -> int:
    checked = 0
    periods = 0
    for D in range(3, max_d + 1, 2):
        for b in range(1, D):
            if math.gcd(D, b) != 1:
                continue
            result = check_case(D, b)
            checked += 1
            periods += result.period

    rung_rows: list[tuple[str, CaseResult]] = []
    for D, b, label in ladder_cases(full):
        result = check_case(D, b)
        rung_rows.append((label, result))

    print(
        "PASS independent L568 identity attack: "
        f"{checked} unit pairs exhaustively checked for odd 3<=D<={max_d}; "
        f"{periods} total small-case period digits"
    )
    for label, row in rung_rows:
        print(
            f"PASS rung={label} D={row.D} b={row.b} period={row.period} "
            f"m={row.coset_minimum} zmax={row.longest_zero_run} "
            f"runs={row.zero_runs}"
        )
    print(
        "PASS primitives: real long division of (D-b)/D + complement/reversal; "
        "forward doubling; integer-shift logarithm; explicit closer witnesses"
    )
    return 0


def negative_control() -> int:
    try:
        check_case(7, 1, corrupt_first_digit=True)
    except AssertionError as exc:
        print(f"PASS negative control detected corrupted digit: {exc}")
        return 0
    print("FAIL negative control was not detected")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-d", type=int, default=255)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    if args.max_d < 3 or args.max_d % 2 == 0:
        parser.error("--max-d must be an odd integer >= 3")
    if args.negative_control:
        return negative_control()
    return run(args.max_d, args.full)


if __name__ == "__main__":
    sys.exit(main())
