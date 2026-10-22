"""Exact finite positive-step identities for signed canonical binary costs."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction


def profile(n: int, memory: int) -> Counter[str]:
    """Read the full canonical binary expansion from the most significant end."""
    if n < 1 or memory < 1:
        raise ValueError('positive integer and memory required')
    result: Counter[str] = Counter()
    state = 0
    modulus = 2**memory
    for bit in bin(n)[2:]:
        digit = int(bit)
        result[f'c_{state}_{digit}'] += 1
        state = (2 * state + digit) % modulus
    result[f'h_{state}'] += 1
    return result


def window_identity(data: dict) -> bool:
    """Check a nonnegative sum of actual drops equals minus the zero-loop cost."""
    memory = data.get('memory')
    if memory not in (3, 4) or data.get('bound') != 2:
        return False
    total: dict[str, Fraction] = {}
    for text, coefficient in data.get('step_multipliers', {}).items():
        n, weight = int(text), Fraction(coefficient)
        if n < 2 or n % 8 == 7 or weight < 0:
            return False
        successor = (3 * n + 1) // 2 if n % 2 else n // 2
        before, after = profile(n, memory), profile(successor, memory)
        for key in before.keys() | after.keys():
            total[key] = total.get(key, Fraction(0)) + weight * (
                before[key] - after[key]
            )
    return {key: value for key, value in total.items() if value} == {'c_0_0': -1}
