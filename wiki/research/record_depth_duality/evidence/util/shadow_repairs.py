"""Exact finite checks for retained digit and shadow interfaces; no asymptotic inference."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from .native import require


def literal_lift(word: tuple[int, ...], a: int = 3, sign: int = 1) -> tuple[int, int]:
    """Construct and replay one positive integer realizing the complete word."""
    power, correction = (1, 0)
    for i, bit in enumerate(word):
        if bit:
            power *= a
            correction = a * correction + 2**i
    modulus = 2 ** len(word)
    residue = -sign * correction * pow(power, -1, modulus) % modulus
    x0 = residue + modulus
    x = x0
    for bit in word:
        require(x > 0 and x % 2 == bit, 'retained exact check: x > 0 and x % 2 == bit')
        x = (a * x + sign) // 2 if bit else x // 2
    require(
        modulus * x == power * x0 + sign * correction,
        'retained exact check: modulus * x == power * x0 + sign * correction',
    )
    return (x0, x)


def periodic_error(word: tuple[int, ...], a: int) -> list[F]:
    """Solve and replay the exact rational periodic error recurrence."""
    power, correction = (1, 0)
    for i, bit in enumerate(word):
        if bit:
            power *= a
            correction = a * correction + 2**i
    require(power > 2 ** len(word), 'retained exact check: power > 2 ** len(word)')
    initial = F(correction, power - 2 ** len(word))
    errors, e = ([], initial)
    for bit in word:
        errors.append(e)
        e = (a * e - 1) / 2 if bit else e / 2
    require(e == initial, 'retained exact check: e == initial')
    return errors


DIGITS = {
    'U': (8, 9, tuple(range(-2, 3))),
    'V': (
        32,
        27,
        tuple(sorted({4 * a + 3 * b for a in range(-2, 3) for b in range(-2, 3)})),
    ),
}


def native(z: int, letter: str) -> int | None:
    """Apply one partial integer U or V map without relaxing its digits."""
    p, q, digits = DIGITS[letter]
    choices = [(p * z + c) // q for c in digits if (p * z + c) % q == 0]
    require(len(choices) <= 1, 'retained exact check: len(choices) <= 1')
    return choices[0] if choices else None


def run() -> None:
    """Check fixed-shadow transfers, native powers and ordered defects."""
    out = {}
    period_rows = []
    for a, word, unum, uden in ((3, (1, 1, 0), 1, 32), (5, (1, 0), 1, 8)):
        errors = periodic_error(word, a)
        period_product = F(a ** sum(word), 2 ** len(word))
        require(
            period_product**uden > 2 ** (unum * len(word)),
            'retained exact check: period_product ** uden > 2 ** (unum * len(word))',
        )
        good = []
        for j in range(len(word)):
            multiplier, yes = (F(1), True)
            for length in range(1, len(word) + 1):
                bit = word[(j + length - 1) % len(word)]
                multiplier *= F(a if bit else 1, 2)
                yes &= multiplier**uden >= 2 ** (unum * length)
            if yes:
                good.append(j)
                lhs = 1 - 1 / (a * errors[j])
                require(
                    lhs <= 0 or lhs**uden <= F(1, 2**unum),
                    'retained exact check: lhs <= 0 or lhs ** uden <= F(1, 2 ** unum)',
                )
        require(good, 'retained exact check: good')
        period_rows.append(
            {
                'a': a,
                'word': word,
                'u': [unum, uden],
                'global_good_phases': good,
                'errors': [str(e) for e in errors],
            }
        )
    out['global_good_periodic_shadows'] = period_rows
    transfer_rows = []
    for h in (4, 8, 16, 32):
        even_length = h
        for j in (0, h // 2, h - 1):
            terminal_error = 1 - F(2, 3) ** (h - j)
            fixed_error = 1 + F(2, 3) ** (h - j) * (5 * 2**even_length - 1)
            require(
                0 < terminal_error < 1 < fixed_error,
                'retained exact check: 0 < terminal_error < 1 < fixed_error',
            )
            require(
                fixed_error > (F(4, 3) ** h if j == 0 else 1),
                'retained exact check: fixed_error > (F(4, 3) ** h if j == 0 else 1)',
            )
            transfer_rows.append(
                {
                    'h': h,
                    'j': j,
                    'finite_error': str(terminal_error),
                    'fixed_error': str(fixed_error),
                }
            )
        prefix = (1,) * h + (0,) * even_length + (1, 1, 0)
        for a, sign in ((3, 1), (3, -1), (5, 1)):
            x0, end = literal_lift(prefix, a, sign)
            transfer_rows.append(
                {
                    'h': h,
                    'map': [a, sign],
                    'prefix_length': len(prefix),
                    'x0': x0,
                    'end': end,
                }
            )
    out['finite_to_fixed_tail_failure'] = transfer_rows
    odd_count, time, power3 = (0, 0, 1)
    osc_rows, word = ([], [])
    for k in range(1, 7):
        h = 2 ** (k + 6)
        start_p = F(power3, 2**time)
        if k >= 2:
            require(
                2 ** (k * k) <= start_p < 2 ** (k * k + 1),
                'retained exact check: 2 ** (k * k) <= start_p < 2 ** (k * k + 1)',
            )
        odd_count += h
        power3 *= 3**h
        time += h
        peak_time = time
        target = (k + 1) ** 2
        even_length = power3.bit_length() - 1 - time - target
        require(even_length > 0, 'retained exact check: even_length > 0')
        time += even_length
        end_p = F(power3, 2**time)
        require(
            2**target <= end_p < 2 ** (target + 1),
            'retained exact check: 2 ** target <= end_p < 2 ** (target + 1)',
        )
        middle = h // 2
        future_error_lower = F(2, 3) ** (h - middle) * F(2**even_length, 3)
        require(
            future_error_lower > 2 ** (h // 8),
            'retained exact check: future_error_lower > 2 ** (h // 8)',
        )
        finite_error = 1 - F(2, 3) ** (h - middle)
        require(finite_error < 1, 'retained exact check: finite_error < 1')
        ascent_mass = 3 * (1 - F(2, 3) ** h) / start_p
        peak_p = F(power3, 2**peak_time)
        descent_mass = F(2**even_length - 1, 1) / peak_p
        require(
            ascent_mass < 3 / start_p, 'retained exact check: ascent_mass < 3 / start_p'
        )
        require(
            descent_mass < 1 / end_p, 'retained exact check: descent_mass < 1 / end_p'
        )
        word.extend((1,) * h)
        word.extend((0,) * even_length)
        osc_rows.append(
            {
                'k': k,
                'odd_length': h,
                'even_length': even_length,
                'end_time': time,
                'end_log2_P_floor': target,
                'midpoint_error_lower_exceeds_2_power': h // 8,
            }
        )
    for length in (64, 128, 256, 512):
        for a, sign in ((3, 1), (3, -1), (5, 1)):
            x0, end = literal_lift(tuple(word[:length]), a, sign)
            require(
                x0.bit_length() <= length + 1,
                'retained exact check: x0.bit_length() <= length + 1',
            )
    out['oscillating_word_blocks'] = osc_rows
    out['oscillating_native_prefix_lifts'] = 12
    power_cases, minus_poles = (0, 0)
    for a, sign in ((3, 1), (3, -1), (5, 1)):
        for size in range(1, 7):
            for block in product((0, 1), repeat=size):
                p, C = (1, 0)
                for i, bit in enumerate(block):
                    if bit:
                        p *= a
                        C = a * C + 2**i
                q, D = (2**size, p - 2**size)
                if D <= 0:
                    continue
                for repeats in (1, 2, 3, 5):
                    x0, end = literal_lift(block * repeats, a, sign)
                    charged = D * x0 + sign * C
                    if sign == 1:
                        require(charged > 0, 'retained exact check: charged > 0')
                    require(
                        charged % q**repeats == 0,
                        'retained exact check: charged % q ** repeats == 0',
                    )
                    require(
                        q**repeats * (D * end + sign * C) == p**repeats * charged,
                        'retained exact check: q ** repeats * (D * end + sign * C) == p ** repeats * charged',
                    )
                    if charged:
                        require(
                            abs(charged) >= q**repeats,
                            'retained exact check: abs(charged) >= q ** repeats',
                        )
                    else:
                        require(sign == -1, 'retained exact check: sign == -1')
                        minus_poles += 1
                    power_cases += 1
    require(1 * 5 - 5 == 0, 'retained exact check: 1 * 5 - 5 == 0')
    x = 5
    for bit in (1, 1, 0) * 5:
        require(x % 2 == bit, 'retained exact check: x % 2 == bit')
        x = (3 * x - 1) // 2 if bit else x // 2
    require(x == 5, 'retained exact check: x == 5')
    out['expanding_power_integrality_cases'] = power_cases
    out['minus_three_poles_in_lift_family'] = minus_poles
    out['minus_three_positive_pole_preserved'] = True
    defect_cases = 0
    for size in range(1, 5):
        groups = {}
        for block in product((0, 1), repeat=size):
            p, C = (1, 0)
            for i, bit in enumerate(block):
                if bit:
                    p *= 3
                    C = 3 * C + 2**i
            if p > 2**size:
                groups.setdefault(sum(block), []).append((block, C))
        for odd_count, blocks in groups.items():
            p, q = (3**odd_count, 2**size)
            D = p - q
            for selected in product(blocks, repeat=3):
                word = tuple((bit for block, _ in selected for bit in block))
                x0, endpoint = literal_lift(word)
                Cref = selected[0][1]
                differences = [C - Cref for _, C in selected]
                y0, yn = (D * x0 + Cref, D * endpoint + Cref)
                require(
                    q**3 * yn
                    == p**3 * y0
                    + D
                    * sum((d * p ** (2 - j) * q**j for j, d in enumerate(differences))),
                    'retained exact check: q ** 3 * yn == p ** 3 * y0 + D * sum((d * p ** (2 - j) * q ** j for j, d in enumerate(differences)))',
                )
                first = next((j for j, d in enumerate(differences) if d), None)
                if first is not None:
                    d = abs(differences[first])
                    v_d = (d & -d).bit_length() - 1
                    v_y = (y0 & -y0).bit_length() - 1
                    require(v_d < size, 'retained exact check: v_d < size')
                    require(
                        v_y == first * size + v_d,
                        'retained exact check: v_y == first * size + v_d',
                    )
                defect_cases += 1
    out['ordered_forward_defect_cases'] = defect_cases
    memory_rows = []
    for m in (1, 2, 4, 8, 16, 32, 64):
        phase, driver = (F(32, 27), [])
        for _ in range(3 * (m + 2)):
            letter = 'V' if phase < F(9, 8) else 'U'
            driver.append(letter)
            p, q, _ = DIGITS[letter]
            phase *= F(p, q)
            require(1 <= phase < F(4, 3), 'retained exact check: 1 <= phase < F(4, 3)')
        occurrences, match = ({}, None)
        for j in range(m, len(driver)):
            factor = ''.join(driver[j - m : j + 1])
            if factor in occurrences:
                match = (occurrences[factor], j, factor)
                break
            occurrences[factor] = j
        require(match is not None, 'retained exact check: match is not None')
        first, second, factor = match
        driver = driver[: second + 1]
        corrections = [int(i == second) for i in range(len(driver))]
        P, Q, C = (1, 1, 0)
        for letter, c in zip(driver, corrections):
            p, q, digits = DIGITS[letter]
            require(c in digits, 'retained exact check: c in digits')
            P, Q, C = (p * P, q * Q, p * C + c * Q)
        x0 = -C * pow(P, -1, Q) % Q + Q
        z, actual = (x0, [])
        for letter, expected in zip(driver, corrections):
            p, q, _ = DIGITS[letter]
            nxt = native(z, letter)
            require(
                nxt is not None and nxt >= 3,
                'retained exact check: nxt is not None and nxt >= 3',
            )
            actual.append(q * nxt - p * z)
            require(
                actual[-1] == expected, 'retained exact check: actual[-1] == expected'
            )
            z = nxt
        require(
            actual[first] == 0 and actual[second] == 1,
            'retained exact check: actual[first] == 0 and actual[second] == 1',
        )
        memory_rows.append(
            {
                'past_length': m,
                'word_length': len(driver),
                'repeat_endpoints': [first, second],
                'factor': factor,
                'source_bits': x0.bit_length(),
                'source': str(x0) if m <= 4 else 'formula in checker',
            }
        )
    out['low_description_memory_counterfamilies'] = memory_rows
