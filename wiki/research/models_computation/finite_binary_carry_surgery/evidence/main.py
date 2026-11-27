"""Exact finite evidence for carry surgery; no universal cycle exclusion.

Run from the repository root with uv run --no-sync python and this path.
Integer and Fraction arithmetic only; embedded fixtures; normally a few
minutes. The default run covers every declared finite range, including all
output periods via bounded functional graphs. No cached output is read.
Universal identities and conditional descent rely on their written proofs.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from util.arithmetic import (
    bounded_cycles,
    branch_data,
    canonical,
    carry_alphabet,
    cycles_by_words,
    digit_embeds,
    fixed,
    orbit,
    possible_edges,
    require,
    residue,
    row,
    selection,
    step,
    tile_data,
    trim,
    word_trace,
)
from util.balanced_graph import run_checks as balanced_graph_checks
from util.block_extraction import run_checks as block_extraction_checks
from util.global_checks import run_checks as global_checks
from util.lattice_regions import run_checks as lattice_checks
from util.offset_controls import run_checks as offset_control_checks
from util.seam_checks import (
    balanced_repair,
    balanced_scope_failure,
    contraction_controls,
    normal_form_checks,
    return_checks,
    unit_boundary_tests,
)
from util.source_means import run_checks as source_mean_checks
from util.source_transport_checks import run_checks as source_transport_checks
from util.surgery import surgery_checks
from util.transfer_checks import (
    coprime_transfer_control,
    graph_fixtures,
    local_and_height_checks,
    repeated_fixture,
    transfer_check,
)

from tools import Checker, evidence_parser

CONTROLS = (
    (3, -1, (5, 7, 10)),
    (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
    (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    (5, 1, (17, 43, 108, 54, 27, 68, 34)),
)
INTEGER_FIXTURES = ((3, 1, (1, 2)), *CONTROLS, (5, 1, (1, 3, 8, 4, 2)))


def diagrams(checker: Checker) -> None:
    """Check the literal diagrams and the distinction between two selectors."""
    for m, s, cycle in INTEGER_FIXTURES:
        require(orbit(cycle[0], m, s) == cycle, 'control labels changed')
        _, carries, d, _ = tile_data(cycle, m, s)
        require(
            all(
                c[0] == s * (n % 2) and 2 * c[1] == (m + s) * (n % 2)
                for c, n in zip(carries, cycle)
            ),
            'bottom boundary failed',
        )
        require(len(set(d)) == len(cycle), 'control D collision')
    for start, expected in (
        (F(19, 5), tuple(F(n, 5) for n in (19, 31, 49, 76, 38))),
        (F(5, 7), tuple(F(n, 7) for n in (5, 11, 20, 10))),
    ):
        require(orbit(start) == expected, 'rational fixture changed')
        tile_data(expected, depth=64)
        require(
            all(x.denominator > 1 for x in expected), 'rational fixture became integral'
        )
    checker.check('integer and rational control tiles and boundaries', True)
    d = tile_data((1, 2))[2]
    checker.check(
        'literal terminal incoming signatures', [trim(x) for x in d] == [(0, 1), (2,)]
    )
    tested = 0
    for m, s, cycle in INTEGER_FIXTURES[:2]:
        for period in range(1, 5):
            for phi in product(range(len(cycle)), repeat=period):
                _, criterion, actual = selection(cycle, phi, m, s)
                require(
                    criterion == actual,
                    'compensation criterion disagrees with actual carries',
                )
                tested += 1
    checker.check(
        'exact selector criterion through period four on two fixtures', tested == 150
    )
    _, valid, full = selection((5, 7, 10), (1,), 3, -1)
    checker.check(
        'digit-only terminal output is not copied-carry gluing', not valid and not full
    )
    source = CONTROLS[1][2]
    edges = possible_edges(source, 3, -1)
    edge_map = {(u, v): req for u, v, req in edges}
    phi = (0, 8, 9, 10)
    require((0, 8) in edge_map and (8, 9) in edge_map, 'local witness edges missing')
    checker.check(
        'later depth-two parity defeats the locally allowed seam',
        edge_map[(8, 9)][2] == 1
        and source[phi[(1 - 2) % 4]] % 2 == 0
        and not selection(source, phi, 3, -1)[1],
    )


def classifications(checker: Checker) -> None:
    """Rebuild the complete declared word and functional-graph classifications."""
    family = [
        (3, s, cycle)
        for s in range(1, 60, 2)
        for cycle in cycles_by_words(3, s, 12)
        if len(cycle) > 1
    ]
    checker.check('complete nonfixed word family has 98 cycles', len(family) == 98)
    require(
        all(len(carry_alphabet(c, m, s)) == len(c) for m, s, c in family),
        'word-family D collision',
    )
    cache, different = {}, []
    for m, s, source in family + list(CONTROLS):
        bound = 1 << max(source).bit_length()
        key = m, s, bound
        if key not in cache:
            cache[key] = bounded_cycles(m, s, bound)
        outputs = [c for c in cache[key] if digit_embeds(source, c)]
        require(canonical(source) in outputs, 'source did not embed itself')
        different.extend((m, s, source, c) for c in outputs if c != canonical(source))
    expected = [(m, s, c, (1,)) for m, s, c in CONTROLS[:2]]
    checker.check('all-period digit outputs on 102 sources', different == expected)
    count, alternative, full_hits, three_count = 0, 0, [], 0
    for m, offsets, bound in (
        (3, range(-31, 128, 2), 8192),
        (5, (1, 3, 5, 7, 9, 11), 16384),
    ):
        for s in offsets:
            cycles = bounded_cycles(m, s, bound)
            data = [(c, carry_alphabet(c, m, s)) for c in cycles]
            count += len(data)
            if m == 3:
                three_count += len(data)
            for source, alphabet in data:
                if m == 3:
                    require(
                        len(alphabet) == len(source),
                        'expanded within-cycle D collision',
                    )
                edges = possible_edges(source, m, s)
                alternative += any(v != (u + 1) % len(source) for u, v, _ in edges)
                full_hits.extend(
                    (m, s, source, c) for c, a in data if c != source and a <= alphabet
                )
    checker.check(
        'expanded graph coverage is 325 plus 34 cycles',
        three_count == 325 and count == 359,
    )
    checker.check(
        '46 sources have extra local edges but none has another full-chain output',
        alternative == 46 and not full_hits,
    )
    source = (11, 31, 61, 106, 53, 94, 47, 85, 142, 71, 121, 196, 98, 49, 88, 44, 22)
    output, criterion, actual = selection(source, (6, 12, 12, 12, 12), 3, 29)
    checker.check(
        'offset-29 digit-only descent with exact selector',
        output == (1, 16, 8, 4, 2)
        and digit_embeds(source, output)
        and not criterion
        and not actual
        and max(output) < max(source),
    )


def collisions_and_patches(checker: Checker) -> None:
    """Check the explicit carry collisions and rational-patch realizations."""
    collision = []
    for start, length in ((7, 9), (9, 8)):
        trajectory = [F(start)]
        for _ in range(length):
            trajectory.append(step(trajectory[-1]))
        d = tuple(row(trajectory[length - j], j)[1][j] for j in range(1, 9))
        value = 0
        for j in range(8, 0, -1):
            value = (3 if trajectory[length - j].numerator % 2 else 1) * value + d[
                j - 1
            ]
        require(
            value == trajectory[-1] and max(trajectory) < 256,
            'open-window reconstruction failed',
        )
        collision.append((d, value))
    checker.check(
        'equal finite carry segments have endpoints 4 and 10',
        collision == [((0, 1, 0, 0, 1, 0, 0, 0), 4), ((0, 1, 0, 0, 1, 0, 0, 0), 10)],
    )
    c1 = tuple(map(int, orbit(41, 3, 55)))
    c2 = tuple(map(int, orbit(65, 3, 55)))
    d1 = tile_data(c1, 3, 55)[2][c1.index(634)]
    d2 = tile_data(c2, 3, 55)[2][c2.index(310)]
    checker.check(
        'different 3x+55 cycles share the displayed D chain',
        trim(d1) == trim(d2) == (0, 16, 8, 3, 0, 3, 0, 2),
    )
    total = 0
    for start in (F(19, 5), F(5, 7)):
        for depth in (4, 8, 16, 32):
            value = F(residue(start, depth + 18))
            require(value > 0, 'nonpositive patch start')
            if start == F(19, 5) and depth == 4:
                require(value == 3355447, 'displayed patch start changed')
            rational = start
            for _ in range(17):
                require(
                    row(value, depth) == row(rational, depth), 'rational patch mismatch'
                )
                value, rational = step(value), step(rational)
                total += 1
    checker.check('136 integer rows realize the rational patches', total == 136)


def arithmetic_repairs(checker: Checker) -> None:
    """Check factor corrections, terminal insertions, and exact controls."""
    cases = (
        (3, 1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 7, 5),
    )
    counts = [0, 0, 0]
    for m, s, start in cases:
        cycle = orbit(start, m, s)
        for t in range(len(cycle)):
            for length in range(1, len(cycle)):
                x, y = cycle[t], cycle[(t + length) % len(cycle)]
                word = [
                    cycle[(t + i) % len(cycle)].numerator % 2 for i in range(length)
                ]
                a, _, q = branch_data(word, m, s)
                phases = word_trace(word, m, s)
                z = phases[0]
                require(
                    z == x + q * (y - x) / (q - a), 'factor correction formula failed'
                )
                require(
                    (z.denominator == 1) == (int(y - x) % (q - a) == 0),
                    'factor divisibility failed',
                )
                counts[0] += 1
                counts[1] += z > 0
                counts[2] += z > 0 and z.denominator == 1
    checker.check(
        'proper-arc classification: 234, 95 positive, 34 positive integral',
        counts == [234, 95, 34],
    )
    phases = word_trace((1, 1, 0), 3, -1)
    checker.check(
        'global correction realizes the 17-to-5 control descent',
        phases == (5, 7, 10)
        and tuple(x - y for x, y in zip(phases, (37, 55, 82))) == (-32, -48, -72),
    )
    for r in (2, 4, 8, 16, 32, 64):
        word = (1, 0) * r + (1, 1, 1, 0, 0)
        phases = word_trace(word)
        x = phases[0]
        require(
            x == 1 + F(14 * 4**r, 32 * 4**r - 27 * 3**r), 'near-terminal formula failed'
        )
        require(
            1 < x < 2 and all(z > 0 for z in phases), 'near-terminal positivity failed'
        )
        numerator = (x - 1).numerator
        require(
            (numerator & -numerator).bit_length() - 1 == 2 * r + 1,
            'wrong low-bit valuation',
        )
    checker.check('nonintegral near-terminal cycles at six growing precisions', True)
    for s, start in ((1, F(19, 5)), (1, F(5, 7)), (5, 19), (7, 5), (235, 893), (1, 1)):
        cycle = canonical(orbit(start, 3, s))
        word = tuple(x.numerator % 2 for x in cycle)
        a, _, q = branch_data(word, 3, s)
        d = q - a
        for r in range(1, 9):
            phases = word_trace(word + (1, 0) * r, 3, s)
            dr = 4**r * q - 3**r * a
            predicted = s + F(3**r * d * (cycle[0] - s), dr)
            require(phases[0] == predicted, 'insertion formula failed')
            if cycle[0] > s:
                require(
                    s < phases[0] < cycle[0] and max(phases) < max(cycle),
                    'insertion maximum descent failed',
                )
                require(set(phases) != set(orbit(s, 3, s)), 'insertion became terminal')
            if all(x.denominator == 1 for x in cycle):
                require(
                    (predicted.denominator == 1) == (int(d * (cycle[0] - s)) % dr == 0),
                    'insertion divisibility failed',
                )
    checker.check(
        'eight insertions on each rational, scaled, and terminal fixture', True
    )
    successful = word_trace((1, 1, 1, 0, 0, 1, 0), 3, 235)
    checker.check(
        'offset-235 period-increasing integer descent',
        successful == (445, 785, 1295, 2060, 1030, 515, 890) and max(successful) < 3572,
    )
    bounds = []
    for m, s, cycle in CONTROLS:
        word = tuple(x % 2 for x in cycle)
        block = (1,) if m == 3 else (1, 1, 0, 0, 0)
        a, _, q = branch_data(word, m, s)
        alpha, beta, denominator = branch_data(block, m, s)
        require(F(beta, denominator - alpha) == 1, 'control block does not fix 1')
        bound = abs((q - a) * (cycle[0] - 1))
        d1 = denominator * q - alpha * a
        require(gcd(alpha, denominator * q) == 1, 'control gcd premise failed')
        require(
            (alpha > denominator and a > q) or (denominator > alpha and q > a),
            'control monotonicity premise failed',
        )
        require(abs(d1) > bound, 'all-r exclusion bound failed')
        for r in range(1, 9):
            require(
                fixed(word + block * r, m, s).denominator > 1,
                'unexpected integral control insertion',
            )
        bounds.append((abs(d1), bound))
    checker.check(
        'all-r control exclusion bounds',
        bounds == [(11, 4), (2465, 2224), (971, 36), (971, 48)],
    )


def main() -> int:
    """Run the complete finite evidence and return its verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    diagrams(checker)
    classifications(checker)
    collisions_and_patches(checker)
    arithmetic_repairs(checker)
    surgery_checks(checker)
    transfer_check()
    coprime_transfer_control()
    repeated_fixture()
    local_and_height_checks()
    checker.check(
        'transfer-modulus scope, repeated words and integral arc bounds', True
    )
    graph_fixtures()
    return_checks()
    balanced_repair()
    balanced_scope_failure()
    normal_form_checks()
    checker.check(
        'all-repetition seams, complete pair failure and long-block repair', True
    )
    unit_boundary_tests()
    contraction_controls()
    checker.check(
        'explicit ranks, unit boundary failures and contraction controls', True
    )
    lattice_checks()
    checker.check('full-height lattice regions and primitive offset indices', True)
    balanced_graph_checks()
    checker.check('target-free all-balanced integer graph and native controls', True)
    global_checks(checker)
    block_extraction_checks(checker)
    source_mean_checks(checker)
    offset_control_checks(checker)
    source_transport_checks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
