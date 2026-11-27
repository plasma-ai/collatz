"""Complete factor closures and exact integer source-row recombination."""

from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence
from fractions import Fraction
from math import gcd

from tools import Checker

from .block_extraction import cycles_below, orbit, phases, require


def canonical(cycle: list[int]) -> tuple[int, ...]:
    """Rotate an integer cycle to its minimum."""
    j = cycle.index(min(cycle))
    return tuple(cycle[j:] + cycle[:j])


def extract(
    source: list[int], offset: int
) -> tuple[
    int, int, int | None, dict[tuple[int, ...], tuple[int, int, tuple[int, ...]]]
]:
    """Exhaust factor closures at the proved dyadic length bound."""
    maximum, p = (max(source), len(source))
    height = (maximum - 1).bit_length() - 1
    hits = {}
    real = 0
    min_conductor = None
    for start in range(p):
        a, b, q = (1, 0, 1)
        word = ()
        for length in range(1, height + 1):
            bit = source[(start + length - 1) % p] & 1
            a, b, q = ((1 + 2 * bit) * a, (1 + 2 * bit) * b + offset * bit * q, q * 2)
            word += (bit,)
            d = q - a
            if d <= 0 or b == 0 or 2 * sum(word) <= length:
                continue
            x = Fraction(b, d)
            values = phases(word, offset)
            require(values[0] == x, 'independent arc numerator')
            if max(values) >= maximum:
                continue
            real += 1
            conductor = x.denominator
            min_conductor = (
                conductor if min_conductor is None else min(min_conductor, conductor)
            )
            if conductor == 1:
                cycle = canonical(orbit(offset, int(x)))
                require(
                    max(cycle) < maximum and 2 * sum(v & 1 for v in cycle) > len(cycle),
                    'arc output',
                )
                require((source[start] - int(x)) % q == 0, 'dyadic source gap')
                hits.setdefault(cycle, (start, length, word))
    return (height, real, min_conductor, hits)


def graph_cycles(states: Collection[int], offset: int) -> list[tuple[int, ...]]:
    """Find every cycle in the prescribed finite integer state set."""
    done, answer = (set(), [])
    for start in sorted(states):
        if start in done:
            continue
        path, position = ([], {})
        value = start
        while value in states and value not in done:
            position[value] = len(path)
            path.append(value)
            done.add(value)
            value = value // 2 if value % 2 == 0 else (3 * value + offset) // 2
        if value in position:
            answer.append(canonical(path[position[value] :]))
    return sorted(answer, key=max)


def mean_states(source: list[int], bound: int) -> dict[int, tuple[int, int, int, int]]:
    """Construct all positive homogeneous means at the denominator bound."""
    answer = {}
    for j, x in enumerate(source):
        for z in source[j + 1 :]:
            if (x - z) % 2:
                continue
            for denominator in range(2, bound + 1):
                for numerator in range(1, denominator):
                    if gcd(numerator, denominator) != 1:
                        continue
                    total = numerator * x + (denominator - numerator) * z
                    if total % denominator:
                        continue
                    value = total // denominator
                    if value % 2 != x % 2:
                        continue
                    require(min(source) < value < max(source), 'strict complete height')
                    answer.setdefault(value, (x, z, numerator, denominator))
    return answer


def saturated_states(source: list[int]) -> set[int]:
    """Construct the exact positive-convex saturation by parity intervals."""
    states = set()
    for bit in (0, 1):
        values = [x for x in source if x % 2 == bit]
        if len(values) >= 2:
            states.update(range(min(values) + 2, max(values), 2))
    return states


def cheapest_mean(source: list[int], value: int) -> tuple[int, int, int, int]:
    """Minimize the reduced denominator over positive source-pair representations."""
    choices = []
    for x in source:
        if x % 2 != value % 2 or x >= value:
            continue
        for z in source:
            if z % 2 != value % 2 or z <= value:
                continue
            alpha = Fraction(z - value, z - x)
            choices.append((alpha.denominator, x, z, alpha.numerator))
    require(choices, 'saturated mean has a representation')
    denominator, x, z, numerator = min(choices)
    return (x, z, numerator, denominator)


def verify_mean_cycle(
    cycle: Sequence[int], source: list[int], offset: int
) -> list[tuple[int, int, int, int, int]]:
    """Check every integer mean and literal transition of a supplied cycle."""
    certificates = []
    for i, y in enumerate(cycle):
        x, z, a, d = cheapest_mean(source, y)
        require(
            0 < a < d and a * x + (d - a) * z == d * y, 'convex integer certificate'
        )
        require(x % 2 == z % 2 == y % 2, 'homogeneous parity')
        tx = x // 2 if x % 2 == 0 else (3 * x + offset) // 2
        tz = z // 2 if z % 2 == 0 else (3 * z + offset) // 2
        require(
            a * tx + (d - a) * tz == d * cycle[(i + 1) % len(cycle)],
            'literal mean transition',
        )
        certificates.append((y, x, z, a, d))
    return certificates


def factor_and_convex_checks() -> None:
    """Check the complete factor and convex classes of the stated fixtures."""
    expected = {
        (1, 1): (0, 0, None, []),
        (5, 19): (6, 0, None, []),
        (5, 23): (5, 0, None, []),
        (13, 131): (11, 29, 1, [(259, 1364, 8), (319, 842, 8)]),
        (55, 209): (9, 5, 47, []),
        (119, 125): (11, 49, 5, []),
        (283, 821): (15, 209, 5, []),
        (71, 3985): (15, 98, 5, []),
        (149, 667): (13, 121, 5, []),
        (991, 6481): (15, 188, 5, []),
        (13085, 82463): (17, 74, 1, [(49723, 198892, 5), (60191, 151786, 5)]),
    }
    fixtures = [
        (1, 1),
        (5, 19),
        (5, 23),
        (13, 131),
        (55, 209),
        (119, 125),
        (283, 821),
        (71, 3985),
        (149, 667),
        (991, 6481),
        (13085, 82463),
    ]
    for offset, initial in fixtures:
        source = orbit(offset, initial)
        maximum = max(source)
        h, real, min_den, arcs = extract(source, offset)
        require(
            (h, real, min_den, sorted((min(c), max(c), len(c)) for c in arcs))
            == expected[offset, initial],
            'complete factor table',
        )
        means = mean_states(source, 31)
        cycles = graph_cycles(means, offset)
        for cycle in cycles:
            verify_mean_cycle(cycle, source, offset)
        full_cycles = (
            graph_cycles(saturated_states(source), offset) if maximum <= 100000 else []
        )
        if offset == 283:
            require(not full_cycles, 'complete convex failure at offset 283')
        if offset == 13:
            require(
                len(full_cycles) == 7 and all(len(c) == 8 for c in full_cycles),
                'complete offset-13 convex cycle count',
            )
        if offset == 119:
            require(
                [(min(c), max(c), len(c)) for c in full_cycles] == [(161, 1960, 31)],
                'complete offset-119 convex cycle list',
            )
        if offset in (5, 119) and full_cycles:
            for cycle in full_cycles:
                cert = verify_mean_cycle(cycle, source, offset)
                require(
                    max(r[-1] for r in cert) == {5: 19, 119: 273}[offset],
                    'exact first convex denominator',
                )
        if offset in (71, 149, 991) or (offset == 5 and initial == 23):
            require(
                not arcs and (not cycles) and (not full_cycles),
                'least-source controls give no false descent',
            )
        if (offset, initial) == (5, 19):
            require(
                not arcs and any(min(c) == 23 for c in cycles),
                'mean repair strictly exceeds all arc extractions',
            )
        if (offset, initial) == (119, 125):
            require(not arcs, '119 complete arc failure')


def means(
    source: list[int], bound: int = 31, coefficient_limit: int = 1
) -> dict[int, tuple[int, int, int, int]]:
    """Construct cap-valid signed means in the prescribed coefficient range."""
    maximum = max(source)
    result = {}
    for j, x in enumerate(source):
        for z in source[j + 1 :]:
            if x % 2 != z % 2:
                continue
            for d in range(1, bound + 1):
                for a in range(-coefficient_limit * d, (coefficient_limit + 1) * d + 1):
                    if a in (0, d) or gcd(a, d) != 1:
                        continue
                    total = a * x + (d - a) * z
                    if total % d:
                        continue
                    y = total // d
                    if 0 < y < maximum and y % 2 == x % 2:
                        result.setdefault(y, (x, z, a, d))
    return result


def cycles(
    states: Collection[int], multiplier: int, offset: int
) -> list[tuple[int, ...]]:
    """Find every literal native-map cycle in the finite state set."""
    seen, answer = (set(), [])
    for start in sorted(states):
        if start in seen:
            continue
        path, index = ([], {})
        x = start
        while x in states and x not in seen:
            index[x] = len(path)
            path.append(x)
            seen.add(x)
            x = x // 2 if x % 2 == 0 else (multiplier * x + offset) // 2
        if x in index:
            answer.append(canonical(path[index[x] :]))
    return sorted(answer, key=max)


def verify(
    cycle: Sequence[int],
    states: Mapping[int, tuple[int, int, int, int]],
    multiplier: int,
    offset: int,
) -> None:
    """Check all signed certificates without changing the literal injection."""
    for i, y in enumerate(cycle):
        x, z, a, d = states[y]
        require(a * x + (d - a) * z == d * y, 'integer affine mean')
        require(x % 2 == z % 2 == y % 2, 'same actual parity')
        tx = x // 2 if x % 2 == 0 else (multiplier * x + offset) // 2
        tz = z // 2 if z % 2 == 0 else (multiplier * z + offset) // 2
        require(
            a * tx + (d - a) * tz == d * cycle[(i + 1) % len(cycle)],
            'unit source injection preserved',
        )


def cheapest_affine(
    source: list[int], y: int, limit: int = 2
) -> tuple[int, int, int, int] | None:
    """Minimize the denominator over every admissible signed source pair."""
    choices = []
    for x in source:
        if x % 2 != y % 2:
            continue
        for z in source:
            if z <= x or z % 2 != y % 2:
                continue
            alpha = Fraction(z - y, z - x)
            if alpha in (0, 1) or not -limit <= alpha <= 1 + limit:
                continue
            choices.append(
                (alpha.denominator, abs(alpha.numerator), x, z, alpha.numerator)
            )
    if not choices:
        return None
    d, _, x, z, a = min(choices)
    return (x, z, a, d)


def signed_checks() -> None:
    """Check adaptive thresholds, native cycles and the stationary obstruction."""
    fixtures = [
        (3, 5, 19),
        (3, 5, 23),
        (3, 13, 131),
        (3, 55, 209),
        (3, 119, 125),
        (3, 283, 821),
        (3, 149, 667),
        (3, 991, 6481),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
    ]
    for multiplier, offset, initial in fixtures:
        source = orbit(offset, initial, multiplier)
        states = means(source, 31, 2)
        outputs = cycles(states, multiplier, offset)
        for cycle in outputs:
            verify(cycle, states, multiplier, offset)
        heavy = [c for c in outputs if 2 * sum(x & 1 for x in c) > len(c)]
        if (multiplier, offset, initial) == (3, 283, 821):
            require(
                not heavy, 'complete denominator-31 signed class fails at offset 283'
            )
        if multiplier == 3 and offset in (119, 283):
            candidates = []
            for cycle in cycles_below(offset, max(source)):
                if 2 * sum(x & 1 for x in cycle) <= len(cycle):
                    continue
                representations = {y: cheapest_affine(source, y) for y in cycle}
                if any(r is None for r in representations.values()):
                    continue
                verify(cycle, representations, multiplier, offset)
                threshold = max(r[-1] for r in representations.values())
                candidates.append((threshold, cycle, representations))
            candidates.sort(key=lambda rec: rec[0])
            require(
                candidates,
                'adaptive signed repair reaches an actual smaller heavy cycle',
            )
            threshold, cycle, representations = candidates[0]
            require(
                threshold == {119: 91, 283: 81}[offset],
                'exact first signed denominator',
            )
            require(
                (len(cycle), sum(y & 1 for y in cycle))
                == {119: (31, 18), 283: (89, 51)}[offset],
                'adaptive output type',
            )
        if offset in (149, 991) or (offset == 5 and initial == 23):
            require(not heavy, 'no false least-source heavy output')
    source = orbit(5, 19)
    source_average = Fraction(sum(source), len(source))
    smaller = cycles_below(5, max(source))
    averages = [Fraction(sum(c), len(c)) for c in smaller]
    require(source_average == Fraction(213, 5), 'source average')
    require(
        max(averages) == Fraction(193, 5) < source_average,
        'stationary first-moment obstruction',
    )


def run_checks(checker: Checker) -> None:
    """Run the complete declared source-row reconstruction evidence."""
    factor_and_convex_checks()
    signed_checks()
    checker.check(
        'complete factor bounds, convex saturation, signed thresholds and flow obstruction',
        True,
    )
