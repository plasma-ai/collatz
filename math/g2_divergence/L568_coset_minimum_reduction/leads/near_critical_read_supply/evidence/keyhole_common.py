#!/usr/bin/env python3
"""Exact stdlib helpers for the 137.2 near-critical supply battery.

This module deliberately contains no verdicts.  The executable drivers beside
it bind their mathematical assertions to process exits and write their own
artifacts.  All arithmetic here is integral.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Iterable


V = 6
MASK = (1 << (V + 1)) - 1
KEYHOLE = {"plus", "twin", "merged"}


# Complete conductor factorizations and p-1 factorizations used only by the
# finite small-head sheet census.  The decisive boundary-ray refutation and
# the class theorem do not depend on these tables.  Every product and every
# derived order is checked by the drivers before a census row is accepted.
RUNG_FACTORS: dict[tuple[int, int], dict[int, int]] = {
    (84, 53): {
        11: 1,
        467: 1,
        11979433: 1,
        657030219467: 1,
    },
    (233, 147): {
        5: 1,
        73984847: 1,
        175717536307: 1,
        1541724869331146741457189065587760714621213897909: 1,
    },
}

PM1: dict[int, dict[int, int]] = {
    5: {2: 2},
    11: {2: 1, 5: 1},
    467: {2: 1, 233: 1},
    11979433: {2: 3, 3: 2, 379: 1, 439: 1},
    73984847: {2: 1, 13: 1, 2845571: 1},
    175717536307: {2: 1, 3: 1, 13: 1, 179: 1, 12585413: 1},
    657030219467: {2: 1, 137: 1, 2397920509: 1},
    1541724869331146741457189065587760714621213897909: {
        2: 2,
        13: 1,
        61: 1,
        2708310289: 1,
        33192111851: 1,
        5406801111464230772349551: 1,
    },
}


def product(factors: dict[int, int] | Counter[int]) -> int:
    ans = 1
    for prime, exponent in factors.items():
        ans *= prime**exponent
    return ans


def conductor(A: int, K: int) -> int:
    return abs((1 << A) - 3**K)


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


class Verdict:
    """Small exit-bound check ledger shared by the drivers."""

    def __init__(self) -> None:
        self.checks = 0
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, shown: object) -> None:
        self.checks += 1
        if not condition:
            self.failures.append(name)
        print(f"[{'ok' if condition else 'FAIL'}] {name}: {shown}")

    def exit_code(self) -> int:
        print(
            f"VERDICT: {'PASS' if not self.failures else 'FAIL'} "
            f"({self.checks} checks, {len(self.failures)} failures)"
        )
        if self.failures:
            print("FAILED CHECKS: " + ", ".join(self.failures))
            return 1
        return 0


def exact_order_from_multiple(
    base: int, modulus: int, factors: Counter[int]
) -> int:
    """Return ord_modulus(base), given a fully factored group-order multiple."""
    order = product(factors)
    if pow(base, order, modulus) != 1:
        raise AssertionError("supplied exponent is not an order multiple")
    remaining = Counter(factors)
    for prime in sorted(factors):
        while remaining[prime] and pow(base, order // prime, modulus) == 1:
            order //= prime
            remaining[prime] -= 1
    remaining += Counter()
    if product(remaining) != order:
        raise AssertionError("order-factor reduction mismatch")
    for prime in remaining:
        if pow(base, order // prime, modulus) == 1:
            raise AssertionError("derived order is not minimal at a prime")
    return order


def local_components(factors: dict[int, int]) -> list[dict[str, int]]:
    parts: list[dict[str, int]] = []
    if product(factors) <= 1:
        raise AssertionError("empty conductor factorization")
    primes = list(factors)
    for i, p in enumerate(primes):
        for q in primes[i + 1 :]:
            if math.gcd(p, q) != 1:
                raise AssertionError("conductor factors are not pairwise coprime")
    for prime, exponent in factors.items():
        if product(PM1[prime]) != prime - 1:
            raise AssertionError(f"bad p-1 factorization at {prime}")
        modulus = prime**exponent
        ff = Counter(PM1[prime])
        ff[prime] += exponent - 1
        parts.append(
            {
                "modulus": modulus,
                "order": exact_order_from_multiple(2, modulus, ff),
            }
        )
    return parts


def tiny_log(base: int, target: int, order: int, modulus: int) -> int | None:
    value = 1
    for exponent in range(order):
        if value == target:
            return exponent
        value = value * base % modulus
    return None


def local_member(value: int, parts: list[dict[str, int]]) -> bool:
    return all(
        math.gcd(value, part["modulus"]) == 1
        and pow(value, part["order"], part["modulus"]) == 1
        for part in parts
    )


def diagonal_member(value: int, parts: list[dict[str, int]]) -> bool:
    """Membership in diagonal <2>, via local logs and generalized CRT.

    Once local membership holds, a global exponent exists precisely when the
    local exponents agree modulo every pairwise gcd of the local orders.  The
    reduced logs have orders at most 26 on the two audited rungs.
    """
    if not local_member(value, parts):
        return False
    reduced_logs: dict[tuple[int, int], int | None] = {}
    for left_index, left in enumerate(parts):
        for right_index in range(left_index + 1, len(parts)):
            right = parts[right_index]
            common = math.gcd(left["order"], right["order"])
            if common == 1:
                continue
            logs: list[int | None] = []
            for index, part in ((left_index, left), (right_index, right)):
                key = (index, common)
                if key not in reduced_logs:
                    quotient = part["order"] // common
                    reduced_logs[key] = tiny_log(
                        pow(2, quotient, part["modulus"]),
                        pow(value, quotient, part["modulus"]),
                        common,
                        part["modulus"],
                    )
                logs.append(reduced_logs[key])
            if logs[0] is None or logs[0] != logs[1]:
                return False
    return True


def classify_head(B: int, D: int, parts: list[dict[str, int]]) -> str:
    if B <= 0 or B >= D or math.gcd(B, D) != 1:
        return "nonunit"
    plus = diagonal_member(B, parts)
    twin = diagonal_member((-B) % D, parts)
    if plus and twin:
        return "merged"
    if plus:
        return "plus"
    if twin:
        return "twin"
    return "other"


def carry_step(B: int, D: int, mutation: str = "none") -> int:
    if mutation == "minus_carry":
        return (B - (B % 2) * D) // 2
    return (B + (B % 2) * D) // 2


def state_base(m: int, A: int, D: int) -> int:
    R = m - (1 << A)
    if not 0 <= R < (1 << A):
        raise ValueError("state is outside the requested dyadic window")
    X = (D * R) % (1 << A)
    return (-X) % D


def reads_of_state(
    m: int,
    A: int,
    D: int,
    *,
    v: int = V,
    mutation: str = "none",
) -> tuple[int, ...]:
    """Direct rung-scale reads, endpoints h in [v,A], from first principles."""
    R = m - (1 << A)
    if not 0 <= R < (1 << A):
        raise ValueError("state is outside the requested dyadic window")
    B = state_base(m, A, D)
    reads: list[int] = []
    threshold_shift = v + (1 if mutation == "threshold_half" else 0)
    target = 0 if mutation == "top_zero" else (1 << v)
    mask = (1 << (v + 1)) - 1
    for h in range(A + 1):
        if h >= v and B % 2 == 1 and (B << threshold_shift) < D:
            if ((m >> (h - v)) & mask) == target:
                reads.append(h)
        B = carry_step(B, D, mutation)
    return tuple(reads)


def endpoint_state(m: int, A: int, D: int, h: int) -> int:
    B = state_base(m, A, D)
    for _ in range(h):
        B = carry_step(B, D)
    return B


def compatible_j_count(A: int, D: int, h: int, B: int) -> int:
    """Number of height-A residues with v2(R)=h and endpoint head B.

    Put L=2^(A-h), x=[D rho]_L, rho odd, and x=jD-B.  Compatibility
    requires j parity opposite B: j even for B odd, j odd for B even.
    """
    L = 1 << (A - h)
    J = (L + B - 1) // D
    return J // 2 if B % 2 else (J + 1) // 2


def state_from_head(A: int, D: int, h: int, B: int, j: int) -> int:
    """Construct the unique height-A state represented by (h,B,j)."""
    if not 1 <= B < D:
        raise ValueError("head out of range")
    if (j - (B + 1)) % 2:
        raise ValueError("j/head parity is incompatible with an odd cofactor")
    L = 1 << (A - h)
    x = j * D - B
    if not 0 < x < L or x % 2 == 0:
        raise ValueError("coordinate does not represent an h-exact residue")
    rho = (x * pow(D, -1, L)) % L
    if rho == 0 or rho % 2 == 0:
        raise AssertionError("cofactor is not odd")
    R = rho << h
    m = (1 << A) + R
    if v2(R) != h:
        raise AssertionError("constructed residue has the wrong valuation")
    if endpoint_state(m, A, D, h) != B:
        raise AssertionError("constructed endpoint head mismatch")
    return m


def compatible_js(A: int, D: int, h: int, B: int) -> tuple[int, ...]:
    L = 1 << (A - h)
    J = (L + B - 1) // D
    parity = (B + 1) % 2
    first = 2 if parity == 0 else 1
    return tuple(range(first, J + 1, 2))


def lowest_endpoint_reads(m: int, A: int, D: int, *, v: int = V) -> bool:
    R = m - (1 << A)
    if R <= 0:
        return False
    h = v2(R)
    return h in reads_of_state(m, A, D, v=v)


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def trajectory(seed: int, cap: int = 1_000_000) -> tuple[int, ...]:
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(t_step(values[-1]))
    if values[-1] != 1:
        raise RuntimeError(f"trajectory did not reach 1 within {cap} steps")
    return tuple(values)


def height_visits(values: Iterable[int], A: int) -> tuple[int, ...]:
    return tuple(n for n in values if n.bit_length() - 1 == A)

