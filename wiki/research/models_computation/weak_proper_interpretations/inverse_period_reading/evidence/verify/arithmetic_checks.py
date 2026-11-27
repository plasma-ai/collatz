"""Independent finite arithmetic attacks on the frozen inverse-period reading.

Standard library only; run with python -I -S from the repository root.
Checks all numerator orbits for the declared denominators, reconstructs
inverse steps directly, and checks finite prefixes for both control maps.
These finite tests do not prove the asymptotic conclusions in the report.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path


def need(condition: bool | int, message: str) -> None:
    """Fail an obligation even when Python optimization is enabled."""
    if not condition:
        raise AssertionError(message)


def isolation() -> None:
    """Require no-site isolated execution without the checkout on sys.path."""
    root = Path.cwd().resolve()
    need(sys.flags.isolated and sys.flags.no_site, 'isolated no-site mode required')
    need(
        all(p and not Path(p).resolve().is_relative_to(root) for p in sys.path),
        'checkout must be absent from sys.path',
    )


def order_two(q: int) -> int:
    """Compute the order of two modulo the given odd modulus."""
    if q == 1:
        return 1
    x, h = 2 % q, 1
    while x != 1:
        x = 2 * x % q
        h += 1
        need(h <= q, 'order search failed')
    return h


def valuation(n: int, p: int) -> int:
    """Return the exponent of the specified prime in a positive integer."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def residue_period_checks() -> list[dict[str, object]]:
    """Count all unit-numerator orbits on the declared denominator grid."""
    results = []
    for p, ds in ((3, (1, 5, 7, 13, 31, 73)), (5, (1, 3, 11, 31))):
        for d in ds:
            h = order_two(d)
            b = 1 + valuation(h, p)
            for a in range(b + 1, b + 5):
                q = d * p**a
                unseen = {r for r in range(1, q) if gcd(r, q) == 1}
                expected_units = len(unseen)
                covered, cycles, max_error = 0, 0, Fraction(0)
                while unseen:
                    start = min(unseen)
                    orbit, r = [], start
                    while not orbit or r != start:
                        need(r in unseen, 'overlap before cycle closes')
                        unseen.remove(r)
                        orbit.append(r)
                        r = 2 * r % q
                    need(len(orbit) == order_two(q), 'incorrect multiplicative orbit')
                    for width in (1, 3, 6):
                        bins = [0] * (1 << width)
                        for r in orbit:
                            bins[(r << width) // q] += 1
                        error = max(
                            abs(Fraction(c, len(orbit)) - Fraction(1, 1 << width))
                            for c in bins
                        )
                        need(
                            error <= Fraction(1, p ** (a - b)),
                            'fixed-spacing discrepancy bound failed',
                        )
                        max_error = max(max_error, error)
                    covered += len(orbit)
                    cycles += 1
                need(covered == expected_units, 'not every unit numerator was covered')
                results.append(
                    {
                        'prime': p,
                        'D': d,
                        'a': a,
                        'b': b,
                        'numerators': covered,
                        'cycles': cycles,
                        'max_block_error': str(max_error),
                    }
                )
    return results


def canonical(p: str, v: str, s: str, k: int) -> int:
    """Interpret a canonical pumped binary numeral as an integer."""
    return int('1' + p + v * k + s, 2)


def maximum_run(c: Fraction) -> int | None:
    """Find the longest cyclic digit run of an odd-denominator rational."""
    q = c.denominator
    if q == 1:
        return None
    r0 = c.numerator % q
    r, bits = r0, []
    while not bits or r != r0:
        bits.append((2 * r) // q)
        r = 2 * r % q
    need(set(bits) == {0, 1}, 'non-dyadic period missing a digit')
    longest = current = 1
    for left, right in zip(bits * 2, (bits * 2)[1:]):
        current = current + 1 if left == right else 1
        longest = max(longest, current)
    return longest


def shortcut(n: int, multiplier: int, offset: int) -> int:
    """Apply one shortcut step for the specified odd affine map."""
    return n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2


def inverse_checks() -> dict[str, object]:
    """Reverse each segment exactly and compare its forward orbit and suffix."""
    families = (
        ('', '001', ''),
        ('10', '001011', '1'),
        ('0', '00001', '10'),
        ('11', '10101', '011'),
        ('', '0', '1'),
        ('', '1', ''),
    )
    segments, suffixes, odd_parts = 0, 0, set()
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for p, v, s in families:
            ell = len(v)
            n0, n1 = (canonical(p, v, s, k) for k in (0, 1))
            a = Fraction(n1 - n0, (1 << ell) - 1)
            bb = n0 - a
            recurrence = n1 - (1 << ell) * n0
            need(a > 0, 'leading coefficient not positive')
            for depth in (1, 2, 3, 4):
                modulus = multiplier ** (depth + 1)
                residues, r = [], n0 % modulus
                while not residues or r != residues[0]:
                    need(r not in residues, 'affine residue orbit not periodic')
                    residues.append(r)
                    r = ((1 << ell) * r + recurrence) % modulus
                choices = [k for k, r in enumerate(residues) if r % multiplier]
                if not choices:
                    continue
                k0 = choices[0]
                j = next(
                    j
                    for j in range((multiplier - 1) * multiplier**depth)
                    if ((multiplier - 2) * pow(2, j, modulus) * residues[k0] + offset)
                    % modulus
                    == 0
                )
                c = 2 ** (depth + j) * a / multiplier**depth
                delta = (
                    2**depth
                    * ((multiplier - 2) * 2**j * bb + offset)
                    / multiplier**depth
                    - offset
                ) / (multiplier - 2)
                need(isinstance(delta, Fraction), 'exact offset required')
                run = maximum_run(c)
                odd_parts.add(
                    c.denominator // multiplier ** valuation(c.denominator, multiplier)
                )
                reserve = (abs(delta.numerator) // delta.denominator + 3).bit_length()
                reserve += (run or 0) + 4
                h0 = (reserve + 80) // (ell * len(residues)) + 2
                for h in (h0, h0 + 1, h0 + 3):
                    k = k0 + h * len(residues)
                    n = canonical(p, v, s, k)
                    need(n == a * (1 << (ell * k)) + bb, 'pump coefficient identity')
                    y = n << j
                    x = y
                    for _ in range(depth):
                        need((2 * x - offset) % multiplier == 0, 'inverse not integral')
                        x = (2 * x - offset) // multiplier
                        need(
                            x > 1 and x % 2 and x % multiplier,
                            'inverse not positive odd unit',
                        )
                    need(
                        x == c * (1 << (ell * k)) + delta, 'inverse leading coefficient'
                    )
                    z = x
                    for _ in range(depth):
                        need(z % 2 and z % multiplier, 'wrong forward inverse segment')
                        z = shortcut(z, multiplier, offset)
                    need(z == y, 'odd segment endpoint')
                    for _ in range(j):
                        need(z % 2 == 0 and z % multiplier, 'halving segment not unit')
                        z //= 2
                    need(z == n, 'whole inverse segment endpoint')
                    if run is not None:
                        floor = c.numerator * (1 << (ell * k)) // c.denominator
                        need(
                            min(floor.bit_length(), x.bit_length()) > reserve + 32,
                            'suffix test must leave a nonempty long prefix',
                        )
                        need(
                            x >> reserve == floor >> reserve,
                            'bounded carry suffix failed',
                        )
                        suffixes += 1
                    segments += 1
    return {
        'segments': segments,
        'nonvacuous_suffixes': suffixes,
        'coprime_denominator_parts': sorted(odd_parts),
    }


def control_prefixes() -> int:
    """Check the three forward-prefix formulas and their cycle controls."""
    checks = 0
    for k in range(1, 13):
        r5 = (-pow(3, -1, 1 << k)) % (1 << k)
        h5 = (3 * r5 + 1) // (1 << k)
        need(h5 == (2 if k % 2 else 1), 'five-map prefix residue')
        for q in (8, 9, 13, 31, 64):
            cases = (
                (3, 1, (q << k) + (1 << k) - 1, 3**k * (q + 1) - 1),
                (3, -1, (q << k) + 1, 3**k * q + 1),
                (5, 1, (q << k) + r5, 5**k * q + (5**k * h5 - 1) // 3),
            )
            for mult, offset, source, target in cases:
                n = source
                for _ in range(k):
                    need(n % 2 == 1, 'control prefix is not all odd')
                    n = shortcut(n, mult, offset)
                need(n == target, 'control prefix image formula')
                checks += 1
    need([shortcut(n, 3, -1) for n in (5, 7, 10)] == [7, 10, 5], 'minus control cycle')
    need(
        [shortcut(n, 5, 1) for n in (1, 3, 8, 4, 2)] == [3, 8, 4, 2, 1],
        'five control cycle',
    )
    need(
        shortcut(shortcut(7, 5, 1), 5, 1) != 5**2 * (1 + 1) - 1,
        'all-ones three-map identity must not be copied to five-map',
    )
    return checks


def main() -> None:
    """Execute all finite arithmetic checks and print their exact results."""
    isolation()
    rows = residue_period_checks()
    print(
        json.dumps(
            {
                'inverse': inverse_checks(),
                'prefix_checks': control_prefixes(),
                'period_cases': len(rows),
                'periods': rows,
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
