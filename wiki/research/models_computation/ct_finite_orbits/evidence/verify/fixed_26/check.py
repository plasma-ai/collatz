# evidence: entry
"""Exact independent finite checks for the fixed-26 reduction.

Run from the repository root:
  python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/check.py

Python 3.10+ and its standard library suffice; runtime is below one second.
The source instructions are transcribed from Figure 6, printed page 294 of
Small universal register machines, TCS 168 (1996), 267-301. The comparison
macros and base integers are the mathematical data frozen on 2026-11-03 in
wiki/research/models_computation/ct_finite_orbits/fixed_generators.md.

This checks all feasible finite source-control paths between the four kept
states by exact symbolic intervals, not by a bounded sample of counters.
It also checks the nine displayed bases, all their CRT conditions, pairwise
coprimality, and the clock-base conditions. It does not check universality,
global mortality, or the infinite group-orbit argument.

--inject-failure macro or --inject-failure base deliberately changes one input
and must exit nonzero, including under python3 -O. No bare assertion is used.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd, isqrt, prod

REGISTERS = (0, 1, 2, 4, 5, 6, 7)
KEPT = frozenset((1, 4, 7, 18))
STOP = 0

# Each tuple is (operation, register, zero/only target, positive target).
# The only test without decrement is state 13.
INSTRUCTIONS = {
    1: ('dec', 1, 6, 3),
    3: ('inc', 7, 1, None),
    4: ('dec', 5, 7, 6),
    6: ('inc', 6, 4, None),
    7: ('dec', 6, 4, 9),
    9: ('inc', 5, 10, None),
    10: ('dec', 7, 13, 12),
    12: ('inc', 1, 7, None),
    13: ('test', 6, 1, 14),
    14: ('dec', 4, 16, 1),
    16: ('dec', 5, 23, 18),
    18: ('dec', 5, 27, 20),
    20: ('dec', 5, 30, 22),
    22: ('inc', 4, 16, None),
    23: ('dec', 0, 1, 32),
    27: ('dec', 2, 1, 32),
    30: ('inc', 0, 31, None),
    31: ('inc', 2, 32, None),
    32: ('dec', 4, STOP, 1),
}


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation even when optimization removes assertions."""
    if not condition:
        raise ValueError(message)


@dataclass(frozen=True)
class Interval:
    """Represent a closed interval of initial nonnegative register values."""

    lower: int = 0
    upper: int | None = None

    def meet(self, lower: int, upper: int | None) -> Interval | None:
        """Intersect with another interval, returning None when it is empty."""
        new_lower = max(self.lower, lower)
        new_upper = self.upper
        if upper is not None:
            new_upper = upper if new_upper is None else min(new_upper, upper)
        if new_upper is not None and new_lower > new_upper:
            return None
        return Interval(new_lower, new_upper)


@dataclass(frozen=True)
class Macro:
    """Record a complete symbolic path and its net register translation."""

    source: int
    target: int
    bounds: tuple[Interval, ...]
    changes: tuple[int, ...]


def expected_macro(
    source: int,
    target: int,
    equal: dict[int, int],
    at_least: dict[int, int],
    changes: dict[int, int],
) -> Macro:
    """Expand one row of the frozen macro table into interval normal form."""
    bounds = tuple(
        Interval(equal[r], equal[r]) if r in equal else Interval(at_least.get(r, 0))
        for r in REGISTERS
    )
    return Macro(source, target, bounds, tuple(changes.get(r, 0) for r in REGISTERS))


EXPECTED = (
    expected_macro(1, 4, {1: 0}, {}, {6: 1}),
    expected_macro(1, 1, {}, {1: 1}, {1: -1, 7: 1}),
    expected_macro(4, 7, {5: 0}, {}, {}),
    expected_macro(4, 4, {}, {5: 1}, {5: -1, 6: 1}),
    expected_macro(7, 4, {6: 0}, {}, {}),
    expected_macro(7, 7, {}, {6: 1, 7: 1}, {1: 1, 5: 1, 6: -1, 7: -1}),
    expected_macro(7, 1, {6: 1, 7: 0}, {}, {5: 1, 6: -1}),
    expected_macro(7, 18, {7: 0, 4: 0}, {6: 2}, {6: -1}),
    expected_macro(7, 1, {7: 0}, {6: 2, 4: 1}, {4: -1, 5: 1, 6: -1}),
    expected_macro(18, 1, {5: 0, 2: 0}, {}, {}),
    expected_macro(18, STOP, {5: 0, 4: 0}, {2: 1}, {2: -1}),
    expected_macro(18, 1, {5: 0}, {2: 1, 4: 1}, {2: -1, 4: -1}),
    expected_macro(18, STOP, {5: 1, 4: 0}, {}, {0: 1, 2: 1, 5: -1}),
    expected_macro(18, 1, {5: 1}, {4: 1}, {0: 1, 2: 1, 4: -1, 5: -1}),
    expected_macro(18, 1, {5: 2, 0: 0}, {}, {4: 1, 5: -2}),
    expected_macro(18, 1, {5: 2}, {0: 1}, {0: -1, 5: -2}),
    expected_macro(18, 18, {}, {5: 3}, {4: 1, 5: -3}),
)


def derive_macros(
    instructions: dict[int, tuple[str, int, int, int | None]],
) -> list[Macro]:
    """Split every tested interval until another kept state or Stop is reached."""
    result: list[Macro] = []

    def visit(
        source: int,
        state: int,
        bounds: tuple[Interval, ...],
        changes: tuple[int, ...],
        internal_path: tuple[int, ...],
    ) -> None:
        # A repeated internal state would invalidate this finite path check.
        require(state not in internal_path, f'internal control cycle at {state}')
        operation, register, zero, positive = instructions[state]
        index = REGISTERS.index(register)
        offset = changes[index]
        path = (*internal_path, state)

        def dispatch(
            target: int | None,
            new_bounds: tuple[Interval, ...],
            new_changes: tuple[int, ...],
        ) -> None:
            if target is None:
                raise ValueError('missing target on a feasible path')
            if target in KEPT or target == STOP:
                result.append(Macro(source, target, new_bounds, new_changes))
            else:
                require(target in instructions, f'unlisted target {target}')
                visit(source, target, new_bounds, new_changes, path)

        if operation == 'inc':
            new_changes = list(changes)
            new_changes[index] += 1
            dispatch(zero, bounds, tuple(new_changes))
            return

        require(operation in ('dec', 'test'), f'unknown operation {operation}')
        # Current contents equal initial contents plus the accumulated offset.
        for is_positive, target in ((False, zero), (True, positive)):
            lower = 1 - offset if is_positive else -offset
            upper = None if is_positive else -offset
            narrowed = bounds[index].meet(lower, upper)
            if narrowed is None:
                continue
            new_bounds = list(bounds)
            new_bounds[index] = narrowed
            new_changes = list(changes)
            if is_positive and operation == 'dec':
                new_changes[index] -= 1
            dispatch(target, tuple(new_bounds), tuple(new_changes))

    for source in sorted(KEPT):
        visit(source, source, (Interval(),) * len(REGISTERS), (0,) * len(REGISTERS), ())
    return result


def check_macros(inject_failure: bool) -> None:
    """Compare the symbolic path enumeration with every frozen macro row."""
    instructions = dict(INSTRUCTIONS)
    if inject_failure:
        instructions[13] = ('test', 6, 14, 14)
    require(len(instructions) == 19, 'source does not have nineteen instructions')
    targets = {
        target
        for _, _, zero, positive in instructions.values()
        for target in (zero, positive)
        if target is not None
    }
    require(
        targets - instructions.keys() == {STOP}, 'source has another missing target'
    )
    actual = derive_macros(instructions)
    require(len(actual) == 17, f'derived {len(actual)} paths instead of seventeen')
    require(len(set(actual)) == 17, 'distinct feasible paths produced duplicate macros')
    require(set(actual) == set(EXPECTED), 'derived macros differ from the frozen table')


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
BASES = (
    111546436,
    74364291,
    44618575,
    127481641,
    81124681,
    102965941,
    39369331,
    58708651,
    29099071,
)


def check_bases(inject_failure: bool) -> None:
    """Check the explicit CRT bases and their required coprimalities."""
    bases = list(BASES)
    if inject_failure:
        bases[0] += 1
    require(len(set(PRIMES)) == 9, 'test primes are not distinct')
    for p in PRIMES:
        require(
            p > 1 and all(p % a for a in range(2, isqrt(p) + 1)), f'{p} is not prime'
        )
    period = prod(PRIMES)
    for i, b in enumerate(bases):
        require(
            1 < b < period, f'base {i} is not the least positive CRT representative'
        )
        for j, p in enumerate(PRIMES):
            require(
                b % p == (0 if i == j else 1),
                f'CRT condition failed for base {i}, prime {j}',
            )
    for i, b in enumerate(bases):
        for j in range(i):
            require(gcd(b, bases[j]) == 1, f'bases {i} and {j} are not coprime')
    clock = 1 + prod(bases)
    for i, (b, p) in enumerate(zip(bases, PRIMES, strict=True)):
        require(gcd(clock, b) == 1, f'clock and base {i} are not coprime')
        require(clock % p == 1, f'clock is not one modulo test prime {i}')


def main() -> None:
    """Run the full finite check or one deliberately corrupted input."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inject-failure', choices=('macro', 'base'))
    args = parser.parse_args()
    check_macros(args.inject_failure == 'macro')
    check_bases(args.inject_failure == 'base')
    print(
        'PASS: 17 exact symbolic source paths; 81 base congruences; 36 base gcds; 18 clock conditions'
    )


if __name__ == '__main__':
    main()
