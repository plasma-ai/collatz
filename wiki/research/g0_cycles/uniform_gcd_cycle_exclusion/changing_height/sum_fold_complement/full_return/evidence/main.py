"""Exact local lifts, finite-graph controls, and first-large-event certificates.

Run from the repository root with uv run --no-sync python <this path>.
Default checks all sections, including every odd d in [5,100000] prime to 3.
--quick restricts that denominator range to [5,20000]; other checks are unchanged.
Arithmetic is Python integers and Fraction. No scratch inputs or saved outputs
are consumed. The evidence index states the mathematical scope and limitations.
"""

from __future__ import annotations

import sys
from fractions import Fraction as Q
from math import prod
from pathlib import Path
from random import Random

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'evidence' / 'util'))
from exact_tools import primitive, source, v2

checker = Checker(quiet=True)


def need(name: str, condition: bool) -> None:
    """Record an obligation and stop its section on failure."""
    if not checker.check(name, condition):
        raise RuntimeError(name)


def phases(
    alpha: list[int], reversals: set[int], height: int
) -> tuple[list[tuple[Q, Q, Q, Q]], list[int], int, int]:
    """Reconstruct both original source phases and their two coordinates."""
    word, signs, xs, ys, dsum, ddiff = source(alpha, reversals, height)
    power = 1 << height
    result = []
    for sign, x, y in zip(signs, xs, ys):
        x, y = Q(x, dsum * ddiff), Q(y, dsum * ddiff)
        large, small = (x, y) if sign > 0 else (y, x)
        result.append(
            (large, small, (large + power * small) / (power + 1), large - power * small)
        )
    return result, word, dsum, ddiff


def local_lifts() -> None:
    """Verify the fixed local difference path and three exact sum lifts."""
    height, delta, denom = 37, 1777, 616318177
    power = 1 << height
    csum, cdiff = power + 1, power - 1
    k, h = csum // delta, cdiff // denom
    need('height factors', csum % delta == cdiff % denom == 0)
    need('sum order 74', pow(2, 37, delta) == delta - 1 and pow(2, 2, delta) != 1)
    need('difference order 37', pow(2, 37, denom) == 1 and 2 % denom != 1)
    before_v, middle_v, after_v = (
        -25098111511272489809,
        -18823583633608446901,
        205439395,
    )
    need('incoming difference', 3 * before_v - denom == 4 * middle_v)
    need('outgoing difference', 3 * middle_v - denom == -(1 << 38) * after_v)
    need('large output', 3 * after_v >= denom)
    initial_z = 2418019545689862679737750277
    increment = delta * 9 * (1 << 77)
    modulus = k * (1 << 39) * 3
    need('named modulus', modulus == 127559702408211726336)
    named = (
        (124678325206102485570409186460114033, 907154209607019456229145),
        (93508743904576864177806889845085525, 680365657205264592171859),
        (1020548485807896888257789, 7425467525957),
    )

    def pair(znum: int, vertex: int) -> tuple[int, int]:
        large, small = Q(k * znum + h * vertex, 2), Q(k * znum - h * vertex, 2 * power)
        need('ordinary inverse pair', large.denominator == small.denominator == 1)
        need('positive cone', 0 < small < large < power * power * small)
        need(
            'odd three-free phases',
            all(int(x) % 2 and int(x) % 3 for x in (large, small)),
        )
        need(
            'actual sum denominator',
            Q(large + power * small, csum).denominator == delta,
        )
        need(
            'actual difference denominator',
            Q(large - power * small, cdiff).denominator == denom,
        )
        return int(large), int(small)

    previous = None
    for parameter in (0, 1, 19):
        znum = initial_z + parameter * increment
        zin, rem = divmod(4 * znum - delta, 3)
        need('backward sum integrality', rem == 0)
        zout, rem = divmod(3 * znum + delta, 1 << 38)
        need('forward sum integrality', rem == 0)
        pairs = pair(zin, before_v), pair(znum, middle_v), pair(zout, after_v)
        before, middle, after = pairs
        need('normal literal large phase', 3 * before[0] + 1 == 4 * middle[0])
        need('normal literal small phase', 3 * before[1] + 1 == 4 * middle[1])
        need('reversed literal large phase', 3 * middle[0] + 1 == (1 << 75) * after[1])
        need('reversed literal small phase', 3 * middle[1] + 1 == 2 * after[0])
        need('local ceiling fails', middle[1] > 5000 * modulus)
        if parameter == 0:
            need('named six phases', pairs == named)
        if previous is not None:
            old_z, old_small = previous
            need('strong numerator grid', (znum - old_z) % ((1 << 77) * 3) == 0)
            need('strong ordinary grid', (middle[1] - old_small) % modulus == 0)
        previous = znum, middle[1]
    print(
        'H37: both actual denominators, all six literal phases, three lifts, strong grid'
    )


def graph(
    denom: int, height: int, cap: int = 20000
) -> tuple[list[int], dict[int, list[tuple[int, int, bool]]]]:
    """Construct and certify the entire seed-reachable difference graph."""
    seeds = list(range(1, (denom - 1) // 3 + 1, 2))
    need('graph seeds', all(0 < 3 * vertex < denom for vertex in seeds))
    todo, seen, edges = list(seeds), set(seeds), {}
    while todo:
        vertex = todo.pop()
        numerator = 3 * vertex - denom
        need('nonzero odd-state numerator', numerator != 0)
        exponent = v2(numerator)
        output = numerator // (1 << exponent)
        successors = [(output, exponent, False)]
        if exponent > height:
            successors.append((-output, exponent, True))
        edges[vertex] = successors
        for nxt, _, _ in successors:
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
                need('graph cap not exhausted', len(seen) <= cap)
    need(
        'complete finite graph',
        all(w in edges for es in edges.values() for w, _, _ in es),
    )
    return seeds, edges


def odd_loop(
    edges: dict[int, list[tuple[int, int, bool]]], base: int
) -> list[tuple[int, int, int, bool]]:
    """Find an odd-reversal closed walk by breadth-first parity search."""
    start, end = (base, 0), (base, 1)
    parent, queue = {start: None}, [start]
    for state in queue:
        vertex, parity = state
        for nxt, exponent, reversal in edges[vertex]:
            new_state = nxt, parity ^ reversal
            if new_state not in parent:
                parent[new_state] = state, exponent, reversal
                queue.append(new_state)
    need('odd loop exists', end in parent)
    walk = []
    while end != start:
        previous, exponent, reversal = parent[end]
        walk.append((previous[0], end[0], exponent, reversal))
        end = previous
    return walk[::-1]


def graph_controls() -> None:
    """Check the ceiling, normal delays, and complete mixed-gain sample."""
    _, edges = graph(5, 1)
    need(
        'two-vertex delay graph',
        edges == {1: [(-1, 1, False)], -1: [(-1, 3, False), (1, 3, True)]},
    )
    envelope = {1: Q(5, 7), -1: Q(11, 7)}
    for vertex, successors in edges.items():
        for nxt, exponent, _ in successors:
            need(
                'rational ceiling certificate',
                (3 * envelope[vertex] + 1) / (1 << exponent) <= envelope[nxt],
            )
    for delay in (0, 1, 10):
        vertex = 1
        letters = [1] + [3] * (delay + 1)
        for i, exponent in enumerate(letters):
            reversal = i == len(letters) - 1
            numerator = 3 * vertex - 5
            need('exact normal delay exponent', v2(numerator) == exponent)
            vertex = (-1 if reversal else 1) * numerator // (1 << exponent)
        need('arbitrary normal delays close', vertex == 1)

    seeds, edges = graph(31, 1)
    need('d31 seed and graph counts', 7 in seeds and len(edges) == 45)
    vertices = [95, 127, 175, 247, 355, 517]
    expanding = [(v, *edges[v][0]) for v in vertices]
    need(
        'expanding loop closure',
        [e[1] for e in expanding] == vertices[1:] + vertices[:1],
    )
    need('expanding exponents', [e[2] for e in expanding] == [1, 1, 1, 1, 1, 4])
    need('gain exceeds one', Q(3**6, 1 << 9) > 1)
    contracting = odd_loop(edges, 95)
    need(
        'contracting odd loop',
        len(contracting) == 21
        and sum(e[2] for e in contracting) == 34
        and sum(e[3] for e in contracting) == 3,
    )
    need('opposite gain', 3**21 < (1 << 34))
    m, n = 139, 99
    walk = expanding * m + contracting * n
    alpha = [e[2] for e in walk]
    reversals = {i for i, e in enumerate(walk) if e[3]}
    ps, word, dsum, _ = phases(alpha, reversals, 1)
    need('named totals', (len(alpha), sum(alpha), len(reversals)) == (2913, 4617, 297))
    need('positive primitive source', dsum > 0 and primitive(word))
    for i, (large, small, zsum, diff) in enumerate(ps):
        need('same difference walk', diff == Q(walk[i][0], 31))
        need('positive rational phases', large > small > 1311 and large < 4 * small)
        need('actual difference denominator', diff.denominator == 31)
        need('actual sum denominator size', zsum.denominator.bit_length() == 4602)
    need('sum at base', 9458 < ps[0][2] < 9459)
    need('height arithmetic fails', ((1 << 1) - 1) % 31 != 0)
    print(
        'Finite graphs: exact ceiling, normal delays, mixed-gain primitive source; 5826 phases'
    )
    print('Contracting loop edges:', contracting)


def ratio_controls() -> None:
    """Test the exact ratio identities and the negative-entrance control."""
    rng = Random(54022)
    count = runs = large_outputs = 0
    for _ in range(400):
        height = rng.randrange(1, 7)
        length = rng.randrange(3, 18)
        r = rng.choice(list(range(1, min(length, 7) + 1, 2)))
        reversals = set(rng.sample(range(length), r))
        alpha = [
            rng.randrange(1, 4) + (height if i in reversals else 0)
            for i in range(length)
        ]
        if (1 << sum(alpha)) <= 3**length:
            continue
        ps, _, dsum, ddiff = phases(alpha, reversals, height)
        power, cdiff = 1 << height, (1 << height) - 1
        ratios = [power * small / large for large, small, _, _ in ps]
        tau = [
            (3 * small + 1) * large / ((3 * large + 1) * small)
            for large, small, _, _ in ps
        ]
        gain_inverse = Q(1 << sum(alpha), 3**length)
        for i, (large, _, zsum, diff) in enumerate(ps):
            nxt = (i + 1) % length
            value = ratios[i] * tau[i]
            need(
                'ratio transition',
                ratios[nxt] == (1 / value if i in reversals else value),
            )
            need('ratio enclosure', 1 / gain_inverse <= ratios[i] <= gain_inverse)
            need('difference enclosure', abs(diff) <= large * (gain_inverse - 1))
            need('signed numerator bound', abs(diff) <= cdiff * Q(dsum, ddiff) * zsum)
            if i in reversals and diff < 0:
                is_large = 3 * ps[nxt][3] >= cdiff
                need(
                    'large-output identity',
                    is_large == (value * (1 - Q(cdiff, 3) / ps[nxt][0]) >= 1),
                )
                large_outputs += is_large
            count += 1
        starts = sorted((i + 1) % length for i in reversals)
        products = []
        for start in starts:
            factor, position = Q(1), start
            while True:
                factor *= tau[position]
                if position in reversals:
                    break
                position = (position + 1) % length
            products.append(factor)
            need(
                'adjacent run product',
                ratios[start] * ratios[(position + 1) % length] == 1 / factor,
            )
        for j, start in enumerate(starts):
            even = prod(products[(j + k) % r] for k in range(0, r, 2))
            odd = prod(products[(j + k) % r] for k in range(1, r, 2))
            need('odd run product', ratios[start] ** 2 == odd / even)
            runs += 1
    need(
        'declared ratio sample coverage',
        (count, runs, large_outputs) == (4026, 1474, 94),
    )
    ps, _, dsum, ddiff = phases([3, 3, 1, 1, 1, 1, 1, 1, 3], {0, 1, 8}, 2)
    need('negative entrance control totals', (dsum, ddiff) == (13085, 52451))
    need('control ordinary lower bound only', all(small >= 1 for _, small, _, _ in ps))
    need('control negative entrance', ps[1][3] == Q(-16611, 7493))
    need('control large output', ps[2][3] == Q(9039, 7493) and 3 * ps[2][3] > 3)
    need('control small phase', ps[1][1] == Q(61699747, 19609181))
    need('one-letter mass below proposed threshold', Q(1) < Q(3, 2))
    print(
        'Ratios: 4026 phases, 1474 run starts, 94 large outputs, negative-entrance control'
    )


def denominator_orbit(denom: int, cap: int = 5000000) -> tuple[int, int, int, int]:
    """Certify all normal magnitude orbits for one denominator."""
    seen = set()
    largest_valuation, all_valuation, ymax = -1, 0, 0
    for seed in range(1, (denom - 1) // 3 + 1, 2):
        numerator = denom - 3 * seed
        need('positive seed numerator', numerator > 0)
        vertex = numerator >> v2(numerator)
        while vertex not in seen:
            seen.add(vertex)
            if len(seen) > cap:
                raise RuntimeError('Denominator orbit cap exhausted')
            ymax = max(ymax, vertex)
            numerator = 3 * vertex + denom
            exponent = v2(numerator)
            output = numerator >> exponent
            all_valuation = max(all_valuation, exponent)
            if 3 * output >= denom:
                largest_valuation = max(largest_valuation, exponent)
            vertex = output
    # Closure certifies all future iterates, not just the observed prefix.
    need(
        'orbit closure', all((3 * y + denom) >> v2(3 * y + denom) in seen for y in seen)
    )
    return largest_valuation, all_valuation, ymax, len(seen)


def denominator_certificates(quick: bool) -> None:
    """Check every denominator in the declared full or reduced range."""
    maximum = 20000 if quick else 100000
    count, max_lambda, argmax = 0, -1, None
    named = {}
    for denom in range(5, maximum + 1, 2):
        if denom % 3 == 0:
            continue
        result = denominator_orbit(denom)
        lam = result[0]
        if lam > max_lambda:
            max_lambda, argmax = lam, denom
        if denom in (3949, 4933, 26777):
            named[denom] = result
        count += 1
    need('complete denominator domain', count == (6666 if quick else 33332))
    need(
        'valuation maximum and witness',
        (max_lambda, argmax) == ((13, 4933) if quick else (16, 26777)),
    )
    need(
        'quadratic unit bound control',
        named[3949][2:] == (6372904817, 2808) and named[3949][2] > 3949**2,
    )
    print(
        'Closed denominator orbits:',
        maximum,
        count,
        'maximum Lambda',
        max_lambda,
        'at',
        argmax,
    )
    print('Named denominator witnesses:', named)


def literal_controls() -> None:
    """Recompute the specified sign and multiplier control cycles."""
    cases = [
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ]
    for multiplier, forcing, start, expected in cases:
        vertex, seen, letters = start, set(), []
        while vertex not in seen:
            need('control period cap', len(seen) < 20)
            seen.add(vertex)
            numerator = multiplier * vertex + forcing
            exponent = v2(numerator)
            letters.append(exponent)
            vertex = numerator // (1 << exponent)
        need('literal control closes', vertex == start and letters == expected)
        need('odd total control', sum(letters) % 2 == 1)
    need('local 213 large phase', 3 * 213 + 1 == (1 << 7) * 5)
    need('local 35 small phase', 3 * 35 + 1 == 2 * 53)
    print('Literal sign and multiplier controls, and (213,35) to (5,53)')


def main() -> int:
    """Run every selected component and propagate failed obligations."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--section',
        choices=('all', 'local', 'graphs', 'ratios', 'denominators', 'controls'),
        default='all',
    )
    args = parser.parse_args()
    sections = {
        'local': local_lifts,
        'graphs': graph_controls,
        'ratios': ratio_controls,
        'denominators': lambda: denominator_certificates(args.quick),
        'controls': literal_controls,
    }
    for name, check in sections.items():
        if args.section not in ('all', name):
            continue
        print('Checking', name, flush=True)
        try:
            check()
        except Exception as error:
            checker.check(name + ': ' + str(error), False)
            print('FAILED', name, repr(error), flush=True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
