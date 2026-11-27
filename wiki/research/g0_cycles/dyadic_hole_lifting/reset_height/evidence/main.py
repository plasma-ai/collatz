"""Exact reset-height controls and the complete two-run exclusion remainder.

Checks the 8191 representatives and analytic-tail integer constants for L2922;
reconstructs every phase of six L2923 controls; checks two primitive switching
controls and an ordinary quotient path. Infinite statements use the written
proofs and the stated L2921 premise, not a numerical extrapolation.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def valuation(n: int) -> int:
    """Return the finite two-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    return (n & -n).bit_length() - 1


def word_data(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compute the complete numerator, conductor and exponent total."""
    total, numerator = 0, 0
    for exponent in word:
        numerator = 3 * numerator + 2**total
        total += exponent
    return numerator, 2**total - 3 ** len(word), total


def literal_phases(
    check: Checker, word: tuple[int, ...], numerator: int, delta: int
) -> list[int]:
    """Reconstruct and check every positive odd-unit phase over the conductor."""
    phases = []
    n = numerator
    for exponent in word:
        phases.append(n)
        check.check('positive odd-unit phase', n > 0 and n % 2 == 1)
        raw = 3 * n + delta
        check.check('exact physical exponent', valuation(raw) == exponent)
        n = raw // 2**exponent
    check.check('whole literal return', n == numerator)
    return phases


def check_exclusion(check: Checker) -> dict[str, object]:
    """Verify the complete small range and the explicit tail constants."""
    X = Y = C = D = 1
    t = 0
    least = None
    at = None
    count = 0
    for r in range(1, 8192):
        X *= 8
        Y *= 9
        while X <= Y:
            t += 1
            X *= 4
            Y *= 3
            C *= 4
            D *= 3
        check.check('least positive t exists', X > Y)
        check.check('previous t has nonpositive defect', 3 * X <= 4 * Y)
        delta, core = X - Y, C - D
        check.check('complete finite strict divisor bound', delta > core)
        if least is None or delta * least[1] < least[0] * core:
            least, at = (delta, core), (r, t)
        count += 1
    if least is None or at is None:
        raise RuntimeError('empty finite exclusion domain')
    check.check('complete finite domain', count == 8191)
    check.check('finite minimum ratio and witness', least == (5, 1) and at == (1, 1))
    check.check('tail base at a power of two', 3 * 8192 > 18434 + 5 * 13)
    check.check('tail induction ratio', 8 * 2**5 > 3**5)
    check.check('nonsector margin for r at least two', 13 * 64 > 256)
    for r in range(1, 17):
        t = (r + 1) // 2
        check.check(
            'nonsector squared multiplier bound',
            (9**r * 3**t) ** 2 * 256**r <= (8**r * 4**t) ** 2 * 243**r,
        )
    for r in range(1, 10):
        for t in range(1, r + 3):
            word = (1, 2) * r + (2,) * t
            rho, delta, _ = word_data(word)
            check.check(
                'fixed-point numerator identity',
                rho + 5 * delta == 6 * 8**r * (4**t - 3**t),
            )
            check.check('conductor prime to six', gcd(delta, 6) == 1)
    return {'representatives': count, 'minimum_ratio': list(least), 'at': list(at)}


def check_height(check: Checker) -> list[dict[str, int]]:
    """Reconstruct the six closed height controls and ordinary P-run divisors."""
    results = []
    for r, t in ((39, 16), (83, 34), (188, 77), (464, 190), (1016, 416), (2120, 868)):
        word = (1, 2) * r + (2,) * t
        rho, delta, total = word_data(word)
        check.check('positive two-run defect', delta > 0)
        phases = literal_phases(check, word, rho, delta)
        m, maximum = Fraction(min(phases), delta), Fraction(max(phases), delta)
        check.check('source is read at its minimum', min(phases) == rho)
        check.check('fixed finite minimum window', 600 < m < 1200)
        check.check('strict rational nonintegrality', m.denominator > 1)
        check.check('positive sector', 0 < t < Fraction(r, 2))
        check.check(
            'exact maximum formula',
            maximum == Fraction(3, 2) * Fraction(9, 8) ** (r - 1) * (m + 5) - 7,
        )
        # Cubing removes the fractional exponent in the claimed height bound.
        ratio = maximum / m
        check.check(
            'exponential height comparison', ratio**3 > Fraction(9, 8) ** len(word)
        )
        product = Fraction(1)
        clocks = set()
        for n, exponent in zip(phases, word):
            if exponent == 1:
                continue
            v = Fraction(3 * (n + delta), 2 * delta)
            q = valuation((v - 1).numerator)
            post_drop = (v - 1) / 2**q
            s = valuation((post_drop + 1).numerator)
            terminal = (post_drop + 1) / 2**s
            check.check('bounded literal reset clocks', q == 1 and s in (1, 2))
            check.check('ordinary-sized clock quotient', terminal >= 1)
            product *= (v + 2**q - 1) / v
            clocks.add((q, s))
        check.check('both clock types occur', clocks == {(1, 1), (1, 2)})
        check.check(
            'complete reset product', product == Fraction(2**total, 3 ** len(word))
        )
        check.check('small total reset product', 1 < product < Fraction(101, 100))
        results.append(
            {
                'r': r,
                't': t,
                'K': len(word),
                'minimum_floor': m.numerator // m.denominator,
            }
        )
    for r in (1, 2, 5, 10, 30):
        start = 2 * 8**r - 5
        n = start
        for exponent in (1, 2) * r:
            raw = 3 * n + 1
            check.check('ordinary P-run exponent', valuation(raw) == exponent)
            n = raw // 2**exponent
        check.check('ordinary P-run endpoint', n == 2 * 9**r - 5)
        check.check('ordinary P-run divisor', (start + 5) % (2 * 8**r) == 0)
    return results


def check_switches(check: Checker) -> dict[str, object]:
    """Check both switching witnesses and the ordinary quotient-path failure."""
    r, t, u, v = 1, 2, 6, 1
    word = (1, 2) * r + (2,) * t + (1, 2) * u + (2,) * v
    rho, delta, _ = word_data(word)
    C, D = 4**t - 3**t, 4**v - 3**v
    core = 8**u * 4**t * D + 9**u * 3**v * C
    check.check('two-run cyclic core', rho + 5 * delta == 6 * 8**r * core)
    check.check('small switch conductor and core', (delta, core) == (5077565, 15354565))
    check.check(
        'fresh switch cancellation', gcd(delta, core) == 5 and gcd(5, C * D) == 1
    )
    phases = literal_phases(check, word, rho, delta)
    check.check(
        'small switch minimum',
        Fraction(min(phases), delta) == Fraction(90867139, 1015513),
    )
    check.check('small switch passes minimum guard', min(phases) > 33 * delta)
    check.check('full positive core is not below conductor', core > delta)

    asset = json.loads(
        (Path(__file__).parent / 'assets' / 'run_quotients.json').read_text()
    )
    runs = tuple(asset['runs'])
    word = tuple(e for r in runs for e in (1, 2) * r + (2,))
    rho, delta, total = word_data(word)
    check.check('guarded source totals', (len(word), total) == (800, 1268))
    check.check('guarded source has unit individual E cores', asset['E_length'] == 1)
    check.check('guarded source P-run alphabet', set(runs) == {2, 3})
    check.check('guarded source global cancellation', gcd(rho, delta) == 5)
    check.check('guarded source remains nonordinary', delta // gcd(rho, delta) > 1)
    for period in range(1, len(word)):
        if len(word) % period == 0:
            check.check(
                'guarded source primitivity',
                any(
                    word[i] != word[(i + period) % len(word)] for i in range(len(word))
                ),
            )
    phases = literal_phases(check, word, rho, delta)
    check.check('guarded source minimum', min(phases) // delta == 9251)
    n = rho
    noninteger = False
    for i, r in enumerate(runs):
        zn, zd = n + 5 * delta, 6 * delta * 8**r
        check.check('every run quotient has positive integer-sized height', zn >= zd)
        noninteger |= zn % zd != 0
        z = Fraction(zn, zd)
        for exponent in (1, 2) * r + (2,):
            n = (3 * n + delta) // 2**exponent
        following_r = runs[(i + 1) % len(runs)]
        z_next = Fraction(n + 5 * delta, 6 * delta * 8**following_r)
        check.check(
            'full run-quotient row',
            4 * 8**following_r * z_next == 3 ** (2 * r + 1) * z + 1,
        )
    check.check('run-height guard does not supply integer quotients', noninteger)

    # A legal ordinary quotient row still has a different literal map.
    start = 6 * 8**2 * 197 - 5
    n = start
    for exponent in (1, 2, 1, 2, 2):
        raw = 3 * n + 1
        check.check('ordinary quotient-path exponent', valuation(raw) == exponent)
        n = raw // 2**exponent
    check.check('ordinary quotient-path endpoints', (start, n) == (75643, 71803))
    check.check('ordinary smaller quotient row', 4 * 8**2 * 187 == 3**5 * 197 + 1)
    raw = 3 * 197 + 1
    check.check(
        'quotient is not a literal one-step consumer', raw // (raw & -raw) == 37 != 187
    )
    return {
        'small_gcd': 5,
        'guarded_totals': [len(word), total],
        'guarded_minimum_floor': min(phases) // delta,
    }


def check_controls(check: Checker) -> None:
    """Accept the signed and multiplier-five cycles outside the exclusion scope."""
    for multiplier, forcing, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (3, 1, (-1,)),
        (3, 1, (-5, -7)),
        (3, 1, (-17, -25, -37, -55, -41, -61, -91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        A = 0
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            raw = multiplier * x + forcing
            exponent = valuation(raw)
            A += exponent
            check.check('literal signed or multiplier control', raw // 2**exponent == y)
        if multiplier == 3 and forcing == -1:
            check.check(
                'minus cycle outside positive-defect sector', 3 ** len(orbit) > 2**A
            )


def main(part: str = 'all') -> int:
    """Run the full research evidence or one claim's specified portion."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    results = {}
    if part in ('all', 'exclusion'):
        results['exclusion'] = check_exclusion(check)
    if part in ('all', 'height'):
        results['height'] = check_height(check)
    if part == 'all':
        results['switches'] = check_switches(check)
    check_controls(check)
    print(json.dumps(results, indent=2))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
