"""Finite exact evidence for the cofactor-approximation construction.

From the repository root run:
    uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py

Checks fixed integer capture certificates, all residual excesses 1..12, 1452
decoder comparisons, sharp ties, actual successor transport, finite rational
reconstruction and Padé trials, two-stage generic-center fixtures, and native
controls. Arithmetic uses integers, Fraction and the installed gmpy2 mpq.
Expected runtime is under a few minutes. No random trials or external files are
used. This does not prove eventual eta separation or universal capture.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from gmpy2 import mpq

from tools import Checker, evidence_parser
from util.arithmetic import (
    delta_residue,
    diagonal_value,
    eta_mod,
    exact_cofactor,
    generic_initial_cofactor,
    limit_mod,
    log_pade,
    nested_coefficients,
    reconstruct,
    valuation,
)
from util.decoders import (
    best_full,
    clear_caches,
    compiled,
    cost_head,
    counts,
    forward,
    inverse,
    replay_full,
    require,
    residual,
    residual_bound,
    shadow,
    threshold,
    word_mod,
    zero_heads,
)


PRECISION = 1024


def center_checks(limit, eta):
    require(limit % 8 == 5 and eta % (1 << 32) == 1120710636, 'initial residues')
    require(
        (pow(3, eta + 3, 1 << 602) * limit + 1) % (1 << 602) == 0,
        '600-bit root identity',
    )
    for h in range(2, 80, 2):
        cofactor = exact_cofactor(h, 1, PRECISION)
        require(
            valuation((cofactor - limit) % (1 << PRECISION)) == h + 2,
            'cofactor limit valuation',
        )
        next_cofactor = exact_cofactor(h + 1, 1, PRECISION)
        require(
            (cofactor + (cofactor * cofactor << (h + 2))) % (1 << PRECISION)
            == next_cofactor,
            'integer/modular recurrence',
        )
    for h, unit in ((2, 57), (4, 97), (6, 345), (8, 3537), (10, 7561)):
        k = valuation((3 ** (h + 3) * unit * limit + 1) % (1 << PRECISION)) - 2
        cofactor = exact_cofactor(h, unit, 100)
        run = valuation((3 ** (h + 3) * cofactor + 1) % (1 << 100)) - 2
        require(k == h and run == h + 1, f'sharp tie h={h}')
    for bits in (32, 64, 128, 256, 512):
        numerator, denominator = reconstruct(eta, bits)
        require(
            denominator != 0 and (eta * denominator - numerator) % (1 << bits) == 0,
            'reconstruction training congruence',
        )
        require(
            (eta * denominator - numerator) % (1 << (bits + 64)) != 0,
            'unused digits must reject candidate',
        )


def successor_checks():
    for s in (0, 1, 2, 8, 32):
        for t in (0, 1, 2, 8, 32):
            modulus = 1 << (t + 3)
            unit = ((1 << (t + 2)) - 1) * pow(
                3 ** (s + 1), -1, modulus
            ) % modulus + modulus
            state = 3**s * unit - 1
            require(state > 0 and state % 4 == 0, 'positive boundary u guard')
            numerator = 3 ** (s + 1) * unit + 1
            require(valuation(numerator) - 2 == t, 'prescribed successor run')
            next_unit = numerator >> (t + 2)
            value = forward(state, 'u', literal=True)
            for _ in range(t):
                value = forward(value, 'o', literal=True)
            require(
                value % 2 == 0 and value == 3**t * next_unit - 1,
                'literal successor transport',
            )
    cofactor = (9**16 - 1) >> 7
    unit = (3**7 * cofactor + 1) >> 5
    require(
        cofactor == 14476720225405 and unit == 989393347905023, 'h=4 ordinary cofactor'
    )
    require((3**4 * unit + 1) >> 4 == 5008803823769179, 'h=4 successor cofactor')
    require(unit % (1 << 32) == 386631167, 'retained cofactor residue')
    require(
        exact_cofactor(3, unit, 32) == 253414627,
        'manufactured exponential cofactor differs',
    )


def residual_checks():
    productive = []
    for excess in range(1, 13):
        found = []
        for reserve in range(residual_bound(excess) + 1):
            head = residual(excess, reserve)
            if head is None:
                continue
            value = -1 - Fraction(3**reserve, 2 ** (excess + reserve + 1))
            for letter in head:
                value = inverse(value, letter)
            a, b = counts(head)
            require(value == -3 and b - a <= excess + 1, 'residual guard and cost')
            require(reserve == 0 or head.startswith('P'), 'normalized residual')
            found.append(reserve)
        if found:
            productive.append(excess)
        if excess == 9:
            require(
                0 not in found and 1 in found,
                'retaining one reserve repairs excess nine',
            )
        clear_caches()
    require(productive == [1, 2, 3, 4, 6, 7, 9, 10], 'complete residual domain 1..12')


def compiler_checks():
    tested = 0
    for length in range(1, 6):
        for first in 'up':
            for rest in product('oup', repeat=length - 1):
                tail = first + ''.join(rest)
                numerator, binary, ternary = shadow(tail)
                cost = binary - ternary
                for h in (2, 4, 8, 16):
                    height = h + 2
                    y = 3 ** (height + ternary) - (numerator << (height + 1))
                    head = cost_head(y, height + 1 + binary, cost + 1)
                    best = best_full(h, tail)
                    require(
                        (head is not None) == (best is not None and best[0] < 1),
                        'complete cost/count decoder agreement',
                    )
                    require(
                        head is None or replay_full(h, tail, head), 'cost head replay'
                    )
                    if tail.startswith('uo') and 'p' not in tail and 'uu' not in tail:
                        require(
                            best is not None and best[0] >= 1,
                            'short separated-run full-head first test',
                        )
                    tested += 1
                cutoff = threshold(tail)
                height = cutoff + 1 + (cutoff % 2 == 0)
                for extra in (0, 6):
                    h = height + extra - 2
                    require(h + 2 > cutoff, 'normal-form hypothesis')
                    head = compiled(h, tail)
                    best = best_full(h, tail)
                    require(
                        (head is not None) == (best is not None and best[0] < 1),
                        'normal form/count decoder agreement',
                    )
                    require(
                        head is None or replay_full(h, tail, head),
                        'normal-form head replay',
                    )
                    tested += 1
                clear_caches()
    require(tested == 1452, 'all tails of letter length 1..5 and six heights')
    for tail in ('uopooppuppo', 'uopopppoooop'):
        numerator, binary, ternary = shadow(tail)
        require(
            max(a for a, _ in zero_heads(numerator, binary)) == ternary,
            'full-only fixture has zero loop excess',
        )
        for h, expected in ((16, Fraction(1, 2)), (18, Fraction(1))):
            best = best_full(h, tail)
            require(best is not None and best[0] == expected, 'fixed tail depends on h')
            require(replay_full(h, tail, best[1]), 'full-only fixture replay')
    clear_caches()


def separated_checks():
    for size in (4, 6, 8):
        for runs in product((1, 2), repeat=size):
            tail = ''.join('u' + 'o' * run for run in runs)
            numerator, binary, ternary = shadow(tail)
            require(
                numerator < 3 ** (ternary + 1)
                and numerator % 4 == pow(3, ternary - 1, 4),
                'separated contribution bound',
            )
            require(
                max(a for a, _ in zero_heads(numerator, binary)) == ternary,
                'separated zero excess',
            )
    tail = 'uouououooouuouuuuouoououuuuooouuuuouuuuouu'
    numerator, binary, ternary = shadow(tail)
    a, head = max(zero_heads(numerator, binary))
    require(a - ternary == 2, 'p-free counterexample requires adjacent u letters')
    value = Fraction(numerator, 1 << binary) - 1
    for letter in head:
        value = inverse(value, letter)
    require(value == -1, 'p-free excess-two loop replay')
    for run in range(1, 10):
        denominator = 3 ** (run + 1) - 2 ** (run + 2)
        start = -1 - Fraction(3**run, denominator)
        value = start
        for letter in 'u' + 'o' * run:
            value = forward(value, letter)
            require(value < -1, 'negative rational periodic control')
        require(value == start, 'rational cycle fixed point')
    clear_caches()


def certificate_checks():
    fixtures = json.loads(
        (Path(__file__).parent / 'assets/certificates.json').read_text()
    )
    require(len(fixtures) == 4, 'four declared integer certificates')
    for row in fixtures:
        h, precision = row['h'], row['precision']
        packet = (1 << h) - 1
        original = 12 * 8**packet - 3
        cofactor = exact_cofactor(h, 1, precision)
        state_mod = (pow(3, h + 2, 1 << precision) * cofactor - 1) % (1 << precision)
        tail = word_mod(state_mod, precision)
        require(tail == row['tail'], 'certificate actual modular itinerary')
        head = (
            row.get('head') or row['top'] + 'V' * row['reserve_letters'] + row['bottom']
        )
        require(replay_full(h, tail, head), 'certificate dyadic head')
        word = 'op' + 'o' * (h + 2) + tail
        meeting = 12 * 9**packet - 3
        for letter in word:
            meeting = forward(meeting, letter, literal=True)
        value = Fraction(meeting)
        for letter in head:
            value = inverse(value, letter)
            require(
                value.denominator == 1 and value >= 0,
                'certificate ordinary inverse states',
            )
        _, binary, ternary = shadow(tail)
        a_head, b_head = counts(head)
        difference = h + 3 + ternary - a_head
        reserve_shift = (1 + difference) // 2
        require(packet + reserve_shift >= 0, 'certificate inverse reserve')
        denominator = 9 ** (packet + reserve_shift)
        require(
            (value.numerator + 3) % denominator == 0,
            'certificate exact terminal packet',
        )
        coefficient = (value.numerator + 3) // denominator
        donor = coefficient * 8 ** (packet + reserve_shift) - 3
        ratio = Fraction(2) ** (b_head - h - 5 - binary + 3 * reserve_shift) * Fraction(
            3
        ) ** (difference - 2 * reserve_shift)
        require(
            0 <= donor < original
            and Fraction(donor + 3, original + 3) == ratio == Fraction(row['ratio']),
            'payment below unchanged original',
        )
        replay = coefficient * 9 ** (packet + reserve_shift) - 3
        for letter in reversed(head):
            replay = forward(
                replay, {'P': 'p', 'U': 'u', 'V': 'o'}[letter], literal=True
            )
        require(replay == meeting, 'literal donor forward replay')
        require(2 * packet + len(word) == row['original_steps'], 'original time')
        require(
            2 * (packet + reserve_shift) + len(head) == row['donor_steps'], 'donor time'
        )
        if h == 2:
            require(
                original == 6141 and donor == 125 and meeting == 6,
                'small complete fixture',
            )


def pade_checks(limit):
    modulus = 1 << PRECISION
    for order in (2, 4, 8, 16, 32, 64, 128):
        q, p, denominator = log_pade(order)
        if order <= 16:
            for degree in range(order + 1, 2 * order + 1):
                coefficient = sum(
                    Fraction(q[k] * (-1) ** (degree - k + 1), degree - k)
                    for k in range(order + 1)
                )
                require(coefficient == 0, 'log Pade coefficient cancellation')
        q_value = sum(x * 8**j for j, x in enumerate(q))
        p_value = sum(x * 8**j for j, x in enumerate(p))
        require((denominator * p_value).denominator == 1, 'integer Pade numerator')
        require(
            denominator <= 4 ** (order - 1) and q_value <= 16**order,
            'Pade real height bounds',
        )
        error = (
            denominator * q_value * (8 * limit) - int(denominator * p_value)
        ) % modulus
        require(
            valuation(error) == 6 * order + valuation(order) + 2,
            'exact logarithm Pade valuation',
        )


def nested_pade_checks(eta):
    expected = {
        False: {
            4: (30, 17),
            8: (101, 30),
            12: (246, 43),
            16: (454, 61),
            24: (1062, 90),
        },
        True: {
            1: (21, 11),
            4: (136, 34),
            8: (512, 66),
            16: (2155, 132),
            24: (5126, 193),
        },
    }
    for symmetric, rows in expected.items():
        coefficients = nested_coefficients(symmetric)
        for order, expected_pair in rows.items():
            value = diagonal_value(
                coefficients, order, mpq(16, 25) if symmetric else mpq(8)
            )
            if symmetric:
                value = -2 + mpq(4, 5) * value
            numerator, denominator = int(value.numerator), int(value.denominator)
            require(
                numerator < 0 and denominator > 0 and denominator % 2,
                'signed approximant',
            )
            height_bits = max(abs(numerator), denominator).bit_length()
            precision = valuation((numerator - denominator * eta) % (1 << 600))
            require(
                (height_bits, precision) == expected_pair,
                'finite nested Pade height/precision fixture',
            )
            require(
                precision < height_bits,
                'tested construction fails the signed height criterion',
            )


def generic_center_checks():
    for end_run in (2, 3, 4):
        precision, theta = 2, 0
        for _ in range(2):
            h = (1 << precision) + (theta + 2) % (1 << precision)
            pattern = 'uo' * ((precision + 4) // 3) + 'u' + 'o' * end_run
            numerator, binary, ternary = shadow(pattern)
            fixed = Fraction(numerator, (1 << binary) - 3**ternary) - 1
            delta = delta_residue(fixed, h)
            next_theta = (h - delta) % (1 << h)
            require(
                next_theta % (1 << precision) == theta,
                'nested generic-center compatibility',
            )
            bits = h + 2
            modulus = 1 << bits
            residue = fixed.numerator * pow(fixed.denominator, -1, modulus) % modulus
            tail = word_mod(residue, bits)
            require(
                tail.startswith('uo') and 'p' not in tail and 'uu' not in tail,
                'generic separated itinerary',
            )
            numerator, binary, ternary = shadow(tail)
            require(
                max(a for a, _ in zero_heads(numerator, binary)) == ternary,
                'generic loop exclusion',
            )
            budget = max(0, (h - 12) // 3)
            if budget >= 3:
                short = word_mod(residue, budget)
                numerator, binary, ternary = shadow(short)
                require(h + 2 > threshold(short), 'generic full-head threshold')
                y = 3 ** (h + 2 + ternary) - (numerator << (h + 3))
                require(
                    cost_head(y, h + 3 + binary, binary - ternary + 1) is None,
                    'generic full-head exclusion',
                )
            limit = -pow(pow(3, next_theta + 3, modulus), -1, modulus) % modulus
            initial = generic_initial_cofactor(limit, bits)
            value = initial
            for index in range(h):
                value = (value + (value * value << (index + 2))) % modulus
            require(
                value == limit and initial != 1,
                'generic recurrence is not integer normalization',
            )
            precision, theta = h, next_theta
            clear_caches()


def defect_checks(limit):
    for h, precision in ((4, 8), (4, 20), (6, 19), (10, 38)):
        modulus = 1 << precision
        exact = (pow(3, h + 2, modulus) * exact_cofactor(h, 1, precision) - 1) % modulus
        tail = word_mod(exact, precision)
        best = best_full(h, tail)
        require(
            best is not None and best[0] >= 1,
            'finite precision defect does not force capture',
        )
        if h == 4 and precision == 8:
            limiting = (pow(3, h + 2, modulus) * limit - 1) % modulus
            require(
                tail == 'uooouo' and word_mod(limiting, precision) == 'uooop',
                'first defect itinerary differs without payment',
            )
    clear_caches()


def controls():
    def minus_step(x):
        return (3 * x - 1) // 2 if x % 2 else x // 2

    require([minus_step(x) for x in (5, 7, 10)] == [7, 10, 5], 'native 3x-1 cycle')
    for height in range(2, 20):
        x = (1 << height) + 1
        for _ in range(height):
            require(x % 2 == 1, '3x-1 initial odd run')
            x = minus_step(x)
        require(x == 3**height + 1, '3x-1 exact first run')
        while x % 2 == 0:
            x //= 2
        run = 0
        while x % 2:
            x = minus_step(x)
            run += 1
        require(
            run
            == (1 + valuation(height) if height % 2 == 0 else valuation(height - 1)),
            '3x-1 next run',
        )

    def five_odd(x):
        value = 5 * x + 1
        return value >> valuation(value)

    for cycle in ((13, 33, 83), (17, 43, 27)):
        require(
            tuple(five_odd(x) for x in cycle) == cycle[1:] + cycle[:1],
            'native 5x+1 cycle',
        )
    for height in range(2, 34, 2):
        x = ((1 << height) - 1) // 3
        for _ in range(height):
            require(x % 2 == 1, '5x+1 initial odd run')
            x = (5 * x + 1) // 2
        require(x == (5**height - 1) // 3, '5x+1 exact first run')
        power = valuation(height)
        require(valuation(x) == power + 2, '5x+1 intervening halvings')
        x >>= power + 2
        predicted = valuation((5**height - 1) // (1 << (power + 2)) + 1)
        run = 0
        while x % 2:
            x = (5 * x + 1) // 2
            run += 1
        require(run == predicted, '5x+1 cofactor run analogue')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    limit = limit_mod(PRECISION)
    eta = eta_mod(limit, 600)
    suites = (
        (
            'exact center, sharp ties and reserved-digit rejection',
            lambda: center_checks(limit, eta),
        ),
        ('ordinary boundary successors and nonclosure fixture', successor_checks),
        ('complete residual excesses 1 through 12', residual_checks),
        ('1452 complete head comparisons and fixed-tail exceptions', compiler_checks),
        ('separated-run language and its p-free counterexample', separated_checks),
        ('four literal original-preserving certificates', certificate_checks),
        ('one-log exact Pade valuations and heights', lambda: pade_checks(limit)),
        (
            'direct and symmetry-reduced nested Pade failures',
            lambda: nested_pade_checks(eta),
        ),
        ('two-stage generic-center fixtures', generic_center_checks),
        ('actual finite-cofactor defect counterexamples', lambda: defect_checks(limit)),
        ('native 3x-1 and 5x+1 controls', controls),
    )
    for name, action in suites:
        try:
            action()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(name, True)
        clear_caches()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
