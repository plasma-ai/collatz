"""Complete finite-height inverse policies with exact dyadic intervals.

All arithmetic is integer arithmetic. A cycle or exhausted state cap raises;
neither is converted into a certificate. No forward-entry assumption is used.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isqrt


@dataclass(frozen=True)
class PolicyResult:
    """Enclosed stopping cost and a sufficient finite depth."""

    lower: int
    upper: int
    scale: int
    depth: int
    states: int


def finite_policy(
    root: int, height: int, *, bits: int = 80, state_cap: int = 250000,
) -> PolicyResult:
    """Enclose a full policy at s=3/2, c=200001/200000, F<=199999.

    Every out-of-height branch pays one. The complete boundary sum is
    w_a/(1-1/8) at its first exponent a. Intervals enclose all min, sum
    and product operations. Internal states are evaluated after their
    children; a detected directed cycle is an error, not an erased return.
    """
    if root < 1 or root % 2 != 1 or height < max(root, 199999) or bits < 16:
        raise ValueError("Invalid positive odd root, height, or precision")
    scale = 1 << bits

    def rational(numerator: int, denominator: int) -> tuple[int, int]:
        return numerator * scale // denominator, (numerator * scale + denominator - 1) // denominator

    def product(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
        return left[0] * right[0] // scale, (left[1] * right[1] + scale - 1) // scale

    price = rational(200001, 200000)
    tail_factor = rational(8, 7)
    weights: dict[int, tuple[int, int]] = {}

    def weight(exponent: int) -> tuple[int, int]:
        if exponent not in weights:
            denominator = 8**exponent
            numerator = 27 * scale**2
            low = isqrt(numerator // denominator)
            high = low + 1
            if not low**2 * denominator <= numerator <= high**2 * denominator:
                raise ArithmeticError("Invalid square-root enclosure")
            weights[exponent] = low, high
        return weights[exponent]

    def row(n: int) -> tuple[list[tuple[int, int]], int]:
        exponent = 2 if n % 3 == 1 else 1
        children = []
        while ((n << exponent) - 1) // 3 <= height:
            child, remainder = divmod((n << exponent) - 1, 3)
            if remainder or child < 1 or child % 2 != 1 or 3 * child + 1 != n << exponent:
                raise ArithmeticError("Nonliteral inverse child")
            children.append((exponent, child))
            exponent += 2
        return children, exponent

    states: dict[int, tuple[int, int, int]] = {}
    active: set[int] = set()
    stack = [(root, False)]
    visited = 0
    while stack:
        n, exiting = stack.pop()
        if n in states:
            continue
        if not exiting:
            if n in active:
                raise RuntimeError("A directed cycle prevents this acyclic-policy certificate")
            visited += 1
            if visited > state_cap:
                raise RuntimeError("State cap exhausted; no certificate")
        if n <= 199999:
            states[n] = (0, 0, 0)
            continue
        if n % 3 == 0:
            states[n] = (0, 0, 1)
            continue
        if exiting:
            children, first = row(n)
            low, high = product(weight(first), tail_factor)
            depth = 1
            for exponent, child in children:
                child_low, child_high, child_depth = states[child]
                term_low, term_high = product(weight(exponent), (child_low, child_high))
                low += term_low
                high += term_high
                depth = max(depth, child_depth + 1)
            low, high = product((low, high), price)
            states[n] = (min(scale, low), min(scale, high), depth)
            active.remove(n)
            continue
        active.add(n)
        stack.append((n, True))
        children, _ = row(n)
        stack.extend((child, False) for _, child in children if child not in states)

    low, high, depth = states[root]
    if active:
        raise RuntimeError("Unsettled policy states")
    return PolicyResult(low, high, scale, depth, len(states))
