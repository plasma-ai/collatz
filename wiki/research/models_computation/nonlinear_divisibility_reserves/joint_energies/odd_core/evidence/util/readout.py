"""Exact odd-core profiles and finite-description reserves, without a solver."""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[8]
MODEL_PATH = (
    ROOT
    / 'wiki/theory/models_computation/L9883_local_feature_circulation/evidence/util/model.py'
)
SPEC = importlib.util.spec_from_file_location('odd_core_model', MODEL_PATH)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)
require = model.require
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
PACKET_PATH = (
    Path(__file__).resolve().parents[3] / 'evidence/assets/finite_sources.json'
)


def freeze(value):
    return tuple(freeze(v) for v in value) if isinstance(value, list) else value


def valuation(n: int) -> int:
    require(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1


def exit_odd(n: int) -> tuple[int, int]:
    require(n > 0, 'positive ordinary integer')
    if n == 1 or n % 2 == 0:
        return n, 0
    k = valuation(n + 1)
    return 3**k * ((n + 1) >> k) - 1, k


@lru_cache(maxsize=10000)
def macro(m: int) -> tuple[int, int]:
    require(m > 1 and m % 2 == 1, 'odd core above halt')
    e, k = exit_odd(m)
    a = valuation(e)
    return e >> a, k + a


@lru_cache(maxsize=10000)
def observation(m: int):
    require(m > 1 and m % 2 == 1, 'profile core above halt')
    n = 2 * m
    height = n.bit_length()
    state = model.observations(n)[0][0]
    profile = [0] * (height + 1)
    t = n
    while t:
        for h, digit in enumerate(bin(t)[2:], 1):
            profile[h] += 1 - 2 * int(digit)
        t //= 3
    energies = [
        sum(h**d * profile[h] ** 2 for h in range(2, height + 1)) for d in range(3)
    ]
    k = valuation(m + 1)
    vector = (height**2 * energies[0], height * energies[1], energies[2], height**4)
    local = (
        height,
        height**2,
        height**3,
        height**2 * k,
        height * k**2,
        k**3,
        height**2 * valuation(n + 10),
        height**2 * valuation(m - 1),
    )
    return state, height, vector, local


def raw_feature(m: int, key: tuple) -> int:
    if m == 1:
        return 0
    state, _, vector, local = observation(m)
    if key[1] is not None and key[1] != state:
        return 0
    if key[0] == 'local':
        return local[key[2]]
    if key[0] == 'mix':
        return max(0, sum(a * b for a, b in zip(key[2:], vector, strict=True)))
    t, _ = macro(m)
    image = observation(t)[2] if t > 1 else (0, 0, 0, 0)
    if key[0] == 'pair':
        i, a, b, sign = key[2:]
        return max(0, sign * (a * vector[i] - b * image[i]))
    if key[0] == 'wedge':
        i, j, sign = key[2:]
        return max(0, sign * (vector[i] * image[j] - vector[j] * image[i]))
    raise ValueError(key)


def feature(m: int, key: tuple) -> Fraction:
    if m == 1:
        return Fraction(0)
    if key[0] == 'guard':
        return feature(m, key[2]) if observation(m)[0] == key[1] else Fraction(0)
    height = (2 * m).bit_length()
    if key[0] == 'prod':
        t, _ = macro(m)
        vector = observation(m)[2] + (observation(t)[2] if t > 1 else (0, 0, 0, 0))
        value = vector[key[1]] * vector[key[2]]
    else:
        value = raw_feature(m, key)
    if key[0] in ('prod', 'wedge'):
        return Fraction(value, height**8)
    if key[0] in ('mix', 'pair'):
        return Fraction(value, height**3)
    degree = (1, 2, 3, 3, 3, 3, 3, 3)[key[2]]
    return (
        Fraction(value, height ** (degree - 2))
        if degree >= 2
        else Fraction(value * height)
    )


def candidate():
    data = json.loads((ASSETS / 'candidate.json').read_text())
    coefficients = [
        (freeze(key), Fraction(value)) for key, value in data['coefficients']
    ]
    require(data['normalization'] == 'degree_two', 'declared normalization')
    require(
        len(coefficients) == len({key for key, _ in coefficients}) == 149,
        '149 distinct terms',
    )

    @lru_cache(maxsize=10000)
    def rank(m: int) -> int:
        if m == 1:
            return 0
        value = max(
            Fraction(0),
            sum((c * feature(m, key) for key, c in coefficients), Fraction(0)),
        )
        return (2 * m).bit_length() ** 2 + (
            value.numerator + value.denominator - 1
        ) // value.denominator

    return coefficients, rank


def prototype(data):
    coefficients = [(freeze(key), int(value)) for key, value in data['coefficients']]
    require(
        all(value > 0 for _, value in coefficients) and data['scale'] > 0,
        'natural prototype',
    )

    @lru_cache(maxsize=10000)
    def rank(m: int) -> int:
        if m == 1:
            return 0
        return data['scale'] * (2 * m).bit_length() ** 2 + sum(
            c * raw_feature(m, key) for key, c in coefficients
        )

    return rank


def lift(rank, *, proving_domain=True):
    @lru_cache(maxsize=10000)
    def even(n: int) -> int:
        if n == 1:
            return 0
        if proving_domain:
            require(n % 2 == 0 and n % 3 != 0, 'even ternary unit')
        a = valuation(n)
        return a + rank(n >> a)

    def full(n: int) -> int:
        e, k = exit_odd(n)
        return even(e) + k

    return even, full


def literal_core(m: int, target: int, weight: int) -> None:
    require(m > 1 and m % 2 and m % 3, 'literal odd unit source')
    require(macro(m) == (target, weight), 'actual complete odd/even run')
    x = m
    for _ in range(weight):
        require(x > 1 and x % 3, 'intermediate positive unit and halt guards')
        x = model.step(x)
    require(x == target, 'literal core endpoint')


def expected_sources():
    packet = json.loads(PACKET_PATH.read_text())['packet']
    sources = set(packet) | {2, 14, 16, 20, 178, 514, 560, 517, 523, 644, 2**128}
    for k in (7, 15, 31, 63, 95, 127):
        for u in (1, 3, 5, 7, 17, 65):
            n = (u << (k + 1)) - 2
            if n % 3:
                sources.add(n)
    return sorted(sources), packet
