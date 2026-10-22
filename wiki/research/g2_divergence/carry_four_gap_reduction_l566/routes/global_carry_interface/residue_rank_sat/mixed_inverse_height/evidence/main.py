"""Exact positive mixed-block and valuation-preserving controls.

Run from the repository root with uv run --no-sync python <this path>.
Check every inverse block at B=1,...,5 and capped endpoints 1,...,128;
three declared polynomial-valuation constructions at six consecutive
bitlengths each; the prime-139 permutation return, a fixed-point-root
avoidance, and four convergent renewal constructions. Check the rational
height bound at B=2,...,5 and starts 1,...,512 for at most twelve blocks
and three nonmaximal blocks, stopping at one or the first cap exit.
These bounded prefixes assert no whole-orbit outcome. Renewal controls
replay their finite prefix and verify a power-of-two endpoint, without
traversing its possibly long halving tail. Integers and Fractions only;
standard library and tools, no solver and no output files. Full and quick
scopes coincide; expected runtime a few seconds. The parameterized proof,
not this grid, carries the rank-class obstruction. No SAT exclusion.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from fractions import Fraction as Q
from math import lcm
from pathlib import Path

from tools import Checker, evidence_parser


def vp(value: int | Q, prime: int) -> int:
    """Finite valuation, refusing zero where a stable neighborhood is needed."""
    value = Q(value)
    if not value:
        raise ValueError('zero polynomial value has no finite neighborhood bound')
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def polynomial(coefficients: list[int], value: int | Q) -> Q:
    """Evaluate coefficients given in increasing degree order."""
    result = Q(0)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def depth(x: int) -> int:
    """Read the actual odd-run depth, with the singular point refused."""
    return vp(x + 1, 2)


def shortcut(x: int) -> int:
    """Apply the shortcut map according to the integer's own parity."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def replay(start: int, word: str, bound: int = 2) -> int:
    """Replay actual parities, positivity and every guard, including the endpoint."""
    x = start
    for symbol in word:
        if symbol not in '01' or x <= 0 or x % 2 != int(symbol) or depth(x) > bound:
            raise ValueError('invalid positive guarded word')
        x = shortcut(x)
    if x <= 0 or depth(x) > bound:
        raise ValueError('invalid positive guarded endpoint')
    return x


def affine(word: str) -> tuple[int, int, int]:
    """Compute (A*x+C)/D from the individual shortcut branches."""
    a, c, d = 1, 0, 1
    for symbol in word:
        if symbol == '1':
            a, c = 3 * a, 3 * c + d
        elif symbol != '0':
            raise ValueError('not a binary word')
        d *= 2
    return a, c, d


def factors(value: int) -> set[int]:
    """Factor the small exact moduli specified by the retained controls."""
    result = set()
    prime = 2
    while prime * prime <= value:
        if value % prime == 0:
            result.add(prime)
            while value % prime == 0:
                value //= prime
        prime += 1
    if value > 1:
        result.add(value)
    return result


def residue(value: Q, modulus: int) -> int:
    """Reduce a rational whose denominator is a unit at this modulus."""
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def crt(rows: list[tuple[int, int]]) -> tuple[int, int]:
    """Pairwise coprime congruences, with the full integer returned."""
    value, period = 0, 1
    for target, modulus in rows:
        value += period * ((target - value) * pow(period, -1, modulus) % modulus)
        period *= modulus
        value %= period
    if any(value % modulus != target % modulus for target, modulus in rows):
        raise ValueError('CRT reconstruction')
    return value, period


def affine_order(a: int, c: int, modulus: int) -> int:
    """Exact order in the finite affine permutation group, not a state-cap verdict."""
    linear, shift = 1, 0
    # The group has modulus*phi(modulus) <= modulus**2 elements.
    for count in range(1, modulus**2 + 1):
        linear, shift = a * linear % modulus, (a * shift + c) % modulus
        if (linear, shift) == (1, 0):
            return count
    raise ValueError('finite affine permutation order was not found')


def construction(case: dict) -> dict:
    """Construct one simultaneous integral lift from the declared local data."""
    observations = case['observations']
    r = 3
    while True:
        word = '110' * r + '10'
        a, c, d = affine(word)
        fixed = Q(-c, a - d)
        if all(
            polynomial(coefficients, fixed) for _prime, coefficients in observations
        ):
            break
        r += 1
    primes = factors(case['modulus']) | {p for p, _ in observations} | {2, 3}
    selected = 1
    while any(
        not polynomial(coefficients, selected) for _p, coefficients in observations
    ):
        selected += 1
    widths = {}
    orders = {}
    power = 1
    for prime in sorted(primes):
        point = fixed if prime in (2, 3) else selected
        values = [
            vp(polynomial(coefficients, point), prime)
            for p, coefficients in observations
            if p == prime
        ]
        widths[prime] = max(
            [
                3 if prime == 2 else 1,
                vp(case['modulus'], prime),
                *(value + 1 for value in values),
            ]
        )
        if prime not in (2, 3):
            modulus = prime ** widths[prime]
            orders[prime] = affine_order(
                a * pow(d, -1, modulus) % modulus,
                c * pow(d, -1, modulus) % modulus,
                modulus,
            )
            power = lcm(power, orders[prime])
    rows = []
    for prime in sorted(primes):
        exponent = widths[prime] + (len(word) * power if prime == 2 else 0)
        modulus = prime**exponent
        target = residue(fixed, modulus) if prime in (2, 3) else selected % modulus
        rows.append((target, modulus))
    start, period = crt(rows)
    return {
        'r': r,
        'word': word,
        'a': a,
        'c': c,
        'd': d,
        'fixed': fixed,
        'power': power,
        'start': start,
        'period': period,
        'widths': widths,
        'orders': orders,
        'selected': selected,
    }


def datum(n: int, case: dict) -> tuple:
    """Read the full residue and valuation tuple from an actual integer."""
    return (
        n % case['modulus'],
        tuple(
            vp(polynomial(coefficients, n), prime)
            for prime, coefficients in case['observations']
        ),
    )


def length_samples(model: dict, count: int) -> list[tuple[int, int, int]]:
    """Select literal progression members in strict dyadic crossing intervals."""
    ratio = Q(model['a'], model['d']) ** model['power']
    gain = 0
    while 2**gain < ratio:
        gain += 1
    if gain < 1 or ratio == 2**gain:
        raise ValueError('strict dyadic gain interval')
    cut = Q(2**gain, 1) / ratio
    low, high = (2 * cut + 2) / 3, (cut + 4) / 3
    samples = []
    for length in range(
        model['period'].bit_length() + 16, model['period'].bit_length() + 16 + count
    ):
        scale = 2 ** (length - 1)
        floor = (low * scale).numerator // (low * scale).denominator + 1
        offset = -((model['start'] - floor) // model['period'])
        n = model['start'] + offset * model['period']
        if not low * scale < n < high * scale:
            raise ValueError('progression misses the declared strict interval')
        y = replay(n, model['word'] * model['power'])
        samples.append((n, y, gain))
        if (n.bit_length(), y.bit_length()) != (length, length + gain):
            raise ValueError('canonical bitlength increment')
    return samples


def two_log(unit: int, exponent: int) -> int:
    """Digit lifting for the primitive root two modulo 3**exponent."""
    if unit % 3 == 0:
        raise ValueError('unit required')
    power, order, modulus = (0 if unit % 3 == 1 else 1), 2, 3
    for _ in range(1, exponent):
        choices = [
            power + digit * order
            for digit in range(3)
            if pow(2, power + digit * order, 3 * modulus) == unit % (3 * modulus)
        ]
        if len(choices) != 1:
            raise ValueError('primitive-root lifting')
        power, order, modulus = choices[0], 3 * order, 3 * modulus
    return power


def rejected(function: Callable[..., object], *arguments: object) -> bool:
    """Check that a deliberately invalid mathematical input is refused."""
    try:
        function(*arguments)
    except ValueError:
        return True
    return False


def main() -> int:
    """Run all declared exact controls and propagate every failed obligation."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    data = json.loads((Path(__file__).parent / 'assets/controls.json').read_text())
    check.check(
        'declared inverse and height domains are complete',
        data['inverse_bounds'] == [1, 2, 3, 4, 5]
        and data['inverse_endpoint_max'] == 128
        and data['height_bounds'] == [2, 3, 4, 5]
        and data['height_start_max'] == 512
        and data['height_blocks_max'] == 12
        and data['height_nonmax_max'] == 3,
    )
    inverse_ok = True
    for bound in data['inverse_bounds']:
        for y in range(1, data['inverse_endpoint_max'] + 1):
            if depth(y) > bound:
                continue
            for j in range(bound + 1):
                numerator = 2 ** (j + 1) * y - (3**j - 2**j)
                x, rem = divmod(numerator, 3**j)
                if rem or x <= 0:
                    continue
                inverse_ok &= depth(x) == j and replay(x, '1' * j + '0', bound) == y
    check.check(
        'inverse divisibility gives every actual parity and endpoint guard', inverse_ok
    )

    cases = data['valuation_cases']
    check.check(
        'three valuation controls and six lengths each are retained',
        [case['name'] for case in cases]
        == [
            'several_primes',
            'fixed_point_root_is_avoided',
            'pole_prime_uses_permutation',
        ]
        and data['lengths_per_case'] == 6,
    )
    models = []
    for case in cases:
        model = construction(case)
        samples = length_samples(model, data['lengths_per_case'])
        expected = datum(samples[0][0], case)
        correct = model['r'] == case['r'] and model['power'] == case['return_power']
        for n, y, gain in samples:
            correct &= datum(n, case) == datum(y, case) == expected
            correct &= y > n and y.bit_length() == n.bit_length() + gain
            correct &= (n - model['start']) % model['period'] == 0
        models.append((model, samples))
        check.check(
            f'{case["name"]}: six actual capped lifts preserve all declared data',
            correct,
        )
    rooted = Q(-3767, 139)
    check.check(
        'a polynomial vanishing at the first fixed point forces a different block',
        polynomial([3767, 139], rooted) == 0
        and models[1][0]['r'] == 4
        and polynomial([3767, 139], models[1][0]['fixed']) != 0,
    )
    pole, samples = models[2]
    n = samples[0][0]
    shorter = replay(n, pole['word'] * (pole['power'] - 1))
    check.check(
        'omitting one prime-139 return breaks the retained endpoint residue',
        pole['fixed'].denominator % 139 == 0
        and pole['orders'][139] == 139
        and shorter % 139 != n % 139,
    )
    check.check(
        'changing the canonical low input bit breaks the actual word',
        rejected(replay, samples[0][0] + 1, pole['word']),
    )

    modulus = 2**12 * 3**2
    u = -3 * pow(139, -1, modulus) % modulus
    x = 1024 * u - 5
    y = replay(x, '11011011010')
    check.check(
        'the explicit two-valuation witness strictly increases real height',
        u > 0
        and y == (2187 * u - 7) // 2
        and y > x
        and (139 * u + 3) % modulus == 0
        and (vp(x + 5, 2), vp(x + 5, 3)) == (10, 1)
        and (vp(y + 5, 2), vp(y + 5, 3)) == (10, 1)
        and x % (modulus // 2) == y % (modulus // 2),
    )

    renewal_ok = data['renewal_repetitions'] == [1, 2, 3, 4]
    for r in data['renewal_repetitions']:
        exponent = two_log(-5, 2 * r + 1)
        v = (2**exponent + 5) // 3 ** (2 * r + 1)
        start = 4 * 8**r * v - 7
        y = replay(start, '10' + '110' * r)
        renewal_ok &= v > 0 and y == 2**exponent and depth(start) == 1
        renewal_ok &= vp(shortcut(shortcut(start)) + 5, 2) >= 3 * r
        if r >= 3:
            renewal_ok &= y > start
    check.check(
        'four exact replenishments have positive words and power-of-two endpoints',
        renewal_ok,
    )

    height_ok = True
    for bound in data['height_bounds']:
        a, d = 3**bound - 2**bound, 3**bound - 2 ** (bound + 1)
        c = max(Q(1), Q(3, 2) ** (bound - 1) - Q(1, 2))
        for start in range(1, data['height_start_max'] + 1):
            x, nonmax = start, 0
            for _ in range(data['height_blocks_max']):
                if x == 1 or depth(x) > bound:
                    break
                j = depth(x)
                if j < bound:
                    if nonmax == data['height_nonmax_max']:
                        break
                    nonmax += 1
                y = x
                for symbol in '1' * j + '0':
                    height_ok &= y % 2 == int(symbol) and depth(y) <= bound
                    y = shortcut(y)
                ceiling = c ** (2 ** (nonmax + 1) - 2) * (d * start + a) ** (
                    2 ** (nonmax + 1)
                )
                height_ok &= d * y + a <= ceiling
                x = y
    check.check(
        'the stated rational height ceiling holds on all declared finite prefixes',
        height_ok,
    )
    check.check(
        'negative fixed-point data never count as a positive rewrite start',
        all(model['fixed'] < 0 for model, _ in models)
        and rejected(replay, -5, '110')
        and [depth(-x) for x in (5, 7, 10)] == [2, 1, 0]
        and [depth(x) for x in (5, 7, 10)] == [1, 3, 0],
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
