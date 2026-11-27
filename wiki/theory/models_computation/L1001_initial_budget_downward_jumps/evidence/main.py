"""Exact finite evidence for the initial-budget downward-jump theorem.

Both modes check the complete declared scope. The infinite theorem is
proved analytically on the proof page, not by these finite fixtures.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
U, V, M, A, C = 1817598, 2072698, 4194304, 4782969, 10623730
THRESHOLD = 1 << 27
WORDS = ('0111111111001101101000', '1111111111011000000011')


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation even under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def step(n: int, multiplier: int = 3, offset: int = 1) -> int:
    """Apply one literal shortcut-map step."""
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def valuation(n: int) -> int:
    """Return the exact two-adic valuation of a nonzero integer."""
    n = abs(n)
    require(n != 0, 'valuation requested at zero')
    return (n & -n).bit_length() - 1


def trace(n: int, length: int) -> tuple[int, str]:
    """Return an endpoint and its literal finite parity word."""
    bits = []
    for _ in range(length):
        bits.append(str(n % 2))
        n = step(n)
    return n, ''.join(bits)


def intercept(word: str) -> tuple[int, int]:
    """Derive the odd count and affine intercept from a parity word."""
    ones, rho = 0, 0
    for t, bit in enumerate(word):
        if bit == '1':
            ones += 1
            rho = 3 * rho + (1 << t)
    return ones, rho


def return_certificate() -> dict[str, int]:
    """Reconstruct the expanding adjacent return and positive lifts."""
    require(M == 2 ** 22 and A == 3 ** 14 and A > M, 'return multipliers')
    for n, end, word, rho in ((U, V, WORDS[0], C),
                               (U + 1, V + 1, WORDS[1], C + M - A)):
        require(trace(n, 22) == (end, word), 'literal return word or endpoint')
        require(intercept(word) == (14, rho), 'word affine intercept')
        require(A * n + rho == M * end, 'affine endpoint identity')
    lifts = (0, 1, 73, 1024, 1 << 64, 1 << 256)
    for j in lifts:
        n, end = U + M * j, V + A * j
        require(trace(n, 22) == (end, WORDS[0]), 'lifted first endpoint')
        require(trace(n + 1, 22) == (end + 1, WORDS[1]), 'lifted second endpoint')
    return {'return_words': 2, 'positive_lifts': len(lifts)}


def select(x: int) -> tuple[int, int, int]:
    """Select the first return endpoint at or above x and its predecessor."""
    j = (x - V + A - 1) // A
    return j, U + M * j, V + A * j


def selector_certificate() -> dict[str, int]:
    """Check exact coefficient bounds and integer selector fixtures."""
    require(A * U + C == M * V, 'selector intercept identity')
    require(32 * M <= 29 * A, 'selector contraction coefficient')
    require(M * 32 == THRESHOLD, 'selector threshold coefficient')
    samples = {THRESHOLD, THRESHOLD + 1}
    for exponent in (*range(27, 257), 1024, 4096):
        samples.update((1 << exponent) + delta for delta in (-1, 0, 1))
        j = 1 << exponent
        samples.update(V + A * j + delta for delta in (-1, 0, 1))
    samples = {x for x in samples if x >= THRESHOLD}
    for x in samples:
        j, n, m = select(x)
        require(j >= 0 and 0 <= m - x < A, 'integer inverse-selector range')
        require(n >= 1 and 16 * n <= 15 * x, 'integer inverse-selector descent')
    total_steps = 0
    for start in (THRESHOLD, 1 << 64, 1 << 256, 1 << 4096):
        x = start
        while x >= THRESHOLD:
            _, n, m = select(x)
            require(x <= m < x + A and 16 * n <= 15 * x, 'selector iteration')
            x = n
            total_steps += 1
        require(x >= 1, 'selector terminal positivity')
    return {'selector_fixtures': len(samples), 'selector_steps': total_steps}


def outward_families() -> dict[str, int]:
    """Check the positive outward prefixes for both offset signs."""
    configurations = 0
    for length in range(2, 257):
        for offset in (1, -1):
            x, y = ((1 << length) - 1, 1 << length) if offset == 1 else (
                1 << length, (1 << length) + 1)
            odd_x = odd_y = 0
            for t in range(length + 1):
                power = 3 ** t * (1 << (length - t))
                expected = (power - 1, 1 << (length - t)) if offset == 1 else (
                    1 << (length - t), power + 1)
                require((x, y) == expected, 'outward endpoint formula')
                require(odd_x - odd_y == offset * t, 'outward discrepancy')
                require(x != y and valuation(x - y) == 0, 'zero actual holding clock')
                require(max(x, y) > 1, 'outward pair remains active')
                configurations += 1
                if t < length:
                    odd_x += x % 2
                    odd_y += y % 2
                    x, y = step(x, 3, offset), step(y, 3, offset)
    return {'outward_configurations': configurations}


def actual_clock() -> dict[str, int]:
    """Compare direct parity waiting with the endpoint-difference valuation."""
    pairs = 0
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for first in range(1, 129):
            for second in range(1, 129):
                if first == second:
                    continue
                x, y = first, second
                length = valuation(x - y)
                for _ in range(length):
                    require(x % 2 == y % 2, 'premature parity mismatch')
                    x, y = step(x, multiplier, offset), step(y, multiplier, offset)
                require(x % 2 != y % 2, 'holding time not exact')
                pairs += 1
    for length in range(2, 257):
        start = (1 << (length + 1)) - 2
        x, y = step(start), step(start + 1)
        require(3 * x - y == -2 and valuation(x - y) == length + 1,
                'common-odd initial state')
        for t in range(length):
            require(x % 2 == y % 2 == 1 and 3 * x - y == -2,
                    'common-odd self-loop')
            x, y = step(x), step(y)
            require(valuation(x - y) == length - t, 'common-odd clock consumption')
        require(x % 2 == y % 2 == 0, 'last common even step')
        x, y = step(x), step(y)
        require(x % 2 != y % 2, 'holding block exit')
    return {'clock_pairs': pairs, 'long_holding_fixtures': 255}


def controls() -> dict[str, int]:
    """Verify the distinct-frequency control cycles and adjacent entries."""
    cycles = ((3, -1, (1,)), (3, -1, (5, 7, 10)),
              (5, 1, (1, 3, 8, 4, 2)), (5, 1, (13, 33, 83, 208, 104, 52, 26)))
    for multiplier, offset, cycle in cycles:
        for i, x in enumerate(cycle):
            require(step(x, multiplier, offset) == cycle[(i + 1) % len(cycle)],
                    'control cycle')
    x = 4
    for _ in range(2):
        x = step(x, 3, -1)
    require(x == 1, 'minus adjacent start entry')
    x = 12
    for _ in range(2):
        x = step(x, 5, 1)
    require(x == 3, 'multiplier-five adjacent start entry')
    return {'control_cycles': len(cycles), 'adjacent_entries': 2}


def main() -> int:
    """Run every declared finite obligation and retain its exact counts."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    results = {}
    for name, function in (('return', return_certificate), ('selector', selector_certificate),
                           ('outward', outward_families), ('clock', actual_clock),
                           ('controls', controls)):
        try:
            results[name] = function()
            check.check(name + ': complete exact obligations', True)
        except (ArithmeticError, ValueError) as error:
            check.check(name + ': complete exact obligations', False, str(error))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results, sort_keys=True))
    print('The infinite budget theorem is analytic; no convergence claim is inferred.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
