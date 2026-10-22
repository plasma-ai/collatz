"""Check finite reciprocal remainders and geometric pointed-panel filters.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/\
reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/evidence/main.py

Standard library and tools only. Input: assets/controls.json. Exact integer
and Fraction checks cover 3840 finite polynomial cases; the stated bridge
parameter grid; geometric phases for gaps 2..8; six literal natural
completions, all their prescribed branches, and the whole-future score
certificate. Original orbit-defined matrix determinants are compared with
finite convolutions and adjacent-rank filters. The g=2 matrices also have
all row/column gcds and exact prime contents checked. The written arguments
establish the infinite word and all-parameter conclusions; this code asserts
no natural H1 realization, whole-H1 norm bound, or independent verification.

No files are written. Default and --quick have identical coverage. Normally
under ten seconds and well below 1 GiB. Failures remain nonzero under -O.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise, product
from math import gcd
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser

RHO = Fraction(2, 3)


def require(ok: bool, label: str) -> None:
    """Reject every failed mathematical obligation, also under optimization."""
    if not ok:
        raise ValueError(label)


def step(n: int) -> int:
    """Take one guarded shortcut Collatz step on a positive natural."""
    require(n > 0, 'positive natural state')
    return (3 * n + 1) // 2 if n % 2 else n // 2


def valuation(n: int, prime: int) -> int:
    """Return the exact prime valuation of a nonzero integer."""
    require(n != 0, 'nonzero valuation input')
    n = abs(n)
    answer = 0
    while n % prime == 0:
        n //= prime
        answer += 1
    return answer


def depth(n: int) -> int:
    """Read the literal binary depth of the positive carrier n+1."""
    return valuation(n + 1, 2)


def coefficients(word: list[int] | tuple[int, ...]) -> list[int]:
    """Build literal zero coefficients by counting preceding zero bits."""
    zeros = 0
    result = []
    for bit in word:
        require(bit in (0, 1), 'Boolean word')
        result.append(3**zeros if bit == 0 else 0)
        zeros += bit == 0
    return result


def reciprocal(values: list[int], q: int) -> list[int]:
    """Invert a formal unit series through degree q-1."""
    require(q >= 1 and values[0] == 1, 'formal unit inverse')
    answer = [1]
    for k in range(1, q):
        answer.append(
            -sum(values[j] * answer[k - j] for j in range(1, min(k + 1, len(values))))
        )
    return answer


def evaluate(values: list[int], x: Fraction = RHO) -> Fraction:
    """Evaluate a finite polynomial by exact rational Horner iteration."""
    answer = Fraction(0)
    for value in reversed(values):
        answer = answer * x + value
    return answer


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Multiply finite integer polynomials without discarding any boundary."""
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return answer


def remainder_value(
    c: int, b: int, f: Fraction, g: Fraction, error: Fraction, boundary: Fraction
) -> Fraction:
    """Recover the signed numerator with its complete finite-product boundary."""
    return c - b * g / f - b * g * error / f + b * boundary


def polynomial_checks(data: dict[str, Any]) -> None:
    """Compare the remainder identities with direct finite convolutions."""
    cases = nonzero_boundaries = 0
    for tail in product((0, 1), repeat=5):
        f = coefficients((0, *tail, 0))
        fvalue = evaluate(f)
        for middle in product((0, 1), repeat=3):
            g = coefficients((0, *middle, 0))
            g[0] = 0
            gvalue = evaluate(g)
            for q in range(1, 6):
                p = reciprocal(f, q)
                require(multiply(p, f)[:q] == [1] + [0] * (q - 1), 'formal contact')
                error = evaluate(p) * fvalue - 1
                tails = sum(
                    (
                        p[j]
                        * RHO**j
                        * sum(
                            (f[k] * RHO**k for k in range(q - j, len(f))), Fraction(0)
                        )
                        for j in range(q)
                    ),
                    Fraction(0),
                )
                require(error == tails, 'finite reciprocal remainder')
                pg = multiply(p, g)
                for horizon in (q, q + 2, q + 5):
                    low = sum(
                        (v * RHO**i for i, v in enumerate(pg) if i <= horizon),
                        Fraction(0),
                    )
                    high = sum(
                        (v * RHO**i for i, v in enumerate(pg) if i > horizon),
                        Fraction(0),
                    )
                    direct = sum(
                        (
                            p[j]
                            * RHO**j
                            * sum(
                                (
                                    g[k] * RHO**k
                                    for k in range(1, min(horizon - j + 1, len(g)))
                                ),
                                Fraction(0),
                            )
                            for j in range(q)
                        ),
                        Fraction(0),
                    )
                    require(low == direct, 'two finite convolution constructions')
                    require(
                        gvalue / fvalue * (1 + error) - high == low,
                        'full boundary identity',
                    )
                    require(
                        remainder_value(37, 243, fvalue, gvalue, error, high)
                        == 37 - 243 * low,
                        'same signed numerator with boundary',
                    )
                    nonzero_boundaries += high != 0
                    cases += 1
    require((cases, nonzero_boundaries) == (3840, 2080), 'polynomial-domain coverage')
    witness = data['boundary_witness']
    f, g, q, horizon = witness['f'], witness['g'], witness['q'], witness['horizon']
    p = reciprocal(f, q)
    pg = multiply(p, g)
    high = sum((v * RHO**i for i, v in enumerate(pg) if i > horizon), Fraction(0))
    error = evaluate(p) * evaluate(f) - 1
    value = remainder_value(37, 243, evaluate(f), evaluate(g), error, high)
    require(
        high == witness['boundary'] and value == witness['numerator'],
        'retained boundary witness',
    )
    require(value < 0 < value - 243 * high, 'omitting boundary changes sign')


def visibility_checks() -> None:
    """Check the stated finite grid of consecutive-pd bridge constraints."""
    cases = 0
    for a in range(1, 61):
        for length in range(2, 121):
            for delta in range(5):
                total = 5 * a + 2 * length - delta
                if total % 3:
                    continue
                e = total // 3
                if e <= a:
                    continue
                for k in range(1, min(length - 1, (5 * a - delta + 4) // 3) + 1):
                    require(25 * (e - a - k) >= e + 4 - 5 * delta, 'visibility margin')
                    require(
                        e - a - k >= (e + 24) // 25 - 1, 'certified active recurrence'
                    )
                    cases += 1
    require(cases == 438900, 'visibility-domain coverage')


def geometric_checks() -> None:
    """Check reciprocal phases, positive error costs and block factorization."""
    cases = 0
    for gap in range(2, 9):
        polynomial = [3**i for i in range(gap)]
        divisor = 2**gap - 1
        for q in range(1, 5 * gap + 1):
            inverse = reciprocal(polynomial, q)
            expected = [
                3**j if j % gap == 0 else -(3**j) if j % gap == 1 else 0
                for j in range(q)
            ]
            require(inverse == expected, 'geometric reciprocal coefficients')
            k, phase = divmod(q - 1, gap)
            phase += 1
            target = (
                1 + (divisor - 1) * 2 ** (k * gap)
                if phase == 1
                else 1 - 2 ** (gap * (k + 1))
            )
            require(divisor * evaluate(inverse) == target, 'geometric rank phase')
            for extra in (Fraction(0), Fraction(1, 7), Fraction(37, 5)):
                require(
                    abs(evaluate(inverse) * (divisor + extra) - 1) >= 2**q,
                    'positive real remainder lower bound',
                )
                cases += 1
        e = 25 * gap + 1
        word = []
        starts = []
        for j in range(5):
            starts.append(len(word))
            word.extend([0] * gap)
            word.extend([1] * (e + 1 + j))
        actual = coefficients(word)
        sparse = [0] * len(word)
        for j, start in enumerate(starts):
            require(
                start == j * (e + gap + 1) + j * (j - 1) // 2, 'zero-block location'
            )
            sparse[start] = 3 ** (gap * j)
        require(
            multiply(polynomial, sparse)[: len(word)] == actual,
            'literal block factorization',
        )
        ratio = 3**gap * RHO ** (e + gap + 1)
        require(0 < ratio < 1, 'whole-series geometric majorant parameter')
        partial = sum(
            (3 ** (gap * j) * RHO**start for j, start in enumerate(starts)), Fraction(0)
        )
        require(1 <= partial <= 1 / (1 - ratio), 'finite majorant specialization')
        if gap == 2:
            require(
                evaluate(polynomial, Fraction(-1, 3)) == 0,
                'exact negative real zero factor',
            )
    require(cases == 525, 'geometric-phase coverage')


def determinant(matrix: list[list[int]]) -> int:
    """Fraction-free elimination on the actual orbit-defined matrix."""
    work = [row[:] for row in matrix]
    size = len(work)
    sign, last = 1, 1
    for col in range(size - 1):
        pivot = next((i for i in range(col, size) if work[i][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            sign = -sign
        value = work[col][col]
        for row in range(col + 1, size):
            for other in range(col + 1, size):
                numerator = value * work[row][other] - work[row][col] * work[col][other]
                require(numerator % last == 0, 'exact determinant division')
                work[row][other] = numerator // last
            work[row][col] = 0
        last = value
    return sign * work[-1][-1]


def natural_matrix(states: list[int]) -> list[list[int]]:
    """Construct the original integer panel by following its natural rows."""
    depths = [depth(x) for x in states]
    require(all(a < b for a, b in pairwise(depths)), 'ordered natural panel depths')
    result = []
    for state in states:
        values = {}
        power = 1
        for time in range(depths[-1] + 1):
            if state % 2 == 0:
                power *= 3
            state = step(state)
            if time in depths:
                numerator = power * (state + 1)
                require(numerator % 3 == 0, 'integral orbit-defined matrix entry')
                values[time] = numerator // 3
        result.append([values[d] for d in depths])
    return result


def completion(initial: int, gap: int, blocks: int) -> dict[str, Any]:
    """Realize the finite word and certify pd against its entire unseen future."""
    word: list[int] = []
    starts = []
    for i in range(blocks):
        starts.append(len(word))
        word.extend([1] * (initial + i))
        if i + 1 < blocks:
            word.extend([0] * gap)
    carry = 0
    for i, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**i
    ones = sum(word)
    padding = 3 * ones
    modulus = 2 ** (len(word) + padding)
    seed = -carry * pow(3**ones, -1, modulus) % modulus
    require(0 < seed < modulus, 'positive congruence completion')
    orbit = [seed]
    for bit in word + [0] * padding:
        require(orbit[-1] % 2 == bit, 'actual branch guard')
        orbit.append(step(orbit[-1]))
    endpoint = orbit[-1]
    require(1 <= endpoint <= 3**ones, 'completion endpoint bound')
    require((endpoint + 1) ** 3 < 2 ** (2 * padding), 'whole-future score certificate')
    require(8 * 27**ones < 64**ones, 'uniform infinite-tail factor')
    scores = [3 * depth(x) - 2 * t for t, x in enumerate(orbit[: len(word) + 1])]
    maxima = [0] * len(scores)
    largest = scores[-1]
    for i in range(len(scores) - 1, -1, -1):
        largest = max(largest, scores[i])
        maxima[i] = largest
    flags = [s == m for s, m in zip(scores, maxima)]
    for i in range(blocks - 1):
        d = initial + i
        count = (2 * d + 2 * gap - 3) // 5 + 1
        start = starts[i]
        require(
            flags[start : start + d] == [True] * count + [False] * (d - count),
            'whole-future pd prefix',
        )
        require(
            not any(flags[start + d : starts[i + 1]]), 'intervening zeros are not pd'
        )
    return {
        'seed': seed,
        'orbit': orbit,
        'word': word,
        'starts': starts,
        'flags': flags,
        'ones': ones,
        'padding': padding,
    }


def filter_core(divisor: int, core: int, next_core: int) -> int:
    """Keep the two literal cores and the exact geometric-filter multiplier."""
    return divisor * core - 2 * (divisor - 1) * next_core


def natural_checks(data: dict[str, Any]) -> tuple[int, int, int]:
    """Compare actual determinants, their contents and all certified filters."""
    parameters = [
        (row['gap'], row['initial'], row['blocks']) for row in data['natural_families']
    ]
    require(
        parameters
        == [(2, 50, 3), (2, 100, 4), (2, 200, 5), (3, 75, 3), (4, 100, 4), (6, 150, 3)],
        'natural-family coverage',
    )
    pairs = ranks = filters = 0
    for gap, initial, blocks in parameters:
        built = completion(initial, gap, blocks)
        orbit, starts, flags = built['orbit'], built['starts'], built['flags']
        divisor = 2**gap - 1
        ternary = valuation(divisor, 3)
        for i in range(blocks - 2):
            old = initial + i
            count = (2 * old + 2 * gap - 3) // 5 + 1
            first = starts[i] + count - 1
            later = starts[i + 1]
            a, e = old - count + 1, old + 1
            y, z = orbit[first], orbit[later]
            u, v = (y + 1) // 2**a, (z + 1) // 2**e
            w = (orbit[starts[i + 2]] + 1) // 2 ** (e + 1)
            q0 = (e + 24) // 25
            require(
                a > ternary and q0 + gap - 2 <= e - a, 'filter rank and modulus domain'
            )
            require(3**a * u + divisor == 2 ** (e + gap) * v, 'first literal bridge')
            require(
                3**e * v + divisor == 2 ** (e + gap + 1) * w, 'second literal bridge'
            )
            delta = 3 * a + 2 * (a + gap) - 3 * e
            require(
                0 <= delta <= 4 and not any(flags[first + 1 : later]),
                'consecutive pd points',
            )
            require(
                v**3 * 32 ** (a + gap) <= u**3 * 2**delta * 27 ** (a + gap),
                'actual core contraction',
            )
            require(v > 3**a, 'paid natural carrier lower bound')
            g = [0] + [3**k for k in range(1, gap)]
            f = coefficients([x % 2 for x in orbit[later + e : later + e + q0]])
            values = []
            for q in range(1, q0 + 1):
                times = [first, *range(later + q - 1, later - 1, -1)]
                require(all(flags[t] for t in times), 'every original row is pd')
                matrix = natural_matrix([orbit[t] for t in times])
                value = determinant(matrix)
                inverse = reciprocal(f, q)
                pg = multiply(inverse, g)
                require(
                    all(x == 0 for x in pg[e - a + 1 :]),
                    'zero finite boundary in filter family',
                )
                numerator = 1 + 3**a * u - 3**e * v * evaluate(pg)
                require(
                    numerator == 2 ** (q + 1) * value,
                    'original determinant versus finite convolution',
                )
                require(
                    (2 ** (q + 1) * value - 1) % 3**a == 0 and value != 0,
                    'original residue and nonvanishing',
                )
                if gap == 2:
                    c = 3 ** (e - 1) * v
                    predicted = (-1) ** q * c + Fraction(
                        (2 ** (e + 1) - 3 ** (e - 1)) * v - 1, 2**q
                    )
                    require(value == predicted, 'two-zero signed formula')
                    require(
                        valuation(value, 2) == valuation(value, 3) == 0,
                        'original full prime content',
                    )
                    require(
                        all(gcd(*row) == 1 for row in matrix)
                        and all(gcd(*col) == 1 for col in zip(*matrix)),
                        'primitive original rows and columns',
                    )
                    require(abs(value) > 3**a, 'original norm above modulus')
                values.append(value)
                ranks += 1
            raw = filter_core(divisor, v, w)
            require(
                valuation(raw, 2) == 0 and valuation(raw, 3) == ternary,
                'filtered exact prime content',
            )
            reduced = raw // 3**ternary
            modulus = 3 ** (a - ternary)
            residue = divisor // 3**ternary * pow(2, -(e + gap), modulus) % modulus
            require(
                reduced % modulus == residue and residue != 0,
                'filtered transported modulus and residue',
            )
            require(abs(reduced) > v > modulus, 'filtered norm above entire modulus')
            for q in range(1, q0 - gap + 2):
                total = sum(values[q - 1 : q + gap - 1])
                require(total == 2 ** (e - q) * raw, 'adjacent-rank geometric filter')
                require(
                    valuation(total, 2) == e - q and valuation(total, 3) == ternary,
                    'full filtered binary and ternary content',
                )
                require(
                    total // (2 ** (e - q) * 3**ternary) == reduced,
                    'same reduced value at every rank',
                )
                filters += 1
            pairs += 1
    return pairs, ranks, filters


def main() -> int:
    """Run every declared evidence group and report failure by exit status."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
    checker = Checker()
    for label, operation in [
        (
            'finite reciprocal remainders and nonzero boundary witness',
            lambda: polynomial_checks(data),
        ),
        ('second-zero visibility in the certified parameter range', visibility_checks),
        (
            'geometric reciprocal phases, error costs and literal factorization',
            geometric_checks,
        ),
    ]:
        operation()
        checker.check(label, True)
    pairs, ranks, filters = natural_checks(data)
    require(
        [pairs, ranks, filters] == data['natural_counts'],
        'all natural pair/rank/filter coverage',
    )
    checker.check('actual natural branches and whole-future pd certificates', True)
    checker.check('original integer matrices, content and finite convolution', True)
    checker.check('geometric rank filter, exact content and transported residue', True)
    checker.check('same filtered integer exceeds its full modulus', True)
    print(f'coverage: {pairs} natural pairs, {ranks} original ranks, {filters} filters')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
