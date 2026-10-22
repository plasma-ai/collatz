"""Literal three-block forcing, sampling boundaries and full primitive costs."""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd
from typing import Any

from .mixed_runs import completed_profile, convolution, integer
from .panels import (
    depth,
    evaluated_reciprocal,
    panel,
    reciprocal,
    require,
    valuation,
    zero_coefficients,
)
from .return_phases import full_content, matrix_value, original_matrix


def coefficient(polynomial: list[int], index: int) -> int:
    """Read a coefficient with exact zero padding."""
    return polynomial[index] if 0 <= index < len(polynomial) else 0


def forcing(
    products: list[list[int]],
    starts: list[int],
    indices: list[int],
    previous_depth: int,
    first_depth: int,
    first_index: int,
    rank: int,
) -> list[int]:
    """Subtract the preceding column before forming the new Toeplitz block."""
    terms = list(zip(products, starts, indices, strict=True))
    require(rank >= 1 and first_depth > previous_depth, 'new block domain')
    for _, start, index in terms:
        require(
            previous_depth - start + 1 + index >= first_index,
            'nonnegative integer forcing exponents',
        )
    head = -sum(
        coefficient(poly, m)
        * 2 ** (index + m - first_index)
        * 3 ** (first_depth - start - m)
        for poly, start, index in terms
        for m in range(previous_depth - start + 1, first_depth - start + 1)
    )
    return [head] + [
        -sum(
            2 ** (first_depth - start + index - first_index)
            * coefficient(poly, first_depth - start + offset)
            for poly, start, index in terms
        )
        for offset in range(1, rank)
    ]


@dataclass
class Completion:
    """One actual natural trajectory with its full-future pd certificate."""

    states: list[int]
    depths: tuple[int, int, int]
    starts: tuple[int, int, int]
    bridges: tuple[list[int], list[int]]
    scores: list[int]
    maxima: list[int]
    padding: int


def completion(entry: dict[str, Any]) -> Completion:
    """Rebuild all branches and selected pd positions, never infer an H1 orbit."""
    d, e, f = entry['depths']
    first, second = ([int(bit) for bit in word] for word in entry['bridges'])
    require(
        first and second and first[0] == first[-1] == second[0] == second[-1] == 0,
        'literal bridge boundaries',
    )
    start2, start3 = d + len(first), d + len(first) + e + len(second)
    extra = entry.get('extra_zeros', 0)
    require(extra >= 0, 'nonnegative extra zero padding')
    word = [1] * d + first + [1] * e + second + [1] * f + [0] * extra
    selected = sorted(
        {
            start + offset
            for case in entry['cases']
            for start, rank in zip((0, start2, start3), case['ranks'], strict=True)
            for offset in range(rank)
        }
    )
    require(bool(selected), 'nonempty coupled coverage')
    states = completed_profile(word, int(entry['seed_binary'], 2), selected)
    scores = [
        3 * depth(state) - 2 * time
        for time, state in enumerate(states[: len(word) + 1])
    ]
    maxima = scores[:]
    for i in range(len(maxima) - 2, -1, -1):
        maxima[i] = max(maxima[i], maxima[i + 1])
    return Completion(
        states,
        (d, e, f),
        (0, start2, start3),
        (first, second),
        scores,
        maxima,
        3 * sum(word) + extra,
    )


@dataclass
class Coupled:
    """Keep the polynomial construction and independently constructed matrix."""

    value: int
    primitive: int
    odd_content: int
    full_content: int
    first_reciprocal: list[int]
    middle_inverse: list[int]
    last_forcing: list[int]
    last_inverse: list[int]
    cores: tuple[int, int, int]
    crossing: int
    first_depth: int


def construct(source: Completion, case: dict[str, Any]) -> Coupled:
    """Compare the restored polynomial weights with the original determinant."""
    states = source.states
    d, e, f = source.depths
    _, start2, start3 = source.starts
    bridge1, bridge2 = source.bridges
    p, q, r = case['ranks']
    a, b, c = d - p + 1, e - q + 1, f - r + 1
    require(a >= 1 and b > d and c > e, 'disjoint coupled depth intervals')
    cores = tuple(
        (states[start] + 1) // 2**length
        for start, length in zip(source.starts, source.depths, strict=True)
    )
    u, v, w = cores
    h1 = zero_coefficients(states[d], len(bridge1))
    h2 = zero_coefficients(states[start2 + e], len(bridge2))
    first = reciprocal((h1 + [0] * p)[:p])
    old_product = convolution(first, h1)
    middle_forcing = forcing([old_product], [a], [0], d, b, p, q)
    middle_reciprocal = reciprocal(zero_coefficients(states[start2 + e], q))
    middle = convolution(middle_forcing, middle_reciprocal)[:q]
    shift = len(bridge1) + e
    coupling = [0] * shift + [3 ** (len(bridge1) - sum(bridge1)) * x for x in h2]
    extension = [
        coefficient(h1, j) + coefficient(coupling, j)
        for j in range(max(len(h1), len(coupling)))
    ]
    old_extended = convolution(first, extension)
    middle_product = convolution(middle, h2)
    last_forcing = forcing(
        [old_extended, middle_product], [a, b], [0, p], e, c, p + q, r
    )
    last_reciprocal = reciprocal(zero_coefficients(states[start3 + f], r))
    last = convolution(last_forcing, last_reciprocal)[:r]
    numerator = (
        1
        + 3**d * u * evaluated_reciprocal(first)
        + 2**p * 3 ** (a + q - 1) * v * evaluated_reciprocal(middle)
        + 2 ** (p + q) * 3 ** (a + r - 1) * w * evaluated_reciprocal(last)
    )
    predicted = integer(numerator / 2 ** (p + q + r), 'integral coupled formula')
    chosen = (
        states[:p][::-1]
        + states[start2 : start2 + q][::-1]
        + states[start3 : start3 + r][::-1]
    )
    depths, matrix = original_matrix(chosen)
    actual = matrix_value(depths, matrix)
    require(predicted == actual, 'coupled forcing versus original matrix')
    if p + q + r <= 14:
        independent = panel(chosen)
        require(actual == independent.value, 'coupled Bareiss cross-check')
        require(
            independent.inverse == first + middle + last,
            'all coupled integer inverse coordinates',
        )
    primitive, odd, content = full_content(matrix, actual)
    require(
        valuation(actual, 2) == case['binary_content'],
        'retained coupled binary content',
    )
    require(odd == case['odd_content'], 'retained coupled odd content')
    require((actual > 0) == (case['sign'] == 1), 'retained coupled sign')
    modulus = 3**a
    residue = pow(2 ** (p + q + r) * content, -1, modulus)
    require(primitive % modulus == residue, 'full-content transported residue')
    require(
        abs(primitive) >= min(residue, modulus - residue),
        'same primitive lower threshold',
    )
    require(all(x % 3 == 0 for x in middle + last), 'noninitial inverse lattice')
    return Coupled(
        actual,
        primitive,
        odd,
        content,
        first,
        middle,
        last_forcing,
        last,
        cores,
        f - a - shift,
        a,
    )


def forcing_checks(data: dict[str, Any]) -> None:
    """Test both incomplete convolutions and a nonconstant first reciprocal."""
    entries = data['general']
    require(
        [(x['depths'], x['cases'][0]['ranks']) for x in entries]
        == [([20, 28, f], [4, 4, 4]) for f in (57, 58, 60)]
        + [([40, 62, f], [4, 4, 4]) for f in (106, 109)]
        + [([200, 320, 520], [8, 2, 2])],
        'coupled general coverage',
    )
    for entry in entries:
        require(len(entry['cases']) == 1, 'one declared general case')
        result = construct(completion(entry), entry['cases'][0])
        require(
            result.last_forcing == entry['last_forcing'],
            'retained literal third forcing',
        )
        if entry['depths'][0] == 20:
            require(result.middle_inverse == [0, 0, 0, -48], 'incomplete first forcing')
        if entry['depths'][0] == 40:
            require(
                result.first_reciprocal == [1, 0, 0, -3], 'nonconstant first inverse'
            )
        if entry['depths'][0] == 200:
            _, v, w = result.cores
            require(
                result.value == 2**309 * (v + 15 * 3**200 * w),
                'coupling before block retains accumulated constant forcing',
            )


def first_coupling_checks(data: dict[str, Any]) -> None:
    """Test canonical long pd ranks and the nontrivial odd-content control."""
    entries = data['first_coupling']
    require(
        [x['extra_zeros'] for x in entries] == [0, 5], 'odd-content control coverage'
    )
    for entry in entries:
        require(entry['depths'] == [500, 800, 1282], 'first-coupling depths')
        require(entry['bridges'] == ['0', '0000'], 'first-coupling literal bridges')
        require(
            [case['ranks'] for case in entry['cases']]
            == (
                [[20, 32, 52], [21, 32, 52]]
                if not entry['extra_zeros']
                else [[20, 2, 2]]
            ),
            'canonical and odd-content rank coverage',
        )
        source = completion(entry)
        for start, length, count in zip(
            source.starts, source.depths, (21, 33, 1282), strict=True
        ):
            flags = [
                source.scores[t] == source.maxima[t]
                for t in range(start, start + length)
            ]
            require(
                flags == [True] * count + [False] * (length - count),
                'full pd-prefix count',
            )
            require(25 * count > length, 'qualifying long pd block')
        for case in entry['cases']:
            result = construct(source, case)
            _, v, w = result.cores
            content = gcd(v, w)
            require(
                content in (1, 5) and result.odd_content == content,
                'full odd content formula',
            )
            require(result.crossing in (0, 1), 'first coupling range')
            require(
                result.primitive == (v - 3**482 * w) // (16 * content),
                'first coupling full primitive signed value',
            )
            require(
                abs(result.primitive) > 3**500, 'first coupling exceeds whole modulus'
            )
            require(
                3**1282 * w - 1 > 0 and (3**1282 * w - 1) % 2**source.padding == 0,
                'actual final zero padding',
            )


def crossing_checks(data: dict[str, Any]) -> None:
    """Check a sign-changing rank sweep without an intermediate-value inference."""
    entry = data['rank_crossing']
    require(
        entry['depths'] == [100, 160, 260] and entry['bridges'] == ['0', '0'],
        'rank-crossing word',
    )
    require(
        [x['ranks'] for x in entry['cases']] == [[p, 4, 4] for p in (1, 2, 3, 4, 5)],
        'rank-crossing phase coverage',
    )
    source = completion(entry)
    for case in entry['cases']:
        result = construct(source, case)
        _, v, w = result.cores
        p = case['ranks'][0]
        if p == 1:
            require(
                result.odd_content == v and result.primitive == 1,
                'uncoupled full saturation',
            )
        else:
            expected = (v - 3**100 * w) // 2 if p == 2 else (v + 3**100 * w) // 2**261
            require(
                result.odd_content == 1 and result.primitive == expected,
                'rank-crossing full primitive phase',
            )
            require(
                abs(result.primitive) > 3**100, 'both signs exceed the full modulus'
            )
