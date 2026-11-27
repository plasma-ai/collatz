"""Recompute complete cyclic offset intervals, exact word tests and controls."""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations, pairwise

from tools import Checker, evidence_parser

CHECK = None
GUARDS = {
    'mixed': (1, 0, 2, 1, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1),
    'rejected': (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1),
    'long_zero': (2,) * 127 + (0,) * 52,
}


def require(condition: bool, message: str) -> None:
    """Enforce a check even when assertions are disabled."""
    if CHECK is not None:
        CHECK.check(message, bool(condition))
    if not condition:
        raise ValueError(message)


def rho(word: tuple[int, ...]) -> int:
    """Return the exact unit-forcing numerator."""
    numerator = total = 0
    for exponent in word:
        numerator = 3 * numerator + 2**total
        total += exponent
    return numerator


def valuation(number: int) -> int:
    """Return the two-valuation of a nonzero integer."""
    require(number != 0, 'zero has no finite two-valuation')
    return (abs(number) & -abs(number)).bit_length() - 1


def decode(numerator: int, length: int, total: int) -> tuple[int, ...] | None:
    """Recover a positive exponent word, or reject the numerator."""
    if numerator <= 0 or length < 1 or total < length:
        return None
    output = []
    for left in range(length, 1, -1):
        remainder = numerator - 3 ** (left - 1)
        if remainder <= 0:
            return None
        exponent = (remainder & -remainder).bit_length() - 1
        if exponent < 1:
            return None
        output.append(exponent)
        numerator = remainder >> exponent
    last = total - sum(output)
    return (*output, last) if numerator == 1 and last >= 1 else None


def numerator_bounds(length: int, total: int) -> tuple[int, int]:
    """Return the attained smallest and largest composition numerators."""
    return (
        3**length - 2**length,
        3 ** (length - 1)
        + 2 ** (total - length + 1) * (3 ** (length - 1) - 2 ** (length - 1)),
    )


def odd_ceil(value: F) -> int:
    """Round up to the odd integer lattice."""
    result = -((-value.numerator) // value.denominator)
    return result if result % 2 else result + 1


def odd_floor(value: F) -> int:
    """Round down to the odd integer lattice."""
    result = value.numerator // value.denominator
    return result if result % 2 else result - 1


def source_data(labels: tuple[int, ...]) -> tuple[list[dict], F]:
    """Reconstruct one exact rational source and all nonzero cuts."""
    word = tuple(e for s in labels for e in (1,) * s + (2, 2))
    delta = 2 ** sum(word) - 3 ** len(word)
    require(
        delta > 0 and any(labels), 'source needs positive conductor and a nonzero label'
    )
    initial = F(rho(word), delta)
    x = initial
    boundaries, physical = [], []
    for s in labels:
        boundaries.append((x - 1) / 18)
        for exponent in (1,) * s + (2, 2):
            physical.append(x)
            x = (3 * x + 1) / 2**exponent
    require(x == initial, 'rational source did not close')
    cuts = [i for i, s in enumerate(labels) if s]
    rows = []
    for j, i in enumerate(cuts):
        lp = (i - cuts[j - 1] - 1) % len(labels)
        ln = (cuts[(j + 1) % len(cuts)] - i - 1) % len(labels)
        s = labels[i]
        rows.append({'s': s, 'lp': lp, 'ln': ln, 'w': boundaries[i]})
    return rows, min(physical)


def make_rows(
    labels: tuple[int, ...],
    slope: int = 29,
    group_size: int = 1,
    rotation: int = 0,
    zero_clock: bool = False,
) -> list[dict]:
    """Form fixed consecutive groups, retaining their exact source forcing."""
    base, _ = source_data(labels)
    base = base[rotation:] + base[:rotation]
    result = []
    for begin in range(0, len(base), group_size):
        chunk = base[begin : begin + group_size]
        length = total = numerator = 0
        for row in chunk:
            k = row['s'] + 2 + 2 * row['ln']
            a = row['s'] + 4 + 4 * row['ln']
            n = 9 ** row['ln'] * (1 if row['s'] == 1 else 5)
            numerator = 3**k * numerator + 2**total * n
            length += k
            total += a
        lp = 0 if zero_clock else chunk[0]['lp']
        ln = 0 if zero_clock else chunk[-1]['ln']
        k, a = length - ln, total - ln
        require(
            numerator % 3**ln == 0, 'source forcing lacks the terminal clock factor'
        )
        low, high = numerator_bounds(k, a)
        result.append(
            {
                'P': 3 ** (length - ln + lp),
                'Q': 2**total,
                'c': -(2**a) + 3**k + slope * (numerator // 3**ln),
                'low': low,
                'high': high,
                'k': k,
                'a': a,
                'lp': lp,
                'ln': ln,
                'w': chunk[0]['w'],
                'slope': slope,
            }
        )
    return result


def envelopes(rows: list[dict]) -> list[tuple[F, F]]:
    """Compute attained relaxed cyclic bounds, without a chosen offset cutoff."""
    ratio = F(1)
    low = high = F(0)
    for row in rows:
        gain = F(row['P'], row['Q'])
        ratio *= gain
        low = gain * low + F(row['low'] - row['c'], row['Q'])
        high = gain * high + F(row['high'] - row['c'], row['Q'])
    require(0 < ratio < 1, 'source return is not a strict contraction')
    low, high = low / (1 - ratio), high / (1 - ratio)
    bounds = []
    for row in rows:
        bounds.append((low, high))
        low = (row['P'] * low + row['low'] - row['c']) / row['Q']
        high = (row['P'] * high + row['high'] - row['c']) / row['Q']
    require(bounds[0] == (low, high), 'extremal envelopes failed to close')
    return bounds


def successor(row: dict, q: int) -> tuple[int, tuple[int, ...]] | None:
    """Exhaust the full odd output interval and decode its literal candidates."""
    low = F(row['P'] * q + row['low'] - row['c'], row['Q'])
    high = F(row['P'] * q + row['high'] - row['c'], row['Q'])
    choices = []
    for qp in range(odd_ceil(low), odd_floor(high) + 1, 2):
        numerator = row['Q'] * qp - row['P'] * q + row['c']
        word = decode(numerator, row['k'], row['a'])
        if word is not None:
            choices.append((qp, word + (1,) * row['ln']))
    require(len(choices) <= 1, 'two literal words have the same exact odd input clock')
    return choices[0] if choices else None


def complete_test(rows: list[dict]) -> dict:
    """Build the complete one-lap return and exclude every powered cycle."""
    bounds = envelopes(rows)
    intervals = [(odd_ceil(a), odd_floor(b)) for a, b in bounds]
    counts = [max(0, (b - a) // 2 + 1) for a, b in intervals]
    anchor = min(range(len(rows)), key=lambda i: counts[i])
    low, high = intervals[anchor]
    rotated = rows[anchor:] + rows[:anchor]
    transitions = {}
    for initial in range(low, high + 1, 2):
        current = initial
        for i, row in enumerate(rotated):
            y = row['slope'] * row['w'] + 3 ** row['lp'] * current - 1
            if y <= 0:
                break
            chosen = successor(row, current)
            if chosen is None:
                break
            qp, word = chosen
            for exponent in word:
                y = (3 * y + 1) / 2**exponent
            nxt = rotated[(i + 1) % len(rotated)]
            require(
                y == nxt['slope'] * nxt['w'] + 3 ** nxt['lp'] * qp - 1,
                'decoded target missed the next shared boundary',
            )
            current = qp
        else:
            if low <= current <= high:
                transitions[initial] = current
    completed = set()
    cycles = 0
    for initial in transitions:
        if initial in completed:
            continue
        path = set()
        current = initial
        while (
            current in transitions and current not in completed and current not in path
        ):
            path.add(current)
            current = transitions[current]
        cycles += current in path
        completed.update(path)
    require(cycles == 0, 'the claimed rational guard has a closed offset assignment')
    return {
        'anchor': anchor,
        'candidate_count': counts[anchor],
        'odd_bounds': [low, high],
        'exact_bounds': [str(v) for v in bounds[anchor]],
        'return_edges': len(transitions),
        'cycles': cycles,
    }


def numerator_tests() -> None:
    """Check extremizers and the decoder on complete small composition families."""
    for total in range(3, 11):
        for length in range(2, min(total, 6) + 1):
            values = []
            for cuts in combinations(range(1, total), length - 1):
                ends = (0, *cuts, total)
                word = tuple(b - a for a, b in pairwise(ends))
                number = rho(word)
                require(
                    decode(number, length, total) == word, 'exact word decoder failed'
                )
                values.append(number)
            require(
                (min(values), max(values)) == numerator_bounds(length, total),
                'composition extrema failed',
            )
    for s in (1, 2):
        for length in range(65):
            k, a = s + 2 + length, s + 4 + 3 * length
            low, high = numerator_bounds(k, a)
            require(
                F(high - low, 2 ** (s + 4 + 4 * length)) < 2,
                'odd-successor width is not below two',
            )


def ordinary_path(labels: tuple[int, ...]) -> list[int]:
    """Construct and replay a finite ordinary window, without asserting closure."""
    length = total = numerator = 0
    for s in labels:
        numerator = 3 ** (s + 2) * numerator + (0, 1, 5)[s] * 2**total
        length += s + 2
        total += s + 4
    w = (-numerator * pow(3**length, -1, 2**total)) % 2**total
    while w < 2:
        w += 2**total
    values = [w]
    for s in labels:
        x = 18 * w + 1
        for exponent in (1,) * s + (2, 2):
            n = 3 * x + 1
            require(
                valuation(n) == exponent, 'ordinary source has a different valuation'
            )
            x = n // 2**exponent
        w = (x - 1) // 18
        require(x == 18 * w + 1 and w >= 2, 'ordinary boundary reconstruction failed')
        values.append(w)
    return values


def ordinary_tests() -> list[dict]:
    """Check the rotation, its integer gauge, and exact neighboring holes."""
    receipts = []
    for labels, expected in (
        ((1, 0, 1, 1), [173037, 146000, 82125, 69293, 58466]),
        ((1, 0, 1, 2), [664557, 560720, 315405, 266123, 336812]),
    ):
        values = ordinary_path(labels)
        require(values == expected, 'ordinary fixture differs')
        w, wn = values[2:4]
        q0, q1 = (-2 * w + 3) // 3, 3 - 2 * wn
        require(
            3 * q0 == -2 * w + 3 and q0 % 2 and q1 % 2, 'rotation is not odd integral'
        )
        require(32 * q1 - 81 * q0 + 24 == 37, 'rotation numerator failed')
        following = labels[-1]
        grouped_k, grouped_a = following + 5, following + 9
        grouped_forcing = 3 ** (following + 2) + 32 * (1 if following == 1 else 5)
        grouped_low, grouped_high = numerator_bounds(grouped_k, grouped_a)
        grouped_row = {
            'P': 3 ** (grouped_k + 1),
            'Q': 2**grouped_a,
            'c': -(2**grouped_a) + 3**grouped_k + 29 * grouped_forcing,
            'low': grouped_low,
            'high': grouped_high,
            'k': grouped_k,
            'a': grouped_a,
            'lp': 1,
            'ln': 0,
            'w': F(w),
            'slope': 29,
        }
        for z, expected_candidates in (
            (-2, [(-5, 41, None)]),
            (-1, []),
            (1, []),
            (2, [(5, 33, None)]),
            (4, [(10, 29, (2, 1, 2))]),
        ):
            low, high = F(19 - 37 + 162 * z, 64), F(49 - 37 + 162 * z, 64)
            start, end = (
                -((-low.numerator) // low.denominator),
                high.numerator // high.denominator,
            )
            candidates = [
                (v, 37 + 64 * v - 162 * z, decode(37 + 64 * v - 162 * z, 3, 5))
                for v in range(start, end + 1)
            ]
            require(
                candidates == expected_candidates,
                'ordinary displacement certificate failed',
            )
            q = q0 + 2 * z
            y = 29 * w + 3 * q - 1
            require(y > 0 and y % 2, 'displacement is not a positive ordinary input')
            require(
                successor(grouped_row, q) is None,
                'the stated ordinary two-return repair has a literal output',
            )
            for slope in range(1, 30, 2):
                qc = q + (29 - slope) * (w // 3)
                require(
                    qc % 2 and slope * w + 3 * qc - 1 == y,
                    'odd slope changed the target',
                )
        receipts.append({'labels': labels, 'ordinary_w': values})
    return receipts


def native_controls() -> int:
    """Keep the signed and multiplier-five native periodic orbits intact."""
    controls = (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    )
    for multiplier, forcing, initial in controls:
        x, seen = initial, set()
        for _ in range(1000):
            require(x not in seen and x % 2, 'native odd orbit repeated prematurely')
            seen.add(x)
            n = multiplier * x + forcing
            e = valuation(n)
            require(e >= 1, 'native orbit has an invalid odd branch')
            x = n // 2**e
            if x == initial:
                break
        else:
            raise ValueError('native control did not close')
    return len(controls)


def main() -> int:
    """Run the complete finite checks and return a failing status on any defect."""
    global CHECK
    evidence_parser(__doc__, quick=False).parse_args()
    CHECK = Checker(quiet=True)
    numerator_tests()
    primary = {}
    slopes = 0
    for name, labels in GUARDS.items():
        base_rows = make_rows(labels)
        primary[name] = complete_test(base_rows)
        expected = {'mixed': 65, 'rejected': 49, 'long_zero': 0}[name]
        require(
            primary[name]['candidate_count'] == expected, 'complete anchor size changed'
        )
        base_bounds = envelopes(base_rows)
        for slope in range(1, 18, 2):
            changed = make_rows(labels, slope)
            complete_test(changed)
            for row, (a, b), (ac, bc) in zip(
                base_rows, base_bounds, envelopes(changed)
            ):
                shift = (29 - slope) * row['w'] / 3 ** row['lp']
                require(
                    (a + shift, b + shift) == (ac, bc), 'real envelope gauge failed'
                )
            slopes += 1
    grouped = 0
    canonical = {}
    for name in ('mixed', 'rejected'):
        labels = GUARDS[name]
        canonical[name] = complete_test(make_rows(labels, zero_clock=True))
        require(
            canonical[name]['candidate_count'] == {'mixed': 154, 'rejected': 153}[name],
            'canonical clock-zero anchor size changed',
        )
        for size in (2, 3):
            for rotation in range(sum(s > 0 for s in labels)):
                complete_test(make_rows(labels, group_size=size, rotation=rotation))
                grouped += 1
    ordinary = ordinary_tests()
    print(
        json.dumps(
            {
                'primary': primary,
                'small_slope_tests': slopes,
                'grouped_tests': grouped,
                'canonical_zero_clock': canonical,
                'ordinary_windows': ordinary,
                'native_controls': native_controls(),
            },
            indent=2,
        )
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
