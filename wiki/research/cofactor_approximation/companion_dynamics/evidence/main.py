"""Exact finite evidence for the companion construction (L9238--L9243).

Run from the repository root:
    uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py

Default coverage: 3300 relative states with both bits; 5440 exact equal-phase
pause counts; 2448 all-phase bounds; 6195 phase replays; all 48 translation
rules; the completed census of 2000 odd originals below 4000; eight rational
controls; 39 ordinary donor prefixes; all normalized completed-clock fixtures
through h=12; and every even h=2..18 for terminal comparison. The fast integer
evaluator is compared with 5000 single-letter computations before use.
Arithmetic is exact int/Fraction/GMP (installed gmpy2). Expected runtime is
about one minute, dominated by h=18; memory below 1 GiB. The only external
input is the retained finite translation table, resolved beside this file.
This checks finite obligations, not almost-sure recurrence, uniform terminal
comparison, eventual eta separation, or universal convergence. No randomness.
"""

from fractions import Fraction
import json
from pathlib import Path

from gmpy2 import mpz

from tools import Checker, evidence_parser
from util.dynamics import (
    DONORS,
    CompletedClocks,
    advance,
    check_phase_rule,
    exponent_valuation,
    inactive_count,
    microletter,
    rational_completion,
    relative_step,
    replay,
    representation_mask,
    require,
    shadow,
    simple,
    step,
)


def relative_checks():
    checked = 0
    for k in range(-12, 13):
        ratio = Fraction(3) ** k
        for numerator in range(-16, 17):
            offset = Fraction(numerator, 3 ** max(-k, 0))
            for phase in (0, 1):
                for other_phase in (0, 1):
                    state = k, numerator, phase, other_phase
                    following = [relative_step(state, bit) for bit in (0, 1)]
                    require(sum(row[0] for row in following) == 2 * k, 'martingale')
                    multipliers = []
                    for bit, (kk, nn, pp, qq) in enumerate(following):
                        next_ratio = Fraction(3) ** kk
                        next_offset = Fraction(nn, 3 ** max(-kk, 0))
                        a, b, expected_phase = microletter(phase, bit)
                        aa, bb, expected_other = microletter(
                            other_phase, (bit + numerator) & 1
                        )
                        value = Fraction(bit)
                        companion = ratio * value + offset
                        xx = (3**a * value + b) / 2
                        yy = (3**aa * companion + bb) / 2
                        require(yy == next_ratio * xx + next_offset, 'rational update')
                        require((pp, qq) == (expected_phase, expected_other), 'phases')
                        multiplier = 3**aa * (1 + ratio) / (2 * (1 + next_ratio))
                        constant = (bb - next_ratio * b) / (2 * (1 + next_ratio))
                        require(
                            Fraction(1, 2) <= multiplier <= Fraction(3, 2), 'M bound'
                        )
                        require(abs(constant) <= Fraction(1, 2), 'offset bound')
                        multipliers.append(multiplier)
                    total = sum(multipliers)
                    require(total <= 2, 'multiplier sum')
                    if following[0][0] != k:
                        require(
                            multipliers[0] * multipliers[1] == 3 * total / 8, 'product'
                        )
                    else:
                        require(
                            sorted(multipliers) == [Fraction(1, 2), Fraction(3, 2)],
                            'pair',
                        )
                    checked += 1
    require(checked == 3300, 'relative domain size')


def pause_checks():
    checked = 0
    for k in range(-8, 9):
        if not k:
            continue
        valuation = exponent_valuation(k)
        require((3 ** abs(k) - 1) % (1 << valuation) == 0, 'pause valuation lower')
        require(
            (3 ** abs(k) - 1) % (1 << (valuation + 1)) != 0, 'pause valuation upper'
        )
        for numerator in range(-8, 9):
            for phase in (0, 1):
                for length in range(1, 11):
                    divisor = 1 << min(valuation, length)
                    expected = divisor if numerator % divisor == 0 else 0
                    require(
                        inactive_count((k, numerator, phase, phase), length)
                        == expected,
                        'equal-phase exact pause probability',
                    )
                    checked += 1
    require(checked == 5440, 'equal-phase domain size')
    checked = 0
    exponents = list(range(-16, 0)) + list(range(1, 17)) + [-64, -32, 32, 64]
    for k in exponents:
        length = 2 * exponent_valuation(k) + 6
        for numerator in range(-8, 9):
            for phase in (0, 1):
                for other_phase in (0, 1):
                    count = inactive_count((k, numerator, phase, other_phase), length)
                    require(4 * count <= (1 << length), 'all-phase pause bound')
                    checked += 1
    require(checked == 2448, 'all-phase domain size')
    require(Fraction(449, 256) ** 2 > 3, 'rounded square root')
    require(Fraction(1, 2) + Fraction(449, 1024) == Fraction(31, 32) ** 2, 'rho bound')
    require(9 * 268**3 * 16 < 3 * (1 << 32), 'logarithmic cutoff base')
    require(Fraction(270, 268) ** 3 < 2, 'logarithmic cutoff monotonicity')


def phase_checks():
    values = list(range(-1024, 1025))
    values += [3**40 + j for j in range(8)] + [-(3**40) + j for j in range(8)]
    checked = 0
    for numerator in values:
        for phases in ((0, 1), (1, 0), (1, 1)):
            check_phase_rule(*phases, numerator)
            checked += 1
    require(checked == 6195, 'phase replay domain size')


def translation_checks():
    table = json.loads(
        (Path(__file__).parent / 'assets/translation_rules.json').read_text()
    )
    require(table['binary_budget'] == 6 and len(table['rules']) == 48, 'table domain')
    for row in table['rules']:
        endpoints = []
        for start in (row['x'], row['y']):
            value = start
            ternary = binary = 0
            while binary < 6:
                _, value, da, db = step(value)
                ternary += da
                binary += db
            require(binary == 6 and ternary == row['a'] <= 3, 'translation counts')
            endpoints.append(value)
        require(endpoints == [row['end_x'], row['end_y']], 'translation endpoints')
        require((row['y'] - row['x']) % 64 == row['delta'], 'translation residue')
        constant = 64 * (endpoints[1] - endpoints[0]) - 3 ** row['a'] * (
            row['y'] - row['x']
        )
        require(constant == row['c'], 'translation affine constant')
        require(abs(constant) <= 64 - 3 ** row['a'], 'translation contraction')
        if row['delta'] == 1:
            require(3 ** row['a'] + constant == 0, 'unit translation absorption')
    require(
        {r['delta'] for r in table['rules']} == {d for d in range(64) if d % 4},
        'coverage',
    )
    require(replay(24, 'upu') == replay(25, 'opop') == 3, 'unit translation words')


def representation_checks():
    numerator, ternary, binary = shadow('uooppppu')
    require(
        (numerator, binary, ternary) == (8203, 14, 4), 'first representation fixture'
    )
    mask = representation_mask(numerator, binary)
    require(
        [a for a in range(binary + 1) if mask >> a & 1] == [3, 4, 7, 8], 'count holes'
    )
    numerator, ternary, binary = shadow('upoppppupo')
    mask = representation_mask(numerator, binary)
    require(
        [a - ternary for a in range(ternary + 1, binary + 1) if mask >> a & 1][:2]
        == [5, 6],
        'later first pair',
    )
    require(shadow('uppu') == (127, 2, 8), 'anchored prefix')
    require(shadow('uuoop') == (127, 4, 8), 'anchored companion')
    # Compare exact integer representation decoding with the relative chain
    # on every even residue below 512, through 14 bits, for three excesses.
    for original in range(0, 512, 2):
        for excess in (1, 2, 3):
            value = original
            state = (-excess, 1 - 3**excess, 0, 0)
            first_hit = None
            for binary in range(1, 15):
                bit = value & 1
                da, offset, _ = microletter(state[2], bit)
                value = (3**da * value + offset) // 2
                state = relative_step(state, bit)
                if state == (0, 0, 0, 0):
                    first_hit = binary
                    break
            value = original
            word = ''
            decoded = None
            while True:
                char, value, _, _ = step(value)
                word += char
                numerator, ternary, binary = shadow(word)
                if binary > 14:
                    break
                if representation_mask(numerator, binary) >> (ternary + excess) & 1:
                    decoded = binary
                    break
            require(first_hit == decoded, 'forced-path and representation agreement')
    representation_mask.cache_clear()


def completed_checks():
    clocks = CompletedClocks()
    require(
        clocks.counts(3) == (4, 9) and not clocks.minus_one(3, 3),
        'permanent n=3 failure',
    )
    require(clocks.counts(13) == (40, 68), 'completed n=13 counts')
    found, candidates = clocks.minus_three(13, 13)
    require(not found and candidates == [0, 1, 3, 5, 6, 9], 'full n=13 obstruction')
    initial = covered = 0
    failures = []
    for original in range(1, 4000, 2):
        first = bool(clocks.minus_one(original, original))
        initial += first
        any_capture = first or bool(clocks.minus_three(original, original)[0])
        value = original
        while value >= original:
            if value != original:
                if value & 1:
                    any_capture |= bool(clocks.minus_one(value, original))
                any_capture |= bool(clocks.minus_three(value, original)[0])
            value = step(value)[1]
        covered += any_capture
        if not any_capture:
            failures.append(original)
    require(initial == 1121 and covered == 1809, 'completed 2000-input census')
    require(len(failures) == 191 and 13 in failures, 'restricted-language failures')
    expected = [(1, 3), (2, 3), (3, 5), (4, 5), (6, 11), (7, 15), (10, 19), (11, 19)]
    for row, counts in zip(DONORS, expected):
        excess = row[0]
        a, b = rational_completion(Fraction(5, 3**excess) - 1)
        require((a, b) == counts, 'rational control completion')
        require(
            clocks.invariant(4) - (b - 2 * a) != 2 * excess, 'positive bounded control'
        )


def donor_checks():
    for excess, reserve, word, a, b, shift, ratio, cofactor in DONORS:
        require(a == sum(char in 'UV' for char in word), 'head ternary count')
        require(b == sum(1 if char == 'V' else 2 for char in word), 'head binary count')
        value = -1 - Fraction(3**reserve, 2 ** (excess + reserve + 1))
        for char in word:
            if char == 'P':
                value = 4 * value + 2
            elif char == 'U':
                value = 4 * value / 3
            else:
                value = (2 * value - 1) / 3
            require(
                value.denominator & (value.denominator - 1) == 0, 'dyadic inverse guard'
            )
        require(value == -3, 'residual endpoint')
        delta_a, delta_b = 1 + reserve - a, b - excess - reserve - 3
        require(shift == (2 + reserve - a) // 2, 'packet shift')
        require(
            ratio
            == Fraction(2) ** (delta_b + 3 * shift)
            * Fraction(3) ** (delta_a - 2 * shift),
            'donor ratio',
        )
        require(
            cofactor
            == 12 * Fraction(2) ** delta_b * Fraction(3) ** (delta_a - 2 * shift),
            'donor cofactor',
        )
        require(0 < ratio < 1 and 8 + reserve >= a, 'payment and uniform reserve')
    tested = 0
    for h in range(2, 13, 2):
        packet, height = (1 << h) - 1, h + 2
        cofactor = (9 ** (1 << h) - 1) >> (h + 3)
        original = 12 * 8**packet - 3
        endpoint = 3**height * cofactor - 1
        require(
            replay(original, 'ou' * packet + 'op' + 'o' * height) == endpoint,
            'original prefix',
        )
        for excess, reserve, word, _, _, shift, ratio, _ in DONORS:
            if height < excess + reserve:
                continue
            donor = (original + 3) * ratio - 3
            require(
                donor.denominator == 1 and 0 <= donor < original,
                'ordinary smaller donor',
            )
            forward = ''.join(
                {'V': 'o', 'U': 'u', 'P': 'p'}[char] for char in reversed(word)
            )
            prefix = (
                'ou' * (packet + shift) + forward + 'o' * (height - excess - reserve)
            )
            require(
                replay(int(donor), prefix) == 3 ** (height - excess) * cofactor - 1,
                'donor literal prefix',
            )
            tested += 1
    require(tested == 39, 'ordinary prefix domain size')


def density_checks():
    for bits in range(3, 15):
        modulus = 1 << bits
        value = 1
        for h in range(bits):
            value = (value + (value * value << (h + 2))) % modulus
        limit = value
        require(limit % 8 == 5, 'limit coset')
        residues = {
            (pow(3, h + 2, modulus) * limit - 1) % modulus
            for h in range(0, 1 << (bits - 2), 2)
        }
        require(
            residues == set(range(4, modulus, 8)), 'normalized finite-coset bijection'
        )


def normalized_clock_checks():
    own_expected = [
        (9, 29),
        (152, 295),
        (432, 892),
        (1964, 3930),
        (7765, 15560),
        (30151, 60780),
    ]
    successful = {
        2: [],
        4: [],
        6: [3, 4],
        8: [row[0] for row in DONORS],
        10: [row[0] for row in DONORS],
        12: [row[0] for row in DONORS],
    }
    for h, expected in zip(range(2, 13, 2), own_expected):
        cofactor = (mpz(9) ** (1 << h) - 1) >> (h + 3)
        _, a, b, _ = advance(mpz(3) ** (h + 2) * cofactor - 1)
        require((a, b) == expected, 'completed normalized original')
        matches = []
        for excess, reserve, *_ in DONORS:
            if h + 2 < excess + reserve:
                continue
            value, aa, bb, _ = advance(mpz(3) ** (h + 2 - excess) * cofactor - 1)
            require(value == 0, 'completed normalized companion')
            if b - 2 * a - bb + 2 * aa == 2 * excess:
                matches.append(excess)
        require(
            matches == successful[h], 'all-depth normalized zero-head classification'
        )


def terminal_checks():
    for value in range(1000):
        for target in (None, 1, 4, 17, 60):
            require(
                advance(value, target) == simple(value, target),
                '5000 batching comparisons',
            )
    expected_bits = [15, 54, 207, 817, 3253, 12992, 51945, 207754, 830988]
    expected_clocks = [64, 333, 1133, 3930, 15560, 60780, 248536, 1002217, 4017603]
    for h, bits, clock in zip(range(2, 19, 2), expected_bits, expected_clocks):
        cofactor = (mpz(9) ** (1 << h) - 1) >> (h + 3)
        original = (mpz(12) << (3 * ((1 << h) - 1))) - 3
        endpoint = mpz(3) ** (h + 2) * cofactor - 1
        donor_endpoint = mpz(3) ** (h + 1) * cofactor - 1
        value, _, binary, _ = advance(donor_endpoint)
        require(value == 0 and binary == clock, f'completed donor clock h={h}')
        value, _, reached, _ = advance(endpoint, binary)
        require(value == 0 or reached >= binary, 'target clock reached')
        require(endpoint.bit_length() == bits, 'normalized bit height')
        require(value == 0 and value < original, f'terminal comparison h={h}')
    value, _, clock, _ = advance(6)
    require(value == 0 and clock == 5, 'generic donor completes')
    require(advance(13, clock)[0] == 35 > 13, 'generic terminal comparison false')


def native_controls():
    require(replay(-4, 'uo') == -4, 'negative two-cycle')
    require(replay(-2, 'po') == -1 and step(-1)[1] == -1, 'disjoint companion basin')

    def five(value):
        if value % 2 == 0:
            return (5 * value + 2) // 2
        if value % 4 == 3:
            return (5 * value + 1) // 4
        if value % 8 == 5:
            return (5 * value - 1) // 8
        if value % 16 == 1:
            return (5 * value - 5) // 16
        require(value % 16 == 9, 'native five branch partition')
        return (value - 9) // 16

    for cycle in ((0, 1), (2, 6, 16, 41), (8, 21, 13)):
        require(
            tuple(five(value) for value in cycle) == cycle[1:] + cycle[:1],
            'native five cycle',
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    suites = (
        ('3300 rational relative-state and drift checks', relative_checks),
        ('exact pause probabilities and recurrence constants', pause_checks),
        ('6195 independent phase-coordinate replays', phase_checks),
        ('all 48 finite translation cylinders', translation_checks),
        (
            'representation counterexamples and 768 forced comparisons',
            representation_checks,
        ),
        (
            'completed-clock criteria, 2000 originals and rational controls',
            completed_checks,
        ),
        ('eight residuals and 39 literal ordinary donor prefixes', donor_checks),
        ('finite normalized residue bijections', density_checks),
        (
            'completed normalized zero-head classification through h=12',
            normalized_clock_checks,
        ),
        (
            'batched evaluator and all even terminal comparisons through h=18',
            terminal_checks,
        ),
        ('native 3x-1 and 5x+1 controls', native_controls),
    )
    for name, action in suites:
        try:
            action()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
