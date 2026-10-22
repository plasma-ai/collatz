"""Exact finite evidence for real-conditioned integer auxiliaries.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
real_tail_conditioning/evidence/main.py

Default and --quick have identical coverage and take a few seconds.
Uses exact integers/fractions, stdlib and tools; writes no files.
Checks 20 retained coefficient pairs, finite real-tail identities,
primitive divisibility, a fixed-degree gap obstruction and its escape,
256 positions of the changed-carrier construction, and 128 completely
terminating score-maximum controls. Literal cancellation and inverse
truncation are checked through zero index 32; finite quotient errors
are checked on 32 natural starts. Infinite H1, tail-rate, and
changed-carrier obstruction statements rest on the owning proofs.
No actual natural H1 seed or uniform height estimate is tested here.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

QVALUE = Fraction(2, 3)


def need(ok: bool, message: str) -> None:
    """Enforce an internal invariant even under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


def v2(value: int) -> int:
    """Return the binary valuation of a nonzero integer."""
    need(value != 0, 'nonzero valuation argument')
    value = abs(value)
    return (value & -value).bit_length() - 1


def ordinary_word(family: str, length: int) -> list[int]:
    """Build the specified finite prefix of an infinite control word."""
    out, j = [], 0
    while len(out) < length:
        if family == 'ramp':
            out.extend([1] * (5 + j) + [0])
        else:
            need(family in {'zero_valley', 'free_valley'}, 'specified family')
            depth = 20 + 2 * j
            interior = [0] * (depth // 2 - 2)
            if family == 'free_valley':
                interior = [
                    int((k * k + 3 * k + j) % 7 < 4) for k in range(depth // 2 - 2)
                ]
            out.extend([1] * depth + [0] + interior + [0])
        j += 1
    return out[:length]


def ordinary_coefficients(bits: list[int]) -> list[int]:
    """Retain the literal unit at every zero position."""
    out, power = [], 1
    for bit in bits:
        out.append(0 if bit else power)
        if not bit:
            power *= 3
    return out


def changed_carrier(length: int) -> tuple[list[int], list[int], list[int], list[int]]:
    """Construct integral ramp states using the stated altered carriers."""
    bits, coeffs, states, carriers = [], [], [32], []
    y, j = 32, 0
    while len(bits) < length:
        depth = 5 + j
        need(v2(y) == depth, 'exact next run depth')
        for _ in range(depth):
            need(y % 2 == 0, 'integer one step')
            bits.append(1)
            coeffs.append(0)
            y = 3 * y // 2
            states.append(y)
        need(y % 2 == 1, 'integer zero entry')
        modulus = 2 ** (depth + 3)
        residue = (2 ** (depth + 2) - y) % modulus
        choices = [residue + k * modulus for k in range(3)]
        carrier = next(u for u in choices if u > 0 and u % 3)
        need(carrier % 2 == 1 and carrier < 3 * modulus, 'carrier bound')
        carriers.append(carrier)
        bits.append(0)
        coeffs.append(3**j * carrier)
        y = (y + carrier) // 2
        states.append(y)
        j += 1
    return bits[:length], coeffs[:length], states[: length + 1], carriers


def input_series(family: str, length: int) -> tuple[list[int], list[int]]:
    """Reconstruct coefficients independently of the candidate asset."""
    if family == 'changed_carrier':
        bits, coeffs, _, _ = changed_carrier(length)
        return bits, coeffs
    bits = ordinary_word(family, length)
    return bits, ordinary_coefficients(bits)


def convolution(left: list[int], right: list[int], length: int) -> list[int]:
    """Multiply finite coefficient lists through a prescribed degree."""
    support = [(j, c) for j, c in enumerate(right[:length]) if c]
    result = [0] * length
    for i, coefficient in enumerate(left[:length]):
        if coefficient:
            for j, value in support:
                if i + j >= length:
                    break
                result[i + j] += coefficient * value
    return result


def evaluate(polynomial: list[int]) -> Fraction:
    """Evaluate exactly at two thirds by Horner's rule."""
    value = Fraction(0)
    for coefficient in reversed(polynomial):
        value = coefficient + QVALUE * value
    return value


def contact_ok(
    numerator: list[int],
    denominator: list[int],
    coefficients: list[int],
    degree: int,
    contact: int,
) -> bool:
    """Check degrees and every claimed vanishing coefficient."""
    if not (len(numerator) <= degree + 1 and len(denominator) <= degree + 1):
        return False
    product = convolution(denominator, coefficients, contact)
    return all(
        product[k] == (numerator[k] if k < len(numerator) else 0)
        for k in range(contact)
    )


def odd_hankel(coefficients: list[int], order: int) -> bool:
    """Test Hankel invertibility by exact binary row elimination."""
    pivots = {}
    for i in range(order):
        row = sum((coefficients[i + j] % 2) << j for j in range(order))
        while row:
            pivot = row.bit_length() - 1
            if pivot in pivots:
                row ^= pivots[pivot]
            else:
                pivots[pivot] = row
                break
        if row == 0:
            return False
    return True


def prefix_seed(coefficients: list[int], length: int) -> int:
    """Decode the least nonnegative residue from a coefficient prefix."""
    modulus = 2**length
    total = sum(
        c * 2**k * pow(3, -k, modulus) for k, c in enumerate(coefficients[:length])
    )
    return (-1 - total) % modulus


def real_tail(coefficients: list[int], start: int) -> Fraction:
    """Sum the retained finite real tail exactly."""
    return sum(
        (coefficients[k] * QVALUE**k for k in range(start, len(coefficients))),
        Fraction(0),
    )


def check_candidates(checker: Checker) -> None:
    """Replay the complete collection of retained polynomial pairs."""
    asset = Path(__file__).with_name('assets') / 'candidates.json'
    rows = json.loads(asset.read_text())['candidates']
    checker.check('twenty retained coefficient pairs', len(rows) == 20)
    for index, row in enumerate(rows):
        family, degree, contact = row['family'], row['D'], row['M']
        numerator, denominator = row['P'], row['Q']
        label = f'{index + 1}: {family} D={degree} M={contact}'
        bits, coeffs = input_series(family, contact + 12)
        checker.check(
            label + ' exact formal contact',
            contact_ok(numerator, denominator, coeffs, degree, contact),
        )
        weights = [2**j * 3 ** (degree - j) for j in range(degree + 1)]
        aval = sum(c * w for c, w in zip(numerator, weights))
        bval = sum(c * w for c, w in zip(denominator, weights))
        norm = sum(abs(c) * w for c, w in zip(denominator, weights))
        content = gcd(aval, bval)
        need(content > 0 and norm > 0, 'nonzero retained specialization')
        a, b = aval // content, bval // content
        exponent = contact - v2(content)
        seed = prefix_seed(coeffs, contact)
        checker.check(
            label + ' primitive divisibility',
            exponent >= 0
            and gcd(a, b) == 1
            and (a + (seed + 1) * b) % 2**exponent == 0,
        )
        if row['method'] == 'integer':
            checker.check(
                label + ' odd constant and real angle',
                denominator[0] % 2 == 1
                and content % 2 == 1
                and bval > 0
                and 4 * bval >= norm
                and odd_hankel(coeffs, contact // 2),
            )
        else:
            checker.check(
                label + ' projection height failure',
                denominator[0] % 2 == 0
                and 4 * abs(bval) >= norm
                and exponent < max(abs(a), abs(b)).bit_length(),
            )

        # Independent finite-polynomial version of the real-tail identity.
        real_value = evaluate(coeffs)
        error = evaluate(denominator) * real_value - evaluate(numerator)
        expansion = sum(
            (
                c * QVALUE**j * real_tail(coeffs, contact - j)
                for j, c in enumerate(denominator)
            ),
            Fraction(0),
        )
        checker.check(
            label + ' finite tail identity and bound',
            error == expansion
            and abs(error)
            <= Fraction(norm, 3**degree) * real_tail(coeffs, contact - degree),
        )

        if family == 'changed_carrier':
            target = a + 32 * b
            checker.check(
                label + ' fixed integral root control',
                seed == 31 and target % 2**exponent == 0,
            )
            if contact - degree >= 21:
                checker.check(
                    label + ' uniform conditioned height floor',
                    target != 0 and 33 * max(abs(a), abs(b)) >= 2**contact,
                )
        else:
            x = seed
            realized = []
            for _ in range(contact):
                realized.append(x % 2)
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            checker.check(
                label + ' actual finite natural realization', realized == bits[:contact]
            )

    row = rows[0]
    _, coeffs = input_series(row['family'], row['M'])
    changed = row['Q'][:]
    changed[0] += 2
    checker.check(
        'coefficient mutation breaks the asserted contact',
        not contact_ok(row['P'], changed, coeffs, row['D'], row['M']),
    )


def check_gap(checker: Checker) -> None:
    """Verify the fixed-degree obstruction and its higher-degree escape."""
    coeffs = ordinary_coefficients(ordinary_word('ramp', 32))
    denominator = [1] + [0] * 6 + [-3]
    numerator = [0] * 5 + [1]
    product = convolution(denominator, coeffs, 21)
    checker.check(
        'gap control has contact 19 and nonzero next error',
        contact_ok(numerator, denominator, coeffs, 10, 19)
        and coeffs[19] == 0
        and product[19] == -9,
    )
    row12 = [coeffs[12 - j] for j in range(11)]
    row19 = [coeffs[19 - j] for j in range(11)]
    checker.check(
        'two coefficient equations force constant zero at contact 20',
        [3 * a - b for a, b in zip(row12, row19)] == [9] + [0] * 10,
    )
    escape = coeffs[:13]
    checker.check(
        'degree 12 supplies the stated escape', contact_ok(escape, [1], coeffs, 12, 20)
    )


def check_changed_carrier(checker: Checker) -> None:
    """Test the integer model, exact root, tails and height controls."""
    bits, coeffs, states, carriers = changed_carrier(256)
    checker.check(
        'carrier prefix retained exactly',
        carriers[:8] == [397, 707, 197, 1303, 7201, 5129, 557, 44117],
    )
    checker.check(
        'changed-carrier support equals the whole-word ramp prefix',
        bits == ordinary_word('ramp', 256)
        and all((c % 2) == 1 - bit for c, bit in zip(coeffs, bits)),
    )
    positive_integral, exact_valuations = True, True
    total, ones, zero_index = Fraction(32), 0, 0
    for t, (bit, c) in enumerate(zip(bits, coeffs)):
        positive_integral &= states[t] > 0
        if bit:
            ones += 1
        else:
            exact_valuations &= c % 3**zero_index == 0 and (c // 3**zero_index) % 3 != 0
            total += c * QVALUE**t
            zero_index += 1
        positive_integral &= total == Fraction(2 ** (t + 1) * states[t + 1], 3**ones)
    checker.check(
        'positive integer states and finite telescope through 256',
        positive_integral and exact_valuations and prefix_seed(coeffs, 256) == 31,
    )

    previous, integral_quotient = 0, True
    for k, c in enumerate(coeffs):
        numerator = 3 * previous + c + (32 if k == 0 else 0)
        integral_quotient &= numerator > 0 and numerator % 2 == 0
        previous = numerator // 2
    checker.check('positive integral formal quotient through 256', integral_quotient)
    majorant = 768 * 6**3 * QVALUE**29 / (1 - 6 * QVALUE**10)
    checker.check(
        'exact real-tail majorant below eight',
        0 < 6 * QVALUE**10 < 1 and 0 < majorant < 8,
    )
    checker.check(
        'majorant decreases quadratically in the zero index',
        0 < 6 * QVALUE**7 < 1 and 36 * QVALUE**13 < 1,
    )
    zero_positions = [k for k, c in enumerate(coeffs) if c]
    exact_error_ok = True
    for index, contact in enumerate(zero_positions[:8]):
        degree = zero_positions[index - 1] if index else 0
        numerator = coeffs[: degree + 1] if index else [0]
        aval = evaluate(numerator) * 3**degree
        need(aval.denominator == 1, 'integer cleared truncation value')
        bval = 3**degree
        content = gcd(aval.numerator, bval)
        a, b = aval.numerator // content, bval // content
        target = a + 32 * b
        exact_error_ok &= contact_ok(numerator, [1], coeffs, degree, contact)
        exact_error_ok &= coeffs[contact] % 2 == 1 and content % 2 == 1
        exact_error_ok &= target != 0 and v2(target) == contact
        exact_error_ok &= 33 * max(abs(a), abs(b)) >= 2**contact
    checker.check(
        'odd leading error forces exact valuation and height floor', exact_error_ok
    )
    literal = ordinary_coefficients(bits)
    checker.check(
        'restoring literal coefficient units destroys the fixed root',
        prefix_seed(literal, 256) != 31,
    )


def check_score_and_carrier(checker: Checker) -> None:
    """Check complete finite score controls and the literal product law."""
    heights_ok, carrier_ok = True, True
    for seed in range(1, 129):
        states, x = [], seed
        for _ in range(10000):
            states.append(x)
            if x == 1:
                states.append(2)
                break
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        else:
            raise ArithmeticError('finite control did not reach its certified cycle')
        scores = [3 * v2(x + 1) - 2 * t for t, x in enumerate(states)]
        h = max(range(len(states)), key=scores.__getitem__)
        depth = v2(states[h] + 1)
        # Later copies of the 1,2 cycle reduce the score by four.
        heights_ok &= 2 * h <= 3 * depth
        heights_ok &= (seed + 1) ** 2 * 27**depth >= 32**depth
        lam, product, partial, x = Fraction(1), Fraction(1), Fraction(0), seed
        for _ in range(40):
            y = x + 1
            if x % 2:
                lam *= Fraction(3, 2)
                x = (3 * x + 1) // 2
            else:
                partial += 1 / lam
                product *= 1 + Fraction(1, y)
                lam /= 2
                x //= 2
            carrier_ok &= Fraction(x + 1) / lam == seed + 1 + partial
            carrier_ok &= Fraction(x + 1) / lam == (seed + 1) * product
    checker.check('128 complete score-maximum height controls', heights_ok)
    checker.check('literal carrier products on 128 starts for 40 steps', carrier_ok)


def v3(value: int) -> int:
    """Return the ternary valuation of a nonzero integer."""
    need(value != 0, 'nonzero ternary valuation argument')
    value, exponent = abs(value), 0
    while value % 3 == 0:
        exponent += 1
        value //= 3
    return exponent


def ramp_position(index: int) -> int:
    """Return the exact position of a ramp zero."""
    return 5 + 7 * index + index * (index - 1) // 2


def cleared_value(polynomial: list[int], degree: int) -> int:
    """Clear exactly the ternary evaluation denominator."""
    return sum(c * 2**j * 3 ** (degree - j) for j, c in enumerate(polynomial))


def check_literal_units(checker: Checker) -> None:
    """Replay the literal-unit contact, content and height constructions."""
    limit = 32
    coeffs = ordinary_coefficients(ordinary_word('ramp', ramp_position(limit + 1) + 2))
    single_contact, single_height, batch_failure = True, True, True
    observed = {}
    for index in range(2, limit + 1):
        gap = index + 6
        degree = ramp_position(index - 1) + 1
        contact = ramp_position(index) + gap
        denominator = [1] + [0] * (gap - 1) + [-3]
        numerator = [0] * (degree + 1)
        for i in range(index):
            numerator[ramp_position(i)] += 3**i
        for i in range(index - 1):
            numerator[ramp_position(i) + gap] -= 3 ** (i + 1)
        product = convolution(denominator, coeffs, contact + 1)
        single_contact &= contact_ok(numerator, denominator, coeffs, degree, contact)
        single_contact &= product[contact] == -(3 ** (index + 1))
        aval = cleared_value(numerator, degree)
        bval = cleared_value(denominator, degree)
        norm = cleared_value([abs(c) for c in denominator], degree)
        content = gcd(aval, bval)
        a, b = aval // content, bval // content
        single_contact &= denominator[0] % 2 == 1 and 2 * bval > norm
        single_height &= v3(aval) == index - 1 and v3(content) == index - 1
        single_height &= b >= 3 ** (degree - gap - index + 2)
        observed['single', index] = degree, contact, max(abs(a), abs(b)).bit_length()
        if index >= 3:
            batch = convolution(denominator, [1] + [0] * gap + [-3], 2 * gap + 2)
            batch_product = convolution(batch, coeffs, degree + 2)
            batch_failure &= len(batch) <= degree + 1
            batch_failure &= batch_product[degree + 1] == -(3 ** (index - 1))
    checker.check(
        'literal cancellation has exact odd error through index 32', single_contact
    )
    checker.check('literal cancellation content and global height floor', single_height)
    checker.check(
        'neighboring gap product creates its earlier odd error', batch_failure
    )

    bound = ramp_position(limit + 1) - 5
    support = [(ramp_position(i) - 5, 3**i) for i in range(1, limit + 2)]
    inverse = [1] + [0] * bound
    for k in range(1, bound + 1):
        inverse[k] = -sum(c * inverse[k - h] for h, c in support if h <= k)
    inverse_content, inverse_contact, inverse_height = True, True, True
    for index in range(1, limit + 1):
        degree = ramp_position(index) - 5
        next_bound = ramp_position(index + 1) - 5
        denominator = inverse[: degree + 1]
        numerator = [0] * 5 + [1]
        next_nonzero = next(k for k in range(degree + 1, next_bound + 1) if inverse[k])
        contact = next_nonzero + 5
        aval = cleared_value(numerator, degree)
        bval = cleared_value(denominator, degree)
        norm = cleared_value([abs(c) for c in denominator], degree)
        content = gcd(aval, bval)
        a, b = aval // content, bval // content
        inverse_content &= v3(inverse[degree]) == index and v3(bval) == index
        inverse_content &= content == 3**index and denominator[0] == 1
        inverse_contact &= contact_ok(numerator, denominator, coeffs, degree, contact)
        product = convolution(denominator, coeffs, contact + 1)
        inverse_contact &= product[contact] == -inverse[next_nonzero] != 0
        inverse_contact &= 4 * norm < 5 * 3**degree and 5 * bval > 3 * norm
        inverse_height &= 4 * b > 3 * 3 ** (degree - index)
        inverse_height &= degree + 6 <= contact <= degree + index + 12
        observed['inverse', index] = degree, contact, max(abs(a), abs(b)).bit_length()
    checker.check(
        'integral inverse exact ternary coefficient and full content', inverse_content
    )
    checker.check(
        'integral inverse formal contact and uniform real angle', inverse_contact
    )
    checker.check(
        'integral inverse primitive height and contact bounds', inverse_height
    )
    norm_bound = 3 * QVALUE**7 / (1 - 3 * QVALUE**8)
    checker.check(
        'inverse nonconstant norm bound is below one fifth',
        norm_bound == Fraction(384, 1931) < Fraction(1, 5),
    )
    table = {
        ('single', 2): (13, 28, 19),
        ('single', 10): (105, 136, 153),
        ('single', 32): (688, 763, 1042),
        ('inverse', 2): (15, 26, 21),
        ('inverse', 10): (115, 121, 167),
        ('inverse', 32): (720, 726, 1091),
    }
    checker.check(
        'six literal-unit table rows reconstructed exactly',
        all(observed[key] == value for key, value in table.items()),
    )


def check_quotient_errors(checker: Checker) -> None:
    """Test finite quotient error identities without asserting infinite H1."""
    quotient_ok, impulse_ok = True, True
    ratio = Fraction(3, 2)
    for seed in range(1, 33):
        bits, value = [], seed
        for _ in range(40):
            bit = value % 2
            bits.append(bit)
            value = (3 * value + 1) // 2 if bit else value // 2
        coeffs = ordinary_coefficients(bits)
        finite_l = seed + 1 + evaluate(coeffs)
        quotient, previous = [], 0
        for k, coefficient in enumerate(coeffs):
            numerator = 3 * previous + coefficient + (seed + 1 if k == 0 else 0)
            quotient_ok &= numerator > 0 and numerator % 2 == 0
            previous = numerator // 2
            quotient.append(previous)
            expected = ratio**k * (finite_l - real_tail(coeffs, k + 1)) / 2
            quotient_ok &= previous == expected
        index = 0
        for k, coefficient in enumerate(coeffs):
            if coefficient:
                if k:
                    error = finite_l * ratio ** (k - 1) / 2 - quotient[k - 1]
                    impulse_ok &= error == ratio ** (k - 1) * real_tail(coeffs, k) / 2
                    impulse_ok &= error >= Fraction(3) ** (index - 1)
                index += 1
    checker.check(
        'finite natural quotient errors retain the exact normalization', quotient_ok
    )
    checker.check(
        'literal zero impulses force the stated absolute-error floor', impulse_ok
    )


def main() -> int:
    """Run all finite checks and return a failing status on any defect."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=getattr(args, 'quiet', False))
    check_candidates(checker)
    check_gap(checker)
    check_changed_carrier(checker)
    check_score_and_carrier(checker)
    check_literal_units(checker)
    check_quotient_errors(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
