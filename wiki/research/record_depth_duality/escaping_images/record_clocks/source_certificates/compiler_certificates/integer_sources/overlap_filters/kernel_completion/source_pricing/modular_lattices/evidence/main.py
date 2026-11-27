"""Check binary modular obstructions and unchanged-source charges.

Run from the repository root with uv run --no-sync python <this-file>.
Integer/rational arithmetic checks the retained degree-12 register, its
strict dual and signed filter, weighted Boolean lifts, dilation identities,
and ordinary-source charges. Python-flint is used only for the small
full-digit controls. Expected runtime is under one minute, one thread,
within 4 GiB. --quick retains all checks. The parameterized conclusions
come from the accompanying proofs, not a finite minimum census.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path
from typing import TypedDict

from flint import ctx, fmpz_mat
from util.native import (
    check_guard_exposure,
    check_native_graph_controls,
    check_periodic_price,
    check_reduction_horizon,
    check_state_consumers,
)

from tools import Checker, evidence_parser

ASSET = Path(__file__).resolve().parent / 'assets' / 'register_certificate.json'


class RegisterCertificate(TypedDict):
    """Exact finite dual and signed filter for the declared register phase."""

    d: int
    taps: list[int]
    p: int
    s: int
    m: int
    n: int
    word: str
    dual: list[int]
    signed_filter: list[int]
    second_filter: list[int]


def need(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under Python optimization."""
    if not condition:
        raise ValueError(message)


def register(d: int, taps: list[int]) -> list[int]:
    """Build and check the complete nonzero-state register cycle."""
    state = 1
    seen = set()
    word = []
    while state not in seen:
        seen.add(state)
        word.append(state & 1)
        bit = sum((state >> i) & 1 for i in taps) % 2
        state = (state >> 1) | (bit << (d - 1))
    need(state == 1 and len(seen) == 2**d - 1, 'maximal nonzero-state cycle')
    return word


def correlations(word: list[int]) -> None:
    """Check every cyclic binary autocorrelation by exact bit operations."""
    p = len(word)
    mask = sum(x << i for i, x in enumerate(word))
    limit = (1 << p) - 1
    for a in range(p):
        shifted = ((mask >> a) | (mask << (p - a))) & limit
        value = (mask & shifted).bit_count()
        need(
            value == ((p + 1) // 2 if a == 0 else (p + 1) // 4),
            'binary cyclic autocorrelation',
        )


def weighted_lift(d: int, taps: list[int], h: int) -> None:
    """Check the weighted Boolean matrix on every nonzero state."""
    k = min(3 * h, d)
    modulus = 8**h
    basis = [
        sum(1 << i for i in inds)
        for size in range(1, k + 1)
        for inds in itertools.combinations(range(d), size)
    ]
    index = {mask: i for i, mask in enumerate(basis)}
    rows = []
    for mask in basis:
        poly = {0: 2 ** (mask.bit_count() - 1)}
        for i in range(d):
            if not mask >> i & 1:
                continue
            support = [i + 1] if i < d - 1 else taps
            factor = {
                sum(1 << j for j in inds): (-2) ** (size - 1)
                for size in range(1, len(support) + 1)
                for inds in itertools.combinations(support, size)
            }
            product = {}
            for a, u in poly.items():
                for b, v in factor.items():
                    product[a | b] = product.get(a | b, 0) + u * v
            poly = product
        row = {}
        for mask, coefficient in poly.items():
            if mask.bit_count() > k:
                need(coefficient % modulus == 0, 'discarded high-degree term')
            else:
                weight = 2 ** (mask.bit_count() - 1)
                need(coefficient % weight == 0, 'integral weighted coordinates')
                row[index[mask]] = coefficient // weight
        rows.append(row)
    for state in range(1, 2**d):
        nxt = (state >> 1) | ((sum((state >> i) & 1 for i in taps) % 2) << (d - 1))
        before = [2 ** (u.bit_count() - 1) if state & u == u else 0 for u in basis]
        after = [2 ** (u.bit_count() - 1) if nxt & u == u else 0 for u in basis]
        need(
            all(
                (sum(a * before[j] for j, a in row.items()) - target) % modulus == 0
                for row, target in zip(rows, after)
            ),
            'weighted matrix action',
        )
    correlations(register(d, taps))


def pair(c: list[int], word: list[int], t: int) -> int:
    """Evaluate a filter on a digit-difference window."""
    return sum(a * (word[t + j + 1] - word[t + j]) for j, a in enumerate(c))


def affine(c: list[int], word: list[int]) -> tuple[int, int]:
    """Return A,B with 8^n c(E)f_0 = A g_0+B, n=len(c)."""
    a = b = p = 0
    pow8 = pow9 = 1
    for coefficient, digit in zip(c, word):
        a = 8 * a + coefficient * pow9
        b = 8 * b + coefficient * (p + digit * pow8)
        p = 9 * p + digit * pow8
        pow8 *= 8
        pow9 *= 9
    return a, b


def original(word: list[int]) -> list[int]:
    """Keep the least positive cylinder root and check every native guard."""
    p = 0
    modulus = 1
    for digit in word:
        p = 9 * p + digit * modulus
        modulus *= 8
    root = (-p * pow(9 ** len(word), -1, modulus)) % modulus
    root = root or modulus
    values = [root]
    for digit in word:
        need((9 * values[-1] + digit) % 8 == 0, 'native original guard')
        values.append((9 * values[-1] + digit) // 8)
    return values


def obstruction(data: RegisterCertificate) -> None:
    """Verify the exact strict dual, modular restart and signed source floor."""
    d, taps, p, s = (data[k] for k in ('d', 'taps', 'p', 's'))
    m, n = data['m'], data['n']
    cycle = register(d, taps)
    need((d, p, s, m, n) == (12, 4095, 3480, 298, 596), 'declared parameters')
    word = [cycle[(s + j) % p] for j in range(m + n)]
    need(''.join(map(str, word)) == data['word'], 'exact original phase')
    y, c = data['dual'], data['signed_filter']
    need(len(y) == m and len(c) == n, 'certificate dimensions')
    dual = [
        sum(y[i] * (word[i + j + 1] - word[i + j]) for i in range(m)) for j in range(n)
    ]
    need((min(dual), max(dual), max(map(abs, y))) == (7, 3066, 17564), 'strict dual')
    need(all(pair(c, word, t) == 0 for t in range(m)), 'signed kernel filter')
    need((max(map(abs, c)), sum(map(abs, c))) == (42, 2519), 'signed filter height')
    period_word = [cycle[(s + j) % p] for j in range(p + n)]
    phi = [pair(c, period_word, t) for t in range(p)]
    need(all(x % 8 == 0 for x in phi), 'selected filter global mod-eight recurrence')
    need(next(t for t, value in enumerate(phi) if value) == m, 'first restart')
    a, b = affine(c, word)
    need(a > 0 and b > 0, 'negative affine root, ordinary sources excluded from zero')
    second = data['second_filter']
    need(
        len(second) == n and all(pair(second, word, t) == 0 for t in range(m)),
        'second affine-image kernel vector',
    )
    aa, bb = affine(second, word)
    need(a * bb != aa * b, 'rank-two affine image with incompatible zero roots')
    need(max(map(abs, second)) == 32, 'second filter height')
    values = original(word)
    f = [values[j + 1] - values[j] for j in range(n)]
    entrance = sum(x * z for x, z in zip(c, f))
    need(entrance >= 8**m and entrance % 8**m == 0, 'positive divisible entrance')
    need(a * values[0] + b == 8**n * entrance, 'exact signed affine numerator')
    floor = (8 ** (m + n) - b + a - 1) // a
    need(
        floor.bit_length() == 794 and values[0].bit_length() == 2682,
        'source floor witness',
    )
    need(values[0] >= floor, 'unchanged original source floor')


def dilations(data: RegisterCertificate) -> None:
    """Check dilation identities and the sufficient dominance threshold."""
    word = list(map(int, data['word']))
    m, n, y, c = (data[k] for k in ('m', 'n', 'dual', 'signed_filter'))
    # The whole matrix permutation is checked at two nontrivial dilations.
    for length in (2, 3):
        enlarged = [digit for digit in word for _ in range(length)]
        for i in range(m * length):
            a, b = divmod(i, length)
            for j in range(n * length):
                u, v = divmod(j, length)
                expected = word[a + u + 1] - word[a + u] if b + v == length - 1 else 0
                need(
                    enlarged[i + j + 1] - enlarged[i + j] == expected,
                    'dilated block-diagonal identity',
                )
        lifted = [0] * (n * length)
        lifted[::length] = c
        need(
            all(pair(lifted, enlarged, t) == 0 for t in range(m * length)),
            'same dilated kernel filter',
        )
        values = original(enlarged)
        f = [values[j + 1] - values[j] for j in range(n * length)]
        entrance = sum(x * z for x, z in zip(lifted, f))
        a, b = affine(lifted, enlarged)
        need(
            a * b > 0 and entrance % 8 ** (m * length) == 0,
            'exact signed source charge on small dilations',
        )
        need(
            a * values[0] + b == 8 ** (n * length) * entrance, 'dilated affine identity'
        )
    degree = max(i for i, value in enumerate(c) if value)
    h = sum(map(abs, c[:degree]))
    need((degree, c[degree], h) == (594, 6, 2513), 'dominance parameters')
    need(
        2 * h * 8**57 >= 6 * 9**57 and 2 * h * 8**58 < 6 * 9**58,
        'exact eventual dominance threshold',
    )
    need(8 ** (m + degree) > 9**degree, 'source floor grows with dilation')
    need(
        all(
            sum(y[i] * (word[i + j + 1] - word[i + j]) for i in range(m)) > 0
            for j in range(n)
        ),
        'dual persists on every truncated aspect ratio',
    )


def positive_charges() -> None:
    """Check positive autocorrelation filters and their boundary qualification."""
    for d, taps in ((3, [0, 1]), (7, [0, 1]), (8, [0, 2, 3, 4]), (9, [0, 4])):
        cycle = register(d, taps)
        correlations(cycle)
        p = len(cycle)
        m, n = (p - 1) // 2, p - 1
        misses = []
        for phase in range(p):
            exists = any(cycle[(phase + a - 1) % p] == 0 for a in range(m + 1, p))
            if not exists:
                misses.append(phase)
        need(
            (not misses) if d >= 7 else bool(misses),
            'run-length hypothesis and boundary control',
        )
        for phase in (0, p - 1):
            e = [cycle[(phase + j) % p] for j in range(m + n)]
            a = next(a for a in range(m + 1, p) if cycle[(phase + a - 1) % p] == 0)
            c = [cycle[(phase + a + j) % p] for j in range(n)]
            need(sum(c) == (p + 1) // 2 and max(c) == 1, 'height-one positive filter')
            need(
                all(pair(c, e, t) == 0 for t in range(m)),
                'autocorrelation kernel identity',
            )
            values = original(e)
            f = [values[j + 1] - values[j] for j in range(n)]
            entrance = sum(x * z for x, z in zip(c, f))
            need(entrance >= 8**m and entrance % 8**m == 0, 'exact weighted charge')
            need(values[n] - values[0] >= entrance, 'sup-norm envelope charge')
            aa, bb = affine(c, e)
            need(aa * values[0] + bb == 8**n * entrance, 'positive affine numerator')
            floor = (8 ** (m + n) - bb + aa - 1) // aa
            need(values[0] >= floor, 'same positive original floor')
            q = 9**p - 8**p
            k = sum(e[j] * 9 ** (p - 1 - j) * 8**j for j in range(p))
            coarse = Fraction(8 ** (m + n) - k, q)
            cost = Fraction(aa * coarse + bb, 8 ** (m + n))
            need(
                coarse > 0 and coarse.denominator > 1 and 0 < cost < 1,
                'period positivity alone omits ordinary integrality',
            )


def full_digit_controls() -> None:
    """Preserve actual positive roots when the digit alphabet is enlarged."""
    m, n = 8, 16
    for root in (1, 137):
        values, digits = [root], []
        for _ in range(m + n):
            digit = (-9 * values[-1]) % 8
            digits.append(digit)
            values.append((9 * values[-1] + digit) // 8)
        q = fmpz_mat(
            [[digits[i + j + 1] - digits[i + j] for j in range(n)] for i in range(m)]
        )
        h, t = q.transpose().hnf(transform=True)
        basis = [
            [int(t[i, j]) for j in range(n)]
            for i in range(n)
            if all(h[i, j] == 0 for j in range(m))
        ]
        reduced = fmpz_mat(basis).lll()
        f = [values[j + 1] - values[j] for j in range(n)]
        paid = 0
        informative = 0
        for i in range(reduced.nrows()):
            c = [int(reduced[i, j]) for j in range(n)]
            if sum(map(abs, c)) * max(f) < 8**m:
                paid += 1
                a, b = affine(c, digits)
                informative += a != 0
                need(
                    a * root + b == 0,
                    'actual positive root retained by affordable filter',
                )
                need(a * b <= 0, 'source-sign certificate does not reject control')
        need(paid > 0, 'nonvacuous full-digit controls')
        need(informative > 0, 'rank-one affine image keeps the positive control root')


def main() -> int:
    """Run every declared certificate without relying on cached outputs."""
    evidence_parser(__doc__).parse_args()
    ctx.threads = 1
    data = json.loads(ASSET.read_text())
    checker = Checker()
    cases = [
        ('degree-12 strict dual, restart and signed source', lambda: obstruction(data)),
        ('dilation identities and original-source threshold', lambda: dilations(data)),
        ('height-one autocorrelation source charges', positive_charges),
        ('full-digit positive ordinary controls', full_digit_controls),
        (
            'cheap factor stripping and norm-priced zero horizon',
            check_reduction_horizon,
        ),
        (
            'finite integer-state certificates and their limitations',
            check_state_consumers,
        ),
        ('informative coefficient and native guard exposure', check_guard_exposure),
        (
            'actual full-alphabet integer-state continuations',
            check_native_graph_controls,
        ),
        (
            'period numerator and l1-times-maximum price',
            lambda: check_periodic_price(register, original),
        ),
    ]
    for d, taps, h in (
        (7, [0, 1], 1),
        (8, [0, 2, 3, 4], 1),
        (9, [0, 4], 2),
        (12, [0, 1, 4, 6], 1),
    ):
        cases.append(
            (
                f'complete weighted Boolean lift d={d}, h={h}',
                lambda d=d, taps=taps, h=h: weighted_lift(d, taps, h),
            )
        )
    for label, operation in cases:
        try:
            operation()
        except Exception as exc:
            checker.check(label, False, str(exc))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
