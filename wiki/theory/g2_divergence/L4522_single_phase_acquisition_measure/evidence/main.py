"""Exact finite sums and word-class calibrations for L4522."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Retain mathematical failures under Python optimization."""
    if not condition:
        raise ValueError(message)


def measure_checks() -> None:
    """Recompute the exact sums and their certified rational tails."""
    require(391**2 > 3 * 225**2, 'geometric tail constant')
    for cap, bound in (
        (Fraction(16), Fraction(539, 1000)),
        (Fraction(206, 9), Fraction(769, 1000)),
    ):
        total, length, power = Fraction(0), 0, 1
        for odd in range(1, 1601):
            power *= 3
            while (1 << (length + 1)) * cap.denominator <= cap.numerator * power:
                length += 1
            require(length >= odd, 'nonempty length range')
            total += Fraction(comb(length, odd), power)
        tail = 30 * cap**2 * Fraction(29, 30) ** 1601
        require(tail < Fraction(1, 10**18), 'rational tail size')
        require((total + tail) / 103 + Fraction(1, 206) < bound, 'coverage bound')


def inverse_replay(n: int, word: str) -> int:
    """Require every ordinary inverse branch to be legal and positive."""
    for letter in word:
        if letter == 'O':
            require(n % 3 == 2, 'illegal inverse odd step')
            n = (2 * n - 1) // 3
        else:
            n *= 2
        require(n > 0, 'positive inverse state')
    return n


def word_checks() -> None:
    """Calibrate the symbolic class construction on every short odd-ending word."""
    count = 0
    for length in range(1, 9):
        for prefix in product('EO', repeat=length - 1):
            word = ''.join(prefix) + 'O'
            a, b, denominator = 1, 0, 1
            for letter in word:
                a *= 2
                b *= 2
                if letter == 'O':
                    b += denominator
                    denominator *= 3
            n0 = b * pow(a, -1, denominator) % denominator
            if not n0:
                n0 = denominator
            x0 = inverse_replay(n0, word)
            require(denominator * x0 == a * n0 - b, 'inverse affine identity')
            require(
                inverse_replay(n0 + denominator, word) == x0 + a, 'legal class step'
            )
            lift = (189 - x0) * pow(a, -1, 103) % 103
            source = n0 + denominator * lift
            endpoint = inverse_replay(source, word)
            require(endpoint % 206 == 189, 'phase residue')
            require(
                inverse_replay(source + 103 * denominator, word) % 206 == 189,
                'phase period',
            )
            count += 1
    require(count == 255, 'complete short word set')


def acquisition_checks() -> None:
    """Exhaust the stated finite source sets without pruning expensive peaks."""
    for exponent in range(2, 9):
        n = 1 + 206 * 3**exponent
        bound = 16 * (n + 1)
        hits = []
        for source in range(395, bound, 206):
            value, power2, power3, odd = source, 1, 1, 0
            for clock in range(1, 10001):
                parity = value % 2
                value = (3 * value + 1) // 2 if parity else value // 2
                power2 *= 2
                power3 *= 3**parity
                odd += parity
                if value == n and power2 <= 16 * power3:
                    hits.append((source, clock, odd))
                if value <= 2 or (value + 1) * power2 > bound * power3:
                    break
            else:
                raise ValueError('unterminated candidate: no exclusion certified')
        wanted = [(3745887, 30, 17)] if exponent == 7 else []
        require(hits == wanted, 'complete direct acquisition set')

    word = '111110001100111111010010001010'
    value, states = 3745887, [3745887]
    for parity in map(int, word):
        require(value % 2 == parity, 'literal acquisition witness')
        value = (3 * value + 1) // 2 if parity else value // 2
        states.append(value)
    require(value == 450523, 'original target')
    require(max(states) == 28445336, 'unbounded-peak witness maximum')
    price = peak = Fraction(1)
    for parity in reversed(word):
        price *= Fraction(2, 3) if parity == '1' else 2
        peak = max(peak, price)
    require(price == Fraction(2**30, 3**17), 'final acquisition price')
    require(peak == Fraction(33554432, 531441), 'expensive inverse excursion')
    require(Fraction(9 * (3745887 + 17), 206) - 17 == 163639, 'integer phase output')


def joining_check() -> None:
    """Distinguish the actual joining denominator from original size."""
    rows = []
    for value, length in ((7, 4), (52, 2)):
        multiplier = Fraction(1)
        for _ in range(length):
            parity = value % 2
            multiplier *= Fraction(3**parity, 2)
            value = (3 * value + 1) // 2 if parity else value // 2
        require(value == 13, 'literal common endpoint')
        rows.append((multiplier, Fraction(value + 1) / multiplier))
    (pn, kn), (px, kx) = rows
    require(kn == Fraction(224, 27) and kx == 56, 'normalized heights')
    require(pn / px == kx / kn == Fraction(27, 4), 'actual joining ratio')
    require(kx / 8 == 7 and kx / 8 != kx / kn, 'incorrect denominator control')


def main() -> int:
    """Run every declared leg and propagate errors."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('two exact sums through 1600 with rational tail bounds', measure_checks),
        ('255 literal inverse words and their source classes', word_checks),
        (
            'complete prescribed-phase sweeps for exponents two through eight',
            acquisition_checks,
        ),
        ('correct joining denominator on an ordinary pair', joining_check),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
