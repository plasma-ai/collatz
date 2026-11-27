"""Literal mixed-radix profiles; all observations come from one integer."""

from __future__ import annotations

import importlib.util
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
MODEL = (
    ROOT
    / 'wiki/theory/models_computation/L9883_local_feature_circulation/evidence/util/model.py'
)
SPEC = importlib.util.spec_from_file_location('literal_reserve_model', MODEL)
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load the retained terminal machine')
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)
require = model.require
step = model.step
observations = model.observations
CONTROL_CYCLES = model.CONTROL_CYCLES


@lru_cache(maxsize=1)
def closed_states() -> frozenset[int]:
    """The class reachable from the reset state; its complement is transient."""
    table = model.transition_table()
    reached = {41}
    queue = [41]
    for state in queue:
        for target in table[state]:
            if target not in reached:
                reached.add(target)
                queue.append(target)
    return frozenset(reached)


@lru_cache(maxsize=2000)
def local(n: int) -> tuple:
    """f, ternary length, six leading digits, and the literal transient path."""
    digits = model.ternary(n)
    table = model.transition_table()
    recurrent = closed_states()
    state = 0
    entry = []
    for digit in digits:
        if state not in recurrent:
            entry.append((state, digit))
        state = table[state][digit]
    return observations(n)[0], len(digits), ''.join(map(str, digits[:6])), tuple(entry)


def replay(n: int, m: int, parities: list[int], follow: int = 0) -> None:
    """Reject a nonliteral source, target, parity, unit, or halt guard."""
    x = n
    for parity in parities:
        require(x > 1 and x % 3 != 0 and x % 2 == parity, 'native interior guard')
        x = step(x)
    require(x == m and m > 1 and m % 3 != 0, 'native endpoint')
    for parity in parities[:follow]:
        require(x > 1 and x % 3 != 0 and x % 2 == parity, 'continuation guard')
        x = step(x)


@lru_cache(maxsize=2500)
def profile(n: int) -> tuple[int, ...]:
    """Signed binary prefixes of all ternary truncations, aligned at the top."""
    result = [0] * (n.bit_length() + 1)
    while n:
        for h, digit in enumerate(bin(n)[2:], 1):
            result[h] += 1 - 2 * int(digit)
        n //= 3
    return tuple(result)


@lru_cache(maxsize=2500)
def unsigned(n: int) -> tuple[int, ...]:
    """Unsigned populations with exactly the same height convention."""
    result = [0] * (n.bit_length() + 1)
    while n:
        for h in range(1, n.bit_length() + 1):
            result[h] += 1
        n //= 3
    return tuple(result)


def at(values: tuple | list, h: int) -> int:
    """Read a height coordinate with zero padding."""
    return values[h] if h < len(values) else 0


def lattice(n: int, size: int) -> tuple[int, ...]:
    """Count every actual floor value 1 through size without sampling."""
    counts = [0] * size
    while n:
        quotient = n >> max(0, n.bit_length() - size.bit_length())
        while quotient > size:
            quotient //= 2
        while quotient:
            counts[quotient - 1] += 1
            quotient //= 2
        n //= 3
    return tuple(counts)


def energy(n: int, vector: tuple[int, ...], power: int) -> int:
    """Evaluate one signed-profile band energy exactly."""
    p = profile(n)
    return sum(
        h**power * sum(v * at(p, h + j) for j, v in enumerate(vector)) ** 2
        for h in range(2, len(p))
    )


def energy_features(n: int, filters: list, complement: bool = False) -> dict:
    """Evaluate the complete finite E or E/F cone at one integer."""
    if n == 1:
        return {}
    f = observations(n)[0]
    result = {('H',): n.bit_length(), ('f', *f): 1}
    p, c = profile(n), unsigned(n)
    for index, vector in enumerate(filters):
        e, opposite = [0, 0], [0, 0]
        for h in range(2, len(p)):
            value = sum(v * at(p, h + j) for j, v in enumerate(vector))
            bound = sum(abs(v) * at(c, h + j) for j, v in enumerate(vector))
            require(
                bound >= abs(value) and (bound - value) % 2 == 0,
                'population square bound',
            )
            for power in (0, 1):
                e[power] += h**power * value**2
                opposite[power] += h**power * ((bound**2 - value**2) // 4)
        for kind, values in [('E', e)] + ([('F', opposite)] if complement else []):
            for power in (0, 1):
                result[kind, index, power] = values[power]
                result['q' + kind, f[0], index, power] = values[power]
    return result


def odd_exit(n: int) -> tuple[int, int]:
    """Return the actual odd-run exit and its exact remaining length."""
    if n == 1 or n % 2 == 0:
        return n, 0
    clock = model.valuation(n + 1)
    return 3**clock * ((n + 1) >> clock) - 1, clock


@lru_cache(maxsize=2500)
def histogram(n: int, width: int) -> tuple[tuple[int, ...], ...]:
    """Count complete binary windows of the actual ternary truncations."""
    rows = [[0] * (2**width) for _ in range(n.bit_length() + 1)]
    while n:
        word = bin(n)[2:]
        for h in range(1, len(word) - width + 2):
            rows[h][int(word[h - 1 : h - 1 + width], 2)] += 1
        n //= 3
    return tuple(map(tuple, rows))


@lru_cache(maxsize=2500)
def moments(n: int) -> dict:
    """Evaluate all width-one/two additive pair moments with q guards."""
    if n == 1:
        return {}
    f = observations(n)[0]
    result = {('H',): n.bit_length(), ('f', *f): 1}
    for width in (1, 2):
        rows = histogram(n, width)
        for s, t in combinations_with_replacement(range(2**width), 2):
            for power in (0, 1):
                value = sum(
                    h**power
                    * (row[s] * row[t] if s != t else row[s] * (row[s] - 1) // 2)
                    for h, row in enumerate(rows)
                    if h >= 2
                )
                result['pair', width, s, t, power] = value
                result['qpair', f[0], width, s, t, power] = value
    return result


@lru_cache(maxsize=30000)
def peak(n: int, vector: tuple[int, ...], power: int) -> int:
    """Evaluate a single complete-window height maximum."""
    return max(
        (
            h**power * sum(v * count for v, count in zip(vector, row)) ** 2
            for h, row in enumerate(histogram(n, 2))
            if h >= 2
        ),
        default=0,
    )


def peak_features(n: int, filters: list) -> dict:
    """Evaluate all peaks, moments and matched-local indicators in a cone."""
    result = moments(n).copy()
    if n != 1:
        q = observations(n)[0][0]
        for index, vector in enumerate(filters):
            for power in (0, 1):
                value = peak(n, tuple(vector), power)
                result['peak', index, power] = value
                result['qpeak', q, index, power] = value
    return result


def accumulate(total: dict, weight: Fraction, source: dict, target: dict) -> None:
    """Add an exact weighted feature difference without dropping zero columns."""
    for key in source.keys() | target.keys():
        total[key] = total.get(key, 0) + weight * (
            source.get(key, 0) - target.get(key, 0)
        )


def check_transport(n: int, width: int) -> None:
    """Recompute every coordinate of the native insertion/deletion identity."""
    m = step(n)
    source, target = histogram(n, width), histogram(m, width)
    changes: Counter[tuple] = Counter()
    x = n
    while x:
        word = bin(x)[2:]
        h = len(word) - width + 1
        if h >= 1:
            changes[h, int(word[-width:], 2)] += 1
        x //= 3
    if n % 2:
        word = bin(m)[2:]
        for h in range(1, len(word) - width + 2):
            changes[h, int(word[h - 1 : h - 1 + width], 2)] -= 1
    for h in range(1, max(len(source), len(target))):
        for pattern in range(2**width):
            left = source[h][pattern] if h < len(source) else 0
            right = target[h][pattern] if h < len(target) else 0
            require(
                left - right == changes[h, pattern], 'literal complete-window transport'
            )
