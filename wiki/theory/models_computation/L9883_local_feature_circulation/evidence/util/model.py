"""The explicit complete ternary product machine and literal integer features."""

from __future__ import annotations

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation, including under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


@lru_cache(maxsize=1)
def transition_table() -> tuple[tuple[int, ...], ...]:
    """Number reachable pairs by breadth-first discovery, digits 0,1,2."""
    machines = [
        json.loads((ASSETS / f'transitions_{i}.json').read_text()) for i in range(2)
    ]
    for machine in machines:
        require(
            all(
                len(row) == 3
                and all(isinstance(q, int) and 0 <= q < len(machine) for q in row)
                for row in machine
            ),
            'complete input transition table',
        )
    states = [(0, 0)]
    index = {(0, 0): 0}
    result = []
    for first, second in states:
        row = []
        for digit in range(3):
            pair = (machines[0][first][digit], machines[1][second][digit])
            if pair not in index:
                index[pair] = len(states)
                states.append(pair)
            row.append(index[pair])
        result.append(tuple(row))
    require(len(result) == 20916, 'reachable product has 20916 states')
    return tuple(result)


def ternary(n: int) -> list[int]:
    """Canonical most-significant-first word of a positive integer."""
    require(n > 0, 'canonical positive input')
    digits = []
    while n:
        n, digit = divmod(n, 3)
        digits.append(digit)
    return digits[::-1]


def valuation(n: int) -> int:
    """Exact valuation at two of a nonzero integer."""
    require(n != 0, 'valuation is defined')
    n = abs(n)
    return (n & -n).bit_length() - 1


def step(n: int, multiplier: int = 3, offset: int = 1) -> int:
    """One shortcut step; callers enforce the halt and domain guards."""
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def visit(state: int, digits: list[int]) -> tuple[int, Counter[int]]:
    """Read a word and count source-state/digit transitions."""
    table = transition_table()
    counts: Counter[int] = Counter()
    for digit in digits:
        counts[3 * state + digit] += 1
        state = table[state][digit]
    return state, counts


@lru_cache(maxsize=10000)
def observations(n: int) -> tuple[tuple[int, ...], Counter[int]]:
    """Actual joint feature f=(q,H,b0,b1,b10) and complete counts C."""
    state, counts = visit(0, ternary(n))
    return (
        state,
        n.bit_length(),
        valuation(n),
        valuation(n + 1),
        valuation(n + 10),
    ), counts


def contrast(counts: Counter[int], transition: int) -> int:
    """The centered outgoing-digit count 3 C_sd minus all exits from s."""
    state = transition // 3
    return 3 * counts[transition] - sum(counts[3 * state + d] for d in range(3))


CONTROL_CYCLES = (
    (3, -1, (5, 7, 10)),
    (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
    (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    (5, 1, (17, 43, 108, 54, 27, 68, 34)),
)
