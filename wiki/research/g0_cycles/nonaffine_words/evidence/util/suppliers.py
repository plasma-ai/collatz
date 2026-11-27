"""Finite conditional suppliers; no ordinary-source coverage is assumed."""

from fractions import Fraction as Q
from math import gcd

from .words import (
    canonical,
    carry,
    compositions,
    cycle,
    decode,
    primitive,
    uword,
    valuation,
)


def periodic_seed(seed, multiplier, forcing, period_limit, maximum):
    if seed <= 0 or seed >= maximum or seed % 2 == 0:
        return None
    value, word, seen = seed, [], set()
    for _ in range(period_limit):
        if value in seen or value <= 0 or value >= maximum:
            return None
        seen.add(value)
        numerator = multiplier * value + forcing
        if numerator <= 0:
            return None
        exponent = valuation(numerator)
        if exponent < 1:
            return None
        word.append(exponent)
        value = numerator // 2**exponent
        if value == seed:
            word = canonical(tuple(word))
            return word, tuple(map(int, cycle(word, multiplier, forcing)))
    return None


def adaptive(source, multiplier, forcing, height=8, shifts=2, p=7, q=9):
    xs = cycle(source, multiplier, forcing)
    if min(xs) <= 0 or gcd(abs(forcing), 6) != 1:
        return None, 0
    if any(x.denominator != 1 for x in xs):
        raise ValueError('adaptive input must be one entire integer source')
    xs = tuple(map(int, xs))
    maximum, length = max(xs), len(primitive(source))
    modulus = 2 * abs(forcing)
    options, cache = [], {}
    for x in xs:
        choices = {}
        for h in range(height + 1):
            denominator = q * 2**h
            residue = (
                p * x * pow(denominator, -1, abs(forcing)) % abs(forcing)
                if abs(forcing) > 1
                else 0
            )
            if residue % 2 == 0:
                residue += abs(forcing)
            ideal = Q(p * x, denominator)
            index = (ideal - residue) // modulus
            base = min(
                (residue + modulus * index, residue + modulus * (index + 1)),
                key=lambda value: (abs(value - ideal), value),
            )
            for shift in range(-shifts, shifts + 1):
                y = base + modulus * shift
                if y not in cache:
                    cache[y] = periodic_seed(y, multiplier, forcing, length, maximum)
                target = cache[y]
                if target is None or len(target[0]) == 1:
                    continue
                target_word, _ = target
                c = (denominator * y - p * x) // forcing
                state = (h, c, y)
                phase = choices.setdefault(target_word, {})
                if y not in phase or (h, abs(c), c) < (
                    phase[y][0],
                    abs(phase[y][1]),
                    phase[y][1],
                ):
                    phase[y] = state
        options.append(choices)
    common = set(options[0])
    for choices in options[1:]:
        common.intersection_update(choices)
    order = sorted(
        common,
        key=lambda word: (len(word), max(cycle(word, multiplier, forcing)), word),
    )
    for target in order:
        orbit = tuple(map(int, cycle(target, multiplier, forcing)))
        lap = len(target)
        for initial in range(lap):
            paths = {0: ()}
            for index, phase in enumerate(options):
                following = {}
                for advances, path in paths.items():
                    y = orbit[(initial + advances) % lap]
                    state = phase[target].get(y)
                    if state is None:
                        continue
                    for clock in (0, 1):
                        total = advances + clock
                        if total <= lap and total + len(xs) - index - 1 >= lap:
                            following.setdefault(total, path + (state + (clock,),))
                paths = following
                if not paths:
                    break
            if lap in paths:
                return (target, orbit, paths[lap]), len(common)
    return None, len(common)


def translation_path(labels, fixed_states=None):
    """Exhaust all positive, pointwise contracting odd translations at slope 5/6."""
    largest = max(range(len(labels)), key=lambda index: labels[index])
    labels = labels[largest + 1 :] + labels[: largest + 1]
    blocks = [uword(r) for r in labels]
    source = sum(blocks, ())
    xs = cycle(source)
    if min(xs) <= 0:
        raise ValueError('positive translation test source required')
    candidates, index = [], 0
    for block in blocks:
        x = xs[index]
        if fixed_states is None:
            low = int((-5 * x) // 1 + 1)
            high = (x.numerator - 1) // x.denominator
            candidates.append(tuple(b for b in range(low, high + 1) if b % 2))
        else:
            candidates.append(tuple(fixed_states))
        index += len(block)
    rows = [(len(block), sum(block), carry(block)) for block in blocks]
    targets = [
        tuple((carry(v), v) for v in compositions(total, length))
        for length, total, _ in rows[:-1]
    ]
    for start in candidates[0]:
        paths = {start: ()}
        for index, (length, total, c) in enumerate(rows[:-1]):
            following = {}
            allowed = set(candidates[index + 1])
            for b, path in paths.items():
                for cv, target in targets[index]:
                    numerator = 3**length * b + 6 * cv - 5 * c
                    if numerator % 2**total == 0:
                        next_b = numerator // 2**total
                        if next_b in allowed:
                            following.setdefault(next_b, path + ((b, next_b, target),))
            paths = following
            if not paths:
                break
        length, total, c = rows[-1]
        for b, path in paths.items():
            cv = Q(2**total * start - 3**length * b + 5 * c, 6)
            target = decode(cv, length, total)
            if target is not None:
                return path + ((b, start, target),)
    return None
