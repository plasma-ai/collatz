"""Exact finite tests for the orbit-resolvent trace construction.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/evidence/main.py

Checks the transfer identity on complete 3x+1 and 3x-1 examples and a
24-step 5x+1 segment; complete depth-one pd examples; finite portions of
the L4901/L4902 grammars; and positive integer completions of their words.
Integer and Fraction arithmetic only. Runtime is normally under 5 seconds.
The analytic and infinite assertions are proved in the accompanying pages,
not by these finite tests. No finite base-five segment is called divergent.
"""

from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser


def step(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2


def orbit(n, length, a=3, c=1):
    values = [n]
    for _ in range(length):
        values.append(step(values[-1], a, c))
    return values


def add(poly, key, coefficient):
    poly[key] = poly.get(key, 0) + coefficient
    if not poly[key]:
        del poly[key]


def transfer_difference(poly, a=3, c=1):
    result = dict(poly)
    for (time, value), coefficient in poly.items():
        add(result, (time + 1, step(value, a, c)), -coefficient)
    return result


def prefix_poly(values):
    return {(t, n): 1 for t, n in enumerate(values)}


def rational_numerator(preperiod, cycle):
    period = len(cycle)
    result = {}
    for t, n in enumerate(preperiod):
        add(result, (t, n), 1)
        add(result, (t + period, n), -1)
    for j, n in enumerate(cycle):
        add(result, (len(preperiod) + j, n), 1)
    return result


def root_transfer_monomial(n, a, c):
    """Compute the root formula after substituting u=q^2."""
    result = {}
    for power, coefficient in (
        (n, Fraction(1, 2)),
        (n, Fraction((-1) ** n, 2)),
        (a * n + c, Fraction(1, 2)),
        (a * n + c, Fraction(-((-1) ** n), 2)),
    ):
        add(result, power, coefficient)
    return result


def v2(n):
    return (n & -n).bit_length() - 1


def stage(j, family):
    if family in (1, 2):
        depth = j + 8
        deep = ([1] * depth + [0]) * family
        odd_count = family * depth + 2 * (depth + 1)
        base_length = family * (depth + 1) + 3 * (depth + 1)
        extra = (3 ** (odd_count + 1)).bit_length() - 1 - base_length - 2
    else:
        depth = 8 + isqrt(j)
        depths = [depth, depth + 1, depth + 2, depth + 3]
        if j % 2:
            depths[1], depths[2] = depths[2], depths[1]
        deep = []
        for d in depths:
            deep.extend([1] * d + [0])
        odd_count = 6 * depth + 8
        base_length = 7 * depth + 13
        maximum = (3 ** (odd_count + 1)).bit_length() - 1 - base_length - 2
        extra = maximum - ((maximum - 2) % 6)
    word = deep + [1, 1, 0] * (depth + 1) + [0] * extra
    return word, len(deep), depth, extra


def tape(family, count):
    bits, rows = [], []
    for j in range(count):
        word, cut, depth, extra = stage(j, family)
        rows.append((len(bits), len(bits) + cut, depth, extra))
        bits.extend(word)
    return bits, rows


def depths_and_envelope(bits):
    depths, envelope = [0] * len(bits), [0] * len(bits)
    run, future = 0, 0
    for t in range(len(bits) - 1, -1, -1):
        run = run + 1 if bits[t] else 0
        depths[t] = run
        future = max(3 * run, future - 2)
        envelope[t] = future
    return depths, envelope


def integer_completion(bits):
    """Compose 2^t x_t=3^O n+B, then choose a large positive lift."""
    a, b = 1, 0
    for t, bit in enumerate(bits):
        if bit:
            a, b = 3 * a, 3 * b + 2 ** t
    modulus = 2 ** len(bits)
    residue = (-b * pow(a, -1, modulus)) % modulus
    return residue + 2 ** (2 * len(bits))


def evaluate_rational(preperiod, cycle, s, u):
    result = sum((s ** t) * (u ** n) for t, n in enumerate(preperiod))
    tail = sum((s ** j) * (u ** n) for j, n in enumerate(cycle))
    return result + (s ** len(preperiod)) * tail / (1 - s ** len(cycle))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()

    examples = [
        (3, 1, 3, [3, 5, 8, 4], [2, 1]),
        (3, -1, 5, [], [5, 7, 10]),
    ]
    for a, c, seed, preperiod, cycle in examples:
        values = orbit(seed, len(preperiod) + 2 * len(cycle), a, c)
        expected = preperiod + cycle + cycle + [cycle[0]]
        check.check(f'complete orbit ({a},{c}), seed {seed}', values == expected)
        numerator = rational_numerator(preperiod, cycle)
        target = {(0, seed): 1, (len(cycle), seed): -1}
        check.check(
            f'complete rational resolvent ({a},{c})',
            transfer_difference(numerator, a, c) == target,
        )
        check.check(
            f'root selector formula ({a},{c})',
            all(root_transfer_monomial(n, a, c) == {2 * step(n, a, c): 1}
                for n in values),
        )

    values = orbit(7, 24, 5, 1)
    check.check(
        'base-five finite endpoint identity, including its terminal monomial',
        transfer_difference(prefix_poly(values[:-1]), 5, 1)
        == {(0, 7): 1, (24, values[-1]): -1},
    )
    check.check(
        'base-five root selector formula',
        all(root_transfer_monomial(n, 5, 1) == {2 * step(n, 5, 1): 1}
            for n in values),
    )
    check.check(
        'base-five depth does not equal its initial odd-run length',
        v2(7 + 1) == 3 and values[1] == 18 and values[1] % 2 == 0,
    )
    check.check(
        'twin cycle depths and pd phases',
        [v2(n + 1) for n in [5, 7, 10]] == [1, 3, 0]
        and [max(3 * v2([5, 7, 10][(i + h) % 3] + 1) - 2 * h
                 for h in range(9)) for i in range(3)] == [7, 9, 5],
    )
    print('Finite 5x+1 values (no infinite conclusion):', values)

    for j in range(1, 25):
        seed = (4 ** j - 1) // 3
        preperiod = [seed] + [2 ** (2 * j - t) for t in range(1, 2 * j)]
        cycle = [1, 2]
        actual = orbit(seed, 2 * j + 2)
        check.check(
            f'depth-one pd complete family j={j}',
            actual == preperiod + cycle + [1]
            and v2(seed + 1) == 1
            and all(v2(n + 1) <= 1 for n in actual),
        )
        check.check(
            f'complete family resolvent and forbidden depth projectors j={j}',
            transfer_difference(rational_numerator(preperiod, cycle))
            == {(0, seed): 1, (2, seed): -1}
            and all((n + 1) % (2 ** (2 + (2 * t) // 3)) != 0
                    for t, n in enumerate(actual)),
        )
        if j <= 7:
            s = Fraction(1, 3)
            boundary = evaluate_rational(preperiod, cycle, s, Fraction(-1))
            check.check(
                f'exact boundary trace j={j}',
                boundary == -Fraction(1, 2) - Fraction(9, 4) * s ** (2 * j),
            )
            if j >= 2:
                for radius in (Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)):
                    interior = evaluate_rational(preperiod, cycle, s, -radius)
                    upper = (radius ** (2 ** j) + s ** j) / (1 - s)
                    check.check(
                        f'interior escape bound j={j}, radius={radius}',
                        abs(interior) <= upper,
                    )

    for family, count in ((1, 96), (2, 96), (3, 256)):
        bits, rows = tape(family, count)
        depths, envelope = depths_and_envelope(bits)
        check.check(
            f'formal family {family}: every sampled shallow cut is pd to the horizon',
            all(depths[cut] == 2 and envelope[cut] == 6
                for _, cut, _, _ in rows[:-1]),
        )
        check.check(
            f'formal family {family}: exact half-step windows at stage starts',
            all(
                bits[start - width:start] == [0] * width
                and bits[start:start + width] == [1] * width
                for j, (start, _, depth, _) in enumerate(rows) if j > 0
                for width in [min(rows[j - 1][3], depth)]
            ),
        )
        widths = [min(rows[j - 1][3], rows[j][2]) for j in range(1, len(rows))]
        check.check(
            f'formal family {family}: nontrivial window range exercised',
            widths[-1] >= 20,
        )
        # All these tapes begin with at least eight prescribed odd steps.
        x = Fraction(3)
        mismatch = None
        for t, bit in enumerate(bits[:8]):
            if x.denominator != 1 or x.numerator % 2 != bit:
                mismatch = t
                break
            x = (3 * x + 1) / 2 if bit else x / 2
        check.check(
            f'formal family {family}: real start 3 first loses literal parity at t=2',
            mismatch == 2 and x == 8,
        )

    bits, _ = tape(3, 16)
    for length in (8, 16, 32, 64, 128, 256, 512):
        word = bits[:length]
        seed = integer_completion(word)
        values = orbit(seed, length)
        check.check(
            f'positive integer completion, length {length}',
            [n % 2 for n in values[:-1]] == word
            and min(values[:-1]) >= 2 ** length,
        )
        check.check(
            f'completion keeps the exact terminal term, length {length}',
            transfer_difference(prefix_poly(values[:-1]))
            == {(0, seed): 1, (length, values[-1]): -1},
        )

    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
