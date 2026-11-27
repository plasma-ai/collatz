"""Exact evaluation and symbolic common-parameter halving-domain reduction."""

from __future__ import annotations

import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
MODEL = HERE.parents[1] / 'L9883_local_feature_circulation/evidence/util'
sys.path.insert(0, str(MODEL))
from model import (  # noqa: E402
    CONTROL_CYCLES as CONTROL_CYCLES,
    contrast,
    observations,
    require,
    step,
    ternary as ternary,
    transition_table,
    visit,
)


def coefficients(name: str = 'reserve.json') -> list[tuple[tuple, Fraction]]:
    """Read an explicit rational coefficient list, never solver output flags."""
    result = [
        (tuple(key), Fraction(value))
        for key, value in json.loads((HERE / 'assets' / name).read_text())
    ]
    require(len({key for key, _ in result}) == len(result), 'unique coefficient keys')
    states = len(transition_table())
    for key, value in result:
        require(value > 0, 'strictly positive stored coefficient')
        kind = key[0]
        require(kind in ('c', 'sq', 'sq_global', 'f'), 'known feature family')
        if kind == 'f':
            require(
                len(key) == 6
                and 0 <= key[1] < states
                and key[2] > 0
                and all(isinstance(x, int) and x >= 0 for x in key[3:]),
                'local lookup domain',
            )
        else:
            require(
                len(key) == (3 if kind == 'sq' else 2) and 0 <= key[-1] < 3 * states,
                'count index domain',
            )
            if kind == 'sq':
                require(0 <= key[1] < states, 'terminal guard domain')
    return result


def value(coeff: list[tuple[tuple, Fraction]], n: int) -> Fraction:
    """Evaluate the globally nonnegative function, with its halt override."""
    if n == 1:
        return Fraction(0)
    feature, counts = observations(n)
    result = Fraction(0)
    for key, weight in coeff:
        if key[0] == 'f':
            result += weight * (key[1:] == feature)
        elif key[0] == 'c':
            result += weight * counts[key[1]]
        elif key[0] == 'sq_global' or (key[0] == 'sq' and key[1] == feature[0]):
            result += weight * contrast(counts, key[-1]) ** 2
    return result


def ray_counts() -> tuple:
    """Derive both affine count vectors from the actual paired zero pump."""
    table = transition_table()
    q, first = visit(0, [1, 1])
    r, second = visit(0, [2])
    seen = {}
    pairs = []
    while (q, r) not in seen:
        seen[(q, r)] = len(pairs)
        pairs.append((q, r))
        q, r = table[q][0], table[r][0]
    preperiod, period = seen[(q, r)], len(pairs) - seen[(q, r)]
    require((preperiod, period, q, r) == (37, 1, 245, 6), 'paired fixed zero pump')
    for source, target in pairs[:preperiod]:
        first[3 * source] += 1
        second[3 * target] += 1
    source_state, suffix = visit(q, [2])
    target_state, other_suffix = visit(r, [1])
    require((source_state, target_state) == (456, 18), 'terminal pair')
    return (
        source_state,
        target_state,
        first + suffix,
        second + other_suffix,
        Counter({3 * q: 1}),
        Counter({3 * r: 1}),
    )


def polynomial(
    coeff: list[tuple[tuple, Fraction]],
    state: int,
    base: Counter[int],
    slope: Counter[int],
) -> tuple[Fraction, ...]:
    """Exact coefficients of the core on C(t)=base+t*slope."""
    quadratic = linear = constant = Fraction(0)
    for key, weight in coeff:
        if key[0] == 'c':
            linear += weight * slope[key[1]]
            constant += weight * base[key[1]]
        elif key[0] == 'sq_global' or (key[0] == 'sq' and key[1] == state):
            x, y = contrast(base, key[-1]), contrast(slope, key[-1])
            quadratic += weight * y * y
            linear += 2 * weight * x * y
            constant += weight * x * x
    return quadratic, linear, constant


def point(parameter: int) -> int:
    """Source of the complete domain, for every integer parameter >=0."""
    require(parameter >= 0, 'nonnegative ray parameter')
    return 4 * 3 ** (parameter + 38) + 2


def lookup_intersections(coeff: list[tuple[tuple, Fraction]]) -> set[int]:
    """Exhaust every possible local lookup using strictly increasing heights."""
    result = set()
    for key, _ in coeff:
        if key[0] != 'f' or key[1] not in (456, 18):
            continue
        target_height = key[2]

        def height(parameter: int, state: int = key[1]) -> int:
            n = point(parameter)
            return (n if state == 456 else n // 2).bit_length()

        low, high = 0, target_height + 1
        require(height(high) > target_height, 'binary-search upper bound')
        while low < high:
            mid = (low + high) // 2
            if height(mid) < target_height:
                low = mid + 1
            else:
                high = mid
        if height(low) == target_height:
            result.add(low)
    return result


def native_block(n: int, kind: str, parameters: list[int]) -> tuple[int, int]:
    """Replay every literal parity, unit, and halt guard of a retained block."""
    j, k, h = parameters[:3]
    final = parameters[3] if len(parameters) == 4 else 0
    body = [1, 1, 0] * j if kind == 'cycle5' else [1] * j
    parities = [1] + [0] * k + body + [0] * h + [1] * final
    for parity in parities:
        require(n > 1 and n % 3 and n % 2 == parity, 'native interior guard')
        n = step(n)
    require(n > 1 and n % 3, 'native endpoint guard')
    exponent = (2 * j if kind == 'cycle5' else j) + final
    center = 5 if kind == 'cycle5' else 1
    numerator = 3**final * (2**h - center) - 2 ** (h + final)
    require(
        (2 ** (h + final) * n - numerator) % 3**exponent == 0,
        'composed periodic tail identity',
    )
    if final:
        require(
            (n + 1) % 3**final == 0 and observations(n)[0][0] == 41,
            'literal endpoint reset',
        )
    return n, len(parities)


def native_points() -> list[tuple[str, list[int], list[int]]]:
    """Return the checked actual points and clocks of all three witnesses."""
    result = []
    for recipe in json.loads((HERE / 'assets/native_recipes.json').read_text()):
        kind = recipe['kind']
        points = [int(recipe['source_hex'], 16)]
        clocks = []
        for block in recipe['blocks']:
            end, clock = native_block(points[-1], kind, block)
            points.append(end)
            clocks.append(clock)
        for n in points:
            require(observations(n)[0][2:] == (0, 1, 0), 'common valuation guard')
        if kind == 'balanced':
            require(
                len(clocks) == 24 and points[0].bit_length() == 22810,
                'balanced witness scope',
            )
            require(
                len({observations(n)[0] for n in points[1:]}) == 1,
                'balanced endpoint feature equality',
            )
        else:
            require(len(clocks) == 5, 'five forced endpoints')
            expected = (41, 27052 if kind == 'cycle5' else 13266, 0, 1, 0)
            require(
                all(observations(n)[0] == expected for n in points[1:]),
                'forced complete feature equality',
            )
        result.append((kind, points, clocks))
    require(
        {kind for kind, _, _ in result} == {'balanced', 'forced', 'cycle5'},
        'complete recipe coverage',
    )
    return result
