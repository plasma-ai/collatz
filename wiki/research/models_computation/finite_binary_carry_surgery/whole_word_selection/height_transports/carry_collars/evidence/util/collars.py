"""Literal all-scale carry decisions and integral return certificates."""

from collections import Counter
from fractions import Fraction as Q

from .bridge import arithmetic as a
from .bridge import require


def valuation(n):
    require(isinstance(n, int) and n > 0, 'valuation requires a positive integer')
    return (n & -n).bit_length() - 1


def source_rows(start, offset, multiplier=3):
    require(multiplier >= 3 and multiplier % 2 == offset % 2 == 1)
    require(offset > -multiplier)
    phases = a.cycle(start, offset, multiplier)
    maximum = max(n for n in phases if n % 2)
    phases = a.cycle(maximum, offset, multiplier)
    positions = [j for j, n in enumerate(phases) if n % 2]
    odds = [phases[j] for j in positions]
    gaps = [(positions[(j + 1) % len(positions)] - t) % len(phases)
            or len(phases) for j, t in enumerate(positions)]
    require(sum(gaps) == len(phases), 'incomplete source word')
    require(all(2**gap * odds[(j + 1) % len(odds)] == multiplier * n + offset
                for j, (n, gap) in enumerate(zip(odds, gaps))), 'source identity')
    return phases, odds, gaps


def reconstruct(loop, phases, odds, gaps, offset, multiplier, carry_unit):
    """Verify every row, phase, cap, slope and the entire affine divisor."""
    require(loop and len(loop) % len(odds) == 0, 'incomplete source laps')
    target_gaps = [valuation(multiplier * row[1] + offset) for row in loop]
    word = ''.join('1' + '0' * (gap - 1) for gap in target_gaps)
    values, native = a.labels(word, offset, multiplier)
    require(native and min(values) > 0, 'non-native output')
    require(max(values) < max(phases), 'complete cap fails')
    require(len(word) * len(odds) == len(phases) * len(loop), 'slope mismatch')
    require([int(n) for bit, n in zip(word, values) if bit == '1']
            == [row[1] for row in loop], 'odd labels mismatch')
    aa, numerator, denominator = a.affine(word, multiplier)
    require((denominator - aa) * loop[0][1] == offset * numerator,
            'full affine divisor fails')
    scale_exponent = max(0, 1 - min(row[2] for row in loop))
    scale = 2**scale_exponent
    carries = [scale * row[3] for row in loop]
    powers = [a.two(scale_exponent + row[2] - 1) for row in loop]
    require(all(n.denominator == 1 for n in carries + powers),
            'integral scale not sufficient')
    for i, (j, y, _, _) in enumerate(loop):
        following = (i + 1) % len(loop)
        require(scale * odds[j] - carry_unit * carries[i] == 2 * powers[i] * y,
                'ordinary phase certificate')
        require(offset * scale + carry_unit * (multiplier * carries[i]
                - 2**gaps[j] * carries[following]) == 2 * offset * powers[i],
                'integral transition certificate')
    primitive = a.cycle(loop[0][1], offset, multiplier)
    return dict(word=word, phases=list(map(int, values)),
                type=[len(primitive), sum(n % 2 for n in primitive)],
                minimum=min(primitive), maximum=max(primitive),
                source_laps=len(loop) // len(odds), scale_exponent=scale_exponent,
                carry_rows=[[j, y, e, str(c)] for j, y, e, c in loop],
                integral_carries=list(map(int, carries)), powers=list(map(int, powers)))


def candidate(phases, odds, gaps, offset, multiplier, radius, seed,
              physical=True):
    """Decide one seed, with no arbitrary time, winding or scale cutoff."""
    maximum, count = odds[0], len(odds)
    carry_unit = 1 if physical else offset
    require(isinstance(radius, int) and radius >= 0 and abs(seed) <= radius)
    require(maximum == max(odds) and maximum > 2 * abs(carry_unit) * radius)
    difference = maximum - carry_unit * seed
    exponent = valuation(difference)
    y = difference // 2**exponent
    j, seen, rows = 0, {}, []
    while True:
        carry = (odds[j] - a.two(exponent) * y) / carry_unit
        if abs(carry) > radius:
            return 'collar_exit', dict(seed=seed, at=len(rows))
        if not 0 < y < maximum:
            return 'odd_cap', dict(seed=seed, at=len(rows))
        pair = (j, y)
        if pair in seen:
            first, old_exponent = seen[pair]
            if exponent != old_exponent:
                return 'nonzero_winding', dict(seed=seed, at=len(rows),
                                              difference=exponent - old_exponent)
            cert = reconstruct(rows[first:], phases, odds, gaps, offset,
                               multiplier, carry_unit)
            return 'success', dict(seed=seed, transient=first,
                                   physical_carry=physical, **cert)
        require(len(seen) < count * (maximum - 1) // 2, 'finite-pair bound failed')
        seen[pair] = (len(rows), exponent)
        rows.append((j, y, exponent, carry))
        numerator = multiplier * y + offset
        require(numerator > 0 and numerator % 2 == 0, 'invalid odd numerator')
        target_gap = valuation(numerator)
        y = numerator // 2**target_gap
        exponent += target_gap - gaps[j]
        j = (j + 1) % count


def select(offset, start, multiplier=3):
    """Only the ordinary source cycle is an input to this constructor."""
    phases, odds, gaps = source_rows(start, offset, multiplier)
    radius = min(min(odds) - 1, (max(odds) - 1) // 2)
    counts = Counter()
    for magnitude in range(radius + 1):
        for seed in ((0,) if magnitude == 0 else (magnitude, -magnitude)):
            outcome, certificate = candidate(phases, odds, gaps, offset,
                                              multiplier, radius, seed)
            counts[outcome] += 1
            if outcome == 'success':
                return dict(radius=radius, counts=dict(counts),
                            attempts=sum(counts.values()), certificate=certificate)
    return dict(radius=radius, counts=dict(counts), attempts=sum(counts.values()))
