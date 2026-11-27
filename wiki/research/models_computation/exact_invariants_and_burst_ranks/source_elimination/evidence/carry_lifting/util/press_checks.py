"""Portable author checks for signed transfers and the post-transfer tail.

Only ``run_checks(fixed_source_path)`` reads input or runs checks.  The return
value is JSON serializable; this module creates no files and emits no output.
Finite checks support the accompanying algebraic arguments, with their scopes
reported explicitly.  They do not certify the unrestricted Collatz supplier.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
from typing import Any, TypedDict, cast


class FixedSource(TypedDict):
    """Exact fields read from the caller's source fixture."""

    N0: int
    P: int
    D: int
    C0: int
    j: int
    calibration_j: int
    calibration_word: str


def need(condition: bool, label: str) -> None:
    """Raise on a failed or unresolved evidence predicate, even under -O."""
    if not condition:
        raise ValueError(label)


def _v3(value: int) -> int:
    need(value != 0, 'nonzero value required; modular precision exhausted')
    value = abs(value)
    depth = 0
    while value % 3 == 0:
        depth += 1
        value //= 3
    return depth


def _coeff(word: str) -> tuple[int, int, int]:
    """Inverse shifted map H -> (u H - beta)/d, in written order."""
    u, beta, denominator = 1, 0, 1
    for letter in word:
        need(letter in 'EO', 'inverse word contains an invalid letter')
        if letter == 'O':
            u, beta, denominator = 2 * u, 2 * beta, 3 * denominator
        else:
            u, beta = 2 * u, 2 * beta + denominator
    return u, beta, denominator


def _inverse(value: int, word: str) -> int:
    need(value > 0, 'positive ordinary inverse input')
    for letter in word:
        need(letter in 'EO', 'inverse word contains an invalid letter')
        if letter == 'O':
            need(value % 3 == 0, 'entire native O divisor')
            value = 2 * value // 3
        else:
            value = 2 * value - 1
        need(value > 0, 'positive ordinary inverse prefix')
    return value


def _forward(value: int, word: str) -> int:
    need(value > 0, 'positive ordinary physical input')
    for letter in word:
        need(letter in 'EO', 'physical word contains an invalid letter')
        need(value % 2 == (letter == 'O'), 'literal physical parity')
        value = (3 * value + 1) // 2 if letter == 'O' else value // 2
    return value


def _exponent(data: FixedSource, j: int) -> int:
    return data['N0'] + data['P'] * j


def _rank_mod(data: FixedSource, exponent: int, modulus: int) -> int:
    denominator = data['D']
    numerator = (pow(2, exponent + 36, denominator * modulus) - data['C0']) % (
        denominator * modulus
    )
    need(numerator % denominator == 0, 'original full integer divisor')
    return (numerator // denominator + 1) % modulus


def _price(data: FixedSource, exponent: int, word: str) -> dict[str, Any]:
    u, beta, denominator = _coeff(word)
    leading = denominator * 2**36 - 4 * data['D'] * u
    constant = denominator * (data['D'] - data['C0']) + data['D'] * (4 * u + beta)
    need(exponent > abs(constant).bit_length() + 1, 'exact price dominance')
    need(exponent > (4 * u + beta).bit_length(), 'positive actual endpoint')
    return {
        'L': leading,
        'K': constant,
        'pays': leading > 0 or (leading == 0 and constant > 0),
        'identity': 'd*D*(R-Q)=2^N*L+K',
    }


def _modular_replay(data: FixedSource, exponent: int, word: str) -> dict[str, Any]:
    odds = word.count('O')
    modulus = 3 ** (odds + 2)
    value = 4 * (pow(2, exponent, modulus) - 1) % modulus
    used_odds = 0
    for position, letter in enumerate(word, 1):
        need(letter in 'EO', 'inverse word contains an invalid letter')
        if letter == 'O':
            if value % 3:
                return {
                    'native': False,
                    'first_failed_letter': position,
                    'prior_O': used_odds,
                    'residue_mod3': value % 3,
                }
            value = 2 * value // 3
            modulus //= 3
            used_odds += 1
            value %= modulus
        else:
            value = (2 * value - 1) % modulus
    return {
        'native': True,
        'O': odds,
        'E': len(word) - odds,
        'canonical': bool(word and word[-1] == 'O' and value % 3),
        'unit_mod9': value % 9,
        **_price(data, exponent, word),
    }


def _source_checks(data: FixedSource) -> list[dict[str, Any]]:
    word = data['calibration_word']
    need(
        word == 'OOO' + 'EE' + 'OOE' * 8 + 'OEEOOOEOOOO',
        'retained eleven-E-block calibration factorization',
    )
    cases = []
    for j in (0, 1, data['calibration_j'], data['j']):
        exponent = _exponent(data, j)
        need(exponent >= 5, 'ordinary source size')
        rank16 = _rank_mod(data, exponent, 16)
        rank3 = _rank_mod(data, exponent, 3)
        need(rank16 == 12 and rank3 == 1, 'canonical original congruences')
        rank2 = _rank_mod(data, exponent, 2**31)
        need((rank2 + 4) % 2**30 == 0, 'n+5 binary reserve at least30')
        need((rank2 + 4) % 2**31 != 0, 'n+5 binary reserve exactly30')
        anchor = (pow(2, exponent + 6, 3**100) + 17) % 3**100
        need(_v3(anchor) == 23, 'complete old anchor has exactly23 trits')
        modulus = 3**20
        rank = _rank_mod(data, exponent, modulus)
        final_depth = _v3((4 * rank - 1) % modulus)
        value = (27 * rank + 12) * pow(16, -1, modulus) % modulus
        need(
            _v3((value - 3 * pow(4, -1, modulus)) % modulus) == 3,
            'H-3/4 exact ternary depth',
        )
        need(
            _v3((value - 75 * pow(64, -1, modulus)) % modulus) == 3 + final_depth,
            'H-75/64 exact source-dependent depth',
        )
        cases.append(
            {
                'j': str(j),
                'N': str(exponent),
                'j_mod27': j % 27,
                'anchor_v3': 23,
                'v3_4R_minus1': final_depth,
                'max_O_with_three_E': 3 + final_depth,
                'retained_word': _modular_replay(data, exponent, word),
            }
        )
    calibration, fixed = cases[2], cases[3]
    need(calibration['v3_4R_minus1'] == 4, 'calibration final depth4')
    need(calibration['retained_word']['native'], 'native calibration')
    need(calibration['retained_word']['canonical'], 'canonical calibration')
    need(calibration['retained_word']['pays'], 'calibration original price')
    need(fixed['v3_4R_minus1'] == 1, 'unchanged fixed source final depth1')
    need(
        fixed['retained_word']
        == {
            'native': False,
            'first_failed_letter': 38,
            'prior_O': 24,
            'residue_mod3': 2,
        },
        'fixed source fails at its25th O, without changing the source',
    )
    return cases


def _single_transfer_checks(data: FixedSource) -> dict[str, Any]:
    examples = []
    specifications = (
        ('OO', 2, 'OOO', 3, 'OO', 2),
        ('OOO', 4, 'OEO', 2, 'EOOO', -2),
        ('', 2, 'OOE', 4, 'O', 1),
        ('OO', 1, 'OOEEO', 3, 'OO', 2),
    )
    for prefix, a, middle, b, suffix, transfer in specifications:
        need(middle.startswith('O'), 'unit-producing middle starts O')
        need(a + transfer >= 0 and b - transfer >= 0, 'nonnegative gaps')
        old = prefix + 'E' * a + middle + 'E' * b + suffix
        new = prefix + 'E' * (a + transfer) + middle + 'E' * (b - transfer) + suffix
        u, beta, denominator = _coeff(old)
        new_u, new_beta, new_denominator = _coeff(new)
        need((u, denominator) == (new_u, new_denominator), 'fixed counts')
        middle_u, middle_beta, middle_denominator = _coeff(middle)
        unit = middle_u - middle_beta - middle_denominator
        need(unit % 3 != 0, 'middle displacement is a ternary unit')
        if transfer > 0:
            predicted = (
                3 ** prefix.count('O')
                * 2 ** (len(suffix) + b - transfer)
                * (2**transfer - 1)
                * unit
            )
        else:
            predicted = (
                -(3 ** prefix.count('O'))
                * 2 ** (len(suffix) + b)
                * (2 ** (-transfer) - 1)
                * unit
            )
        need(new_beta - beta == predicted, 'exact signed transfer formula')
        expected_depth = prefix.count('O')
        if transfer % 2 == 0:
            expected_depth += 1 + _v3(abs(transfer) // 2)
        need(_v3(predicted) == expected_depth, 'signed transfer valuation')
        examples.append(
            {
                'prefix': prefix,
                'a': a,
                'middle': middle,
                'b': b,
                'suffix': suffix,
                't': transfer,
                'delta_beta': predicted,
                'v3': expected_depth,
            }
        )

    word = data['calibration_word']
    gaps, pending = [], 0
    for letter in word:
        if letter == 'E':
            pending += 1
        else:
            gaps.append(pending)
            pending = 0
    need(pending == 0 and len(gaps) == 27 and sum(gaps) == 13, 'p27/e13 gaps')
    u, beta, denominator = _coeff(word)
    hard_n = _exponent(data, data['j'])
    calibration_n = _exponent(data, data['calibration_j'])
    target = u * 4 * (pow(2, hard_n, 3**27) - pow(2, calibration_n, 3**27)) % 3**27
    need(_v3(target) == 24, 'unchanged-source target correction depth24')
    count, maximum_depth = 0, -1
    for left in range(27):
        for right in range(left + 1, 27):
            for transfer in range(-gaps[left], gaps[right] + 1):
                if transfer == 0:
                    continue
                modified = gaps.copy()
                modified[left] += transfer
                modified[right] -= transfer
                need(min(modified) >= 0, 'redistribution uses nonnegative gaps')
                alternative = ''.join('E' * gap + 'O' for gap in modified)
                new_u, new_beta, new_denominator = _coeff(alternative)
                need((new_u, new_denominator) == (u, denominator), 'same full counts')
                depth = _v3(new_beta - beta)
                need(
                    depth == left + (1 if abs(transfer) == 2 else 0),
                    'available-gap valuation formula',
                )
                need(depth != 24, 'no one-pair correction at depth24')
                need(
                    (new_beta - beta - target) % denominator != 0,
                    'full target divisor remains unpaid',
                )
                maximum_depth = max(maximum_depth, depth)
                count += 1
    need(
        count == 338 and maximum_depth == 23, 'complete restricted redistribution scope'
    )
    return {
        'formula_examples': examples,
        'gaps': gaps,
        'redistributions': count,
        'max_v3_delta': maximum_depth,
        'target_v3': 24,
        'scope': 'One pair of gaps, including empty gaps; fixed p27/e13 and terminal O. '
        'No exclusion of simultaneous multi-pair or count-changing transfers.',
    }


def _coordinated_checks() -> dict[str, Any]:
    examples, coefficient_checks, nonnative_checks = [], 0, 0
    for odds in range(2, 10):
        old = 'EE' + 'O' * odds
        u, beta, denominator = _coeff(old)
        unit = 5 if odds % 2 == 0 else 7
        value = (3**odds * unit + 3) // 4
        need(4 * value == 3**odds * unit + 3, 'ordinary native half fixture')
        old_rank = _inverse(value, old)
        for depth in range(1, odds + 1):
            new = 'OE' + 'O' * (depth - 1) + 'E' + 'O' * (odds - depth)
            new_u, new_beta, new_denominator = _coeff(new)
            need(
                (new_u, new_denominator) == (u, denominator), 'coordinated fixed counts'
            )
            need(
                new_beta - beta == 3**depth * 2 ** (odds - depth),
                'coordinated exact deep cancellation',
            )
            formal = Fraction(new_u * value - new_beta, new_denominator)
            need(
                formal == old_rank - Fraction(2 ** (odds - depth), 3 ** (odds - depth)),
                'complete coordinated endpoint difference',
            )
            coefficient_checks += 1
            if depth < odds:
                need(
                    formal.denominator == 3 ** (odds - depth),
                    'b<r is nonnative despite coefficient cancellation',
                )
                nonnative_checks += 1
            else:
                new_rank = _inverse(value, new)
                need(new_rank == old_rank - 1, 'b=r native endpoint drop')
                need(
                    _forward(new_rank - 1, new[::-1]) == value - 1,
                    'literal b=r reverse-to-forward replay',
                )
        half_word = 'OE' + 'O' * (odds - 1)
        half_rank = _inverse(value, half_word)
        need(old_rank == 2 * half_rank, 'native half identity')
        need(
            half_rank > 0 and half_rank % 2 == 0 and half_rank % 3 != 0,
            'ordinary canonical half endpoint',
        )
        need(
            _forward(half_rank - 1, half_word[::-1]) == value - 1,
            'literal native half merger',
        )
        examples.append(
            {'r': odds, 'H': value, 'old_rank': old_rank, 'half_rank': half_rank}
        )
    need(coefficient_checks == 44 and nonnative_checks == 36, 'coordinated case counts')
    return {
        'coefficient_checks': coefficient_checks,
        'nonnative_b_lt_r_checks': nonnative_checks,
        'native_b_eq_r_examples': examples,
        'scope': 'Coefficient identity for all b<=r; native replacement and half identity '
        'only for b=r. The b<r endpoint remains nonintegral on native W inputs.',
    }


def _prefix_checks(data: FixedSource) -> dict[str, Any]:
    prefix = 'OOO' + 'EE' + 'OOE' * 8 + 'O'
    u, beta, denominator = _coeff(prefix)
    need(prefix.count('O') == 20 and prefix.count('E') == 10, 'prefix counts')
    need(64 * data['D'] * u == 27 * denominator * 2**36, 'prefix leading identity')
    need(
        16 * data['D'] * (-4 * u - beta)
        == denominator * (-27 * data['C0'] + 39 * data['D']),
        'prefix constant identity H=(27R+12)/16',
    )
    for suffix, multiplier in (('EEOOO', 2), ('OEOO', 1)):
        u, beta, denominator = _coeff(prefix + suffix)
        need(
            4 * data['D'] * u == multiplier * denominator * 2**36,
            'original-return leading coefficient',
        )
        need(
            data['D'] * (-4 * u - beta)
            == denominator * multiplier * (-data['C0'] + data['D']),
            'original-return full constant',
        )
    core = 'OOO' + 'EE' + 'OOE' * 10
    u, beta, denominator = _coeff(core)
    need(denominator == data['D'] and 4 * u == 2**37, 'complete old core leading')
    need(-4 * u - beta == -2 * data['C0'] + data['D'], 'old core ends at2R-1')
    u, beta, denominator = _coeff(core[:-1])
    need(
        4 * u == 2**36 and -4 * u - beta == -data['C0'] + data['D'],
        'old core without final E ends atR',
    )
    return {
        'prefix': prefix,
        'prefix_endpoint': '(27R+12)/16',
        'double_return': prefix + 'EEOOO',
        'original_return': prefix + 'OEOO',
        'complete_core': core,
        'complete_core_endpoint': '2R-1',
    }


def _classification_checks() -> dict[str, Any]:
    # At modulus81, an E position >=4 contributes zero. Capping each
    # position at4 therefore checks ALL position cases, not a depth census.
    ordinary_rank = 28
    value = (27 * ordinary_rank + 12) // 16
    modulus = 81
    need(
        27 * 3 % modulus == 0
        and (27 + 12) * pow(16, -1, modulus) % modulus == value % modulus,
        'every R=1 mod3 gives the same H mod81 as the ordinary representative',
    )
    ratio = 3 * pow(2, -1, modulus) % modulus
    three_hits, two_hits = [], []
    three_cases = list(combinations_with_replacement(range(5), 3))
    two_cases = list(combinations_with_replacement(range(5), 2))
    for a, b, c in three_cases:
        code = (
            4 * pow(ratio, a, modulus)
            + 2 * pow(ratio, b, modulus)
            + pow(ratio, c, modulus)
        ) % modulus
        if (8 * value - code) % modulus == 0:
            three_hits.append([a, b, c])
    for a, b in two_cases:
        code = (2 * pow(ratio, a, modulus) + pow(ratio, b, modulus)) % modulus
        if (4 * value - code) % modulus == 0:
            two_hits.append([a, b])
    need(three_hits == [[0, 0, 3]], 'unique three-E pattern through four trits')
    need(not two_hits, 'no two-E tail through four trits')
    need(pow(ratio, 4, modulus) == 0, 'positions >=4 are exactly the zero class')
    ratio9 = 3 * pow(2, -1, 9) % 9
    one_hits = [a for a in range(3) if (2 * value - pow(ratio9, a, 9)) % 9 == 0]
    need(one_hits == [1], 'one-E position forced by first two trits')
    need(_v3(value) == 1, 'zero-E depth bound')
    need(
        Fraction(value) - Fraction(3, 4) == Fraction(27 * ordinary_rank, 16),
        'one-E exact depth identity',
    )

    literal = []
    for rank in (28, 2572):
        need(rank % 16 == 12 and rank % 3 == 1, 'ordinary classification domain')
        value = (27 * rank + 12) // 16
        final_depth = _v3(4 * rank - 1)
        word = 'EEOOOE' + 'O' * final_depth
        donor = _inverse(value, word)
        need(
            donor == (4 * rank - 1) * 2**final_depth // 3**final_depth,
            'complete classified endpoint',
        )
        need(
            donor > 0 and donor % 2 == 0 and donor % 3 != 0,
            'canonical classified endpoint',
        )
        need((donor < rank) == (final_depth >= 4), 'literal classified price')
        need(_inverse(value, 'OEOO') == rank, 'half rewrite returns the original')
        need(_inverse(value, 'EEOOO') == 2 * rank, 'unhalved branch reaches2R')
        need(_forward(donor - 1, word[::-1]) == value - 1, 'literal classified merger')
        literal.append(
            {'R': rank, 'H': value, 'z': final_depth, 'Q': donor, 'pays': donor < rank}
        )

    # Exact linear lower bounds after all-O-before-all-E reordering. The
    # slope of each bound minus R is positive, so R=28 is its minimum.
    lower_bounds = (
        (4, Fraction(-47, 9)),
        (2, Fraction(-19, 9)),
        (Fraction(3, 2), Fraction(-1, 3)),
        (Fraction(9, 8), Fraction(1, 2)),
    )
    for slope, constant in lower_bounds:
        need(
            slope > 1 and (slope - 1) * 28 + constant > 0,
            'short-tail exact lower bound aboveR',
        )
    need(5 * 2 - 8 > 0, 'z<=3 classified price failure for everyR>=2')
    need(17 * 2 + 16 > 0, 'z>=4 classified strict price for everyR>=2')
    return {
        'three_E_modular_cases': len(three_cases),
        'two_E_modular_cases': len(two_cases),
        'one_E_modular_cases': 3,
        'three_E_positions': three_hits,
        'two_E_positions': two_hits,
        'one_E_positions': one_hits,
        'capped_position': '4 represents every position>=4 at modulus81',
        'literal_witnesses': literal,
        'scope': 'After the fixed20-O/10-E prefix, every canonical payer with <=3E '
        'and arbitrary O count is EE O^3 E O^z, z=v3(4R-1)>=4. '
        'The fixed source has z=1. Earlier-prefix edits and a fourth E are outside scope.',
    }


def _counting_checks(data: FixedSource) -> dict[str, Any]:
    witnesses = []
    for credit, odds in ((0, 553), (10, 788), (25, 1148)):
        evens = 3 * odds // 5 + credit
        words = comb(odds + evens, evens)
        residues = 3 ** (odds - 24)
        need(words < residues, 'fixed-C complete-refinement count shortfall')
        for earlier_odds in range(25, odds):
            earlier_evens = 3 * earlier_odds // 5 + credit
            need(
                comb(earlier_odds + earlier_evens, earlier_evens)
                >= 3 ** (earlier_odds - 24),
                'retained p is the first count shortfall among prescribed depths p>=25',
            )
        witnesses.append(
            {
                'C': credit,
                'O': odds,
                'first_shortfall_for_p_at_least': 25,
                'E_cap': evens,
                'word_count': str(words),
                'source_residues': str(residues),
            }
        )
    need(8**8 < 3**8 * 5**5, 'strict generating-function growth comparison')
    need(
        _v3((pow(2, data['P'], 3**40) - 1) % 3**40) == 24,
        'source parameter has exactly24 frozen ternary digits',
    )
    return {
        'witnesses': witnesses,
        'excluded_quantifiers': 'Fixed C, every sufficiently large prescribed p, every source j: '
        'native terminal-O word with O=p and E<=floor(3p/5)+C.',
        'not_excluded': 'Every j has some source-dependent paid depth; earlier payments; '
        'a smaller unpaid set; arbitrary unbounded intermediate debt.',
        'scope': 'Architecture count only; no lower bound on the actual unpaid set and no C conclusion.',
    }


def _post_transfer_checks(data: FixedSource) -> dict[str, Any]:
    exponent = _exponent(data, data['j'])
    modulus = 3**128
    rank = _rank_mod(data, exponent, modulus)
    n = (rank - 1) % modulus
    depth = _v3(n)
    need(depth == 3 and (n // 27) % 3 == 1, 'fixed ordinary source cofactor')
    spine = []
    value, precision = 2 * rank % modulus, modulus
    for k in range(depth + 1):
        predicted = (2 + 2 ** (2 * k + 1) * (n // 3**k)) % precision
        need(value == predicted, 'complete EO-spine identity')
        need(value % 3 == (2 if k < depth else 1), 'EO-spine terminal unit')
        coefficient = 2 * 4**k - 3**k
        need(coefficient > 0, 'EO-spine price strictly above original')
        spine.append(
            {
                'k': k,
                'Q_mod9': value % 9,
                'Q_minus_R_numerator_coeff_of_n': coefficient,
                'Q_minus_R_numerator_constant': 3**k,
                'denominator': 3**k,
                'Q_above_R': True,
            }
        )
        if k < depth:
            value = (2 * value - 1) % precision
            need(value % 3 == 0, 'full EO-spine O divisor')
            value = 2 * value // 3
            precision //= 3
            value %= precision
    need(value % 3 == 1, 'spine ends at an E-only absorbing unit')

    bursts = []
    for evens in (1, 3, 5, 7, 9, 27, 45, 81, 99):
        numerator = (pow(2, evens, modulus) * (2 * rank - 1) + 1) % modulus
        odds = _v3(numerator)
        need(odds > 0, 'native nonempty final burst')
        leading = 3**odds - 2 ** (evens + odds + 1)
        constant = 2**odds * (2**evens - 1)
        need(leading != 0, 'odd power cannot equal an even power')
        need(
            exponent - 3 > constant.bit_length() + 2,
            'fixed original exact burst-price sign',
        )
        if evens % 9:
            need(odds == 1 + _v3(evens), 'nonexceptional odd-burst valuation')
            need(leading < 0, 'nonexceptional burst fails original price')
        bursts.append(
            {
                'E': evens,
                'O': odds,
                'canonical': True,
                'leading_price': leading,
                'constant_price': constant,
                'price_identity': '3^r*(R-Q)=L*R+K',
                'pays': leading > 0,
                'donor_clock_offset': 37 + evens + odds,
            }
        )
    by_evens = {row['E']: row for row in bursts}
    need(
        by_evens[45]['O'] == 4 and by_evens[99]['O'] == 5,
        'unchanged-source E45 and E99 full valuations',
    )
    need(not any(row['pays'] for row in bursts), 'all retained burst tests fail price')
    need(
        pow(2, 54, 81) == 1 and all(pow(2, k, 81) != 1 for k in range(1, 54)),
        'exact order of2 modulo81',
    )
    guard = [b for b in range(54) if (pow(2, b, 81) * (2 * rank - 1) + 1) % 81 == 0]
    need(guard == [45], 'unique complete four-trit one-burst guard')
    need(
        3**78 < 2 ** (45 + 78 + 1) and 3**79 > 2 ** (45 + 79 + 1),
        'E45 leading-price threshold at79 O',
    )
    need(
        7 * 2 ** (45 + 78) > 4 * 3**78,
        'every R>=4, b>=45, r<=78 still fails full price',
    )
    finite_checks = 0
    for source_depth in range(2, 8):
        for unit in (1, 4, 7, 10):
            ordinary_n = 3**source_depth * unit
            for evens in range(1, 40, 2):
                if 1 + _v3(evens) >= source_depth:
                    continue
                numerator = 2**evens * (2 * ordinary_n + 1) + 1
                odds = 1 + _v3(evens)
                need(_v3(numerator) == odds, 'ordinary valuation-separation witness')
                donor = 2**odds * numerator // 3**odds
                need(donor > ordinary_n + 1, 'ordinary nonexceptional burst price')
                need(
                    _inverse(2 * (ordinary_n + 1), 'E' * evens + 'O' * odds) == donor,
                    'ordinary complete one-burst replay',
                )
                finite_checks += 1
    return {
        'source_v3_n': depth,
        'source_ternary_cofactor': 1,
        'spine': spine,
        'bursts': bursts,
        'ordinary_nonexceptional_checks': finite_checks,
        'necessary_burst_guard': 'From2R: b=45 mod54 and r>=79 are necessary for payment, not sufficient.',
        'scope': 'The minimal EO spine from2R and one E^b O^r burst from2R with maximal final O run. '
        'No exclusion of arbitrary multi-burst departures or other cuts.',
    }


def _control_checks() -> list[dict[str, Any]]:
    rows = []
    for multiplier, increment, start, expected in (
        (3, -1, 5, 'OOE'),
        (3, -1, 17, 'OOOOEOOOEEE'),
        (5, 1, 13, 'OOOEEEE'),
        (5, 1, 17, 'OOEEOEE'),
    ):
        value, seen, states, word = start, set(), [], ''
        for _ in range(1000):
            if value in seen:
                break
            seen.add(value)
            states.append(value)
            letter = 'O' if value % 2 else 'E'
            word += letter
            value = (
                (multiplier * value + increment) // 2 if letter == 'O' else value // 2
            )
            need(value > 0, 'positive control-cycle states')
        else:
            raise ValueError('control cycle did not close within its declared bound')
        need(value == start and word == expected, 'complete literal control cycle')
        rows.append(
            {
                'multiplier': multiplier,
                'increment': increment,
                'start': start,
                'word': word,
                'states': states,
            }
        )
    return rows


def run_checks(fixed_source_path: str | Path) -> dict[str, Any]:
    """Read the supplied exact input and return all scoped evidence results."""
    data = cast(FixedSource, json.loads(Path(fixed_source_path).read_text()))
    need(isinstance(data, dict), 'fixed-source input must be a JSON object')
    numeric_keys = ('N0', 'P', 'D', 'C0', 'j', 'calibration_j')
    for key in numeric_keys:
        need(key in data and type(data[key]) is int, 'integer input field: ' + key)
        need(data[key] >= 0, 'nonnegative input field: ' + key)
    need(isinstance(data.get('calibration_word'), str), 'calibration word input')
    need(data['D'] == 3**23 and data['P'] == 2 * data['D'], 'prescribed source family')
    need(data['N0'] % 6 == 0 and data['N0'] > 0, 'source exponent progression')
    need(5 * data['D'] - data['C0'] == 17 * 2**30, 'complete old-entrance constant')
    need(
        2**36 < data['D'] < 2**37 and data['D'] < data['C0'] < 5 * data['D'],
        'ordinary source bounds 2^(N-3)<R<2^N for N>=5',
    )
    need(data['calibration_j'] == 25, 'retained calibration source25')
    return {
        'standing': 'Author evidence only; no independent verification tier.',
        'input_j': str(data['j']),
        'source_cases': _source_checks(data),
        'single_transfer': _single_transfer_checks(data),
        'coordinated_transfer': _coordinated_checks(),
        'prefix_identities': _prefix_checks(data),
        'three_E_classification': _classification_checks(),
        'fixed_credit_counting': _counting_checks(data),
        'post_transfer': _post_transfer_checks(data),
        'control_cycles': _control_checks(),
        'remaining_gap': 'Original-priced selection with an earlier-prefix edit, more E letters, '
        'or a different actual cut remains open. These checks exclude only their stated classes.',
    }
