"""Replay the finite chart construction and its scoped calibration failures.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/chart_components/evidence/main.py

Exact Python integers/Fractions; standard library and tools.Checker only.
Inputs are the explicit words below and the two retained neighboring JSON
assets, resolved from this script. No cached output is consumed or written.
Checks all 17 chart rows, the nine-block reset, complete rational source
domains and targets, all strict primitive clocks for nine named seeds,
two complete finite loop catalogs at their declared cuts, local CRT
windows, scope counterexamples, and native signed/changed-forcing controls.
Expected runtime: about one minute, one process, under 4 GiB.
These are author checks of finite obligations. They do not prove uniform
source selection, integer-source existence, or the positive-cycle target.
"""

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser
from util.catalogs import binary_numerators, grouped_loop_catalog, pair_catalog
from util.core import (
    CHARTS,
    FIVE_EDGES,
    MACRO,
    RESET,
    chart,
    compose,
    decode,
    edge,
    inputs,
    need,
    numerator,
    physical,
    strict_roots,
    trace,
    transport,
)
from util.limits import (
    coalescence,
    constant_padding,
    scope_witnesses,
    swap,
    window_count,
)

CHECKER = Checker()


def check(label, condition):
    need(CHECKER.check(label, bool(condition)), label)


def identities():
    for size in range(1, 11):
        for bits in product((0, 1), repeat=size):
            need(
                decode(numerator(bits), sum(bits), size) == list(bits),
                'decoder round trip',
            )
        for k in range(size + 1):
            direct = {
                numerator(bits)
                for bits in product((0, 1), repeat=size)
                if sum(bits) == k
            }
            need(set(binary_numerators(k, size)) == direct, 'zero-position enumeration')
    check(
        'binary decoding and independent numerator enumeration through length ten', True
    )
    offsets = dict(U=0, V=1, W=1, Z=2, Q=1)
    for left, a, right, text in FIVE_EDGES:
        bits = list(map(int, text))
        k, e, c = compose([a])
        lam, mu = CHARTS[left]
        lp, mp = CHARTS[right]
        odd = sum(bits)
        check(
            f'chart row {left}-{a}-{right}',
            len(bits) == e
            and odd == k + offsets[right] - offsets[left]
            and lp * 3**k == 3**odd * lam
            and lp * c + 2**e * mp == 3**odd * mu + numerator(bits),
        )
    check(
        'all five ordinary-source lower bounds',
        [chart(s, 131) for s in 'UVWZQ'] == [485, 1457, 1456, 4364, 1453],
    )
    reset = list(
        map(
            int,
            '000000111111100110111011011001100101110101111011011101000110110100110001101001',
        )
    )
    check(
        'exact nine-block J-to-G reset',
        compose(RESET) == (42, 78, 322392881197836064557275)
        and numerator(reset) == 533480403599014038977600
        and sum(reset) == 44
        and edge('J', 'G', RESET) == reset,
    )
    declared = [
        ('G', [0], 'A', '1101100'),
        ('A', [4], 'J', '1010100110001'),
        ('G', [2], 'G', '1111100001'),
        ('G', [3], 'G', '11110011010'),
    ]
    for left, padding, right, bits in declared:
        check(
            f'joining edge {left}-{padding}-{right}',
            edge(left, right, padding) == list(map(int, bits)),
        )
    full = edge('G', 'A', [0]) + edge('A', 'J', [4]) + reset
    check(
        'same-source macro closes at G and U',
        edge('G', 'G', MACRO) == full
        and (sum(full), len(full)) == (54, 98)
        and edge('U', 'U', MACRO) is not None,
    )
    state = CHARTS['G']
    for a in [0, 4, 1, 1, 0, 0, 0, 0, 0, 2]:
        state, _ = transport(state, a)
    check(
        'exact failure of positive bounded coefficient invariant',
        state == (F(3230, 27), F(-1066, 27)),
    )


def calibrations():
    words = inputs()
    expected = {
        'late_defect': (61, 417, 661, 232, 652),
        'reset_179': (179, 1224, 1940, 4129, 1927),
        'negative_offset_179': (179, 1224, 1940, 4127, 1921),
    }
    for name, target in expected.items():
        padding = words[name]
        row = physical(padding)
        signature = (
            len(padding),
            row['K'],
            row['E'],
            min(row['values']) // row['q'],
            row['q'].bit_length(),
        )
        check(
            f'{name}: complete positive distinct missing-43 source',
            signature == target
            and len(set(row['values'])) == 2 * row['K']
            and row['valuations43'] == (1, 1, 0)
            and row['q'] > 1,
        )
        if name == 'negative_offset_179':
            continue
        phase, label = (1, 'U') if name == 'late_defect' else (0, 'G')
        rotated = padding[phase:] + padding[:phase]
        bits = edge(label, label, rotated)
        need(bits is not None, 'calibration identity')
        y = chart(label, row['anchors'][phase])
        values, native = trace(y, row['E'])
        check(
            f'{name}: literal target closes at the actual chart value',
            values[-1] == y and bits == native and sum(bits) == row['K'] and y > 2,
        )
        cancellation = 1 if name == 'late_defect' else 85
        check(
            f'{name}: exact source-denominator admission',
            y.denominator * cancellation == row['q'],
        )
        if name == 'late_defect':
            check(
                'late-defect target distinctness and minimum',
                len(set(values[:-1])) == 661
                and min(values).numerator // min(values).denominator == 242,
            )
    for name, count in [
        ('coprime_contents_61', 0),
        ('square_free_179', 0),
        ('known_grouped_61', 0),
        ('late_defect', 61),
    ]:
        times, eligible, hits = strict_roots(words[name])
        expected_times = (
            {661: 417}
            if name != 'square_free_179'
            else {485 * d: 306 * d for d in range(1, 8)}
        )
        check(
            f'{name}: every strict primitive clock at every named seed and phase',
            times == expected_times and len(hits) == count and eligible > 0,
        )


def finite_limits():
    rows = coalescence()
    check(
        'coalescence at actual defects supplies no synchronized chart reset',
        all(not row[3] for row in rows),
    )
    meetings = {
        (name, phase, meet) for name, phase, meet, _ in rows if meet is not None
    }
    check(
        'the four exact coalescences in complete calibrations',
        meetings
        == {
            ('coprime_contents_61', 39, 544),
            ('square_free_179', 27, 178),
            ('square_free_179', 33, 1212),
            ('known_grouped_61', 2, 520),
        },
    )
    check(
        'periodic swap defeats coalescence characterization and ratio contraction',
        swap() > 1,
    )
    check(
        'constant-padding eventual cycles have no synchronized reset',
        constant_padding()
        == [(0, 26, 8, []), (1, 13, 18, []), (2, 25, 10, [(28, 'G')])],
    )
    attempts = 0
    for prefix in ([], [2], [2, 2], [0], [1], [0, 1], [1, 1]):
        for s in range(201):
            for a in range(4, 9):
                need(
                    edge('J', 'J', prefix + [3] * s + [a]) is None,
                    'bounded expanding-loop failure',
                )
                attempts += 1
    check('expanding J self-loop test at its full bounded scope', attempts == 7035)
    for depth, maximum, expected in [
        (1, 4, (125, 0)),
        (1, 8, (729, 0)),
        (1, 16, (4913, 14)),
        (2, 4, (3125, 4)),
        (3, 4, (78125, 297)),
    ]:
        check(
            f'least-representative CRT windows: depth {depth}, labels 0..{maximum}',
            window_count(depth, maximum) == expected,
        )
    scope_witnesses()
    check(
        'CRT edge, original/folded full valuations, and zero-module counterexample',
        True,
    )
    count, result = pair_catalog()
    check('complete positive two-single-label catalog', count == 26616)
    check(
        'all phases of unresolved sources and positive control for pair catalog',
        result['coprime_contents_61'] == (61, 637201, 0)
        and result['square_free_179'] == (179, 1436531, 0)
        and result['late_defect'][0] == 1
        and result['late_defect'][2] == 86,
    )
    counts, grouped = grouped_loop_catalog()
    print('3/23 catalog scope:', counts, flush=True)
    check(
        'complete localized 3/23 catalog size and coefficient sign',
        counts
        == {
            'localized': 1557296,
            'nonconstant': 1557296,
            'positive_slope': 1557296,
        },
    )
    check(
        'fixed first-3 source cuts for the positive-slope 3/23 catalog',
        grouped
        == {
            'coprime_contents_61': [0, 8381, 0],
            'square_free_179': [5, 20943, 0],
            'late_defect': [1, 20943, 79],
        },
    )


def controls():
    cases = [
        (3, 1, 1, 2, 1),
        (3, -1, 5, 3, 2),
        (3, -1, 17, 11, 7),
        (5, 1, 13, 7, 3),
        (5, 1, 17, 7, 3),
        (3, 5, 19, 5, 3),
        (3, 5, 23, 5, 3),
        (3, 5, 187, 27, 17),
        (3, 59, 133, 10, 6),
        (3, 59, 217, 10, 6),
    ]
    for mult, forcing, start, period, odd in cases:
        values, bits = trace(F(start), period, mult, forcing)
        check(
            f'native control ({mult}, {forcing}) through {start}',
            values[-1] == start
            and len(set(values[:-1])) == period
            and sum(bits) == odd
            and min(values) > 0,
        )
    x, odds = 27, []
    for _ in range(16):
        odds.append(x)
        x = 3 * x + 1
        while x % 2 == 0:
            x //= 2
    check(
        'literal 27 transient zero collision',
        {27, 121, 41, 107}.issubset(odds) and 27 + 121 == 41 + 107 < 2**16,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    identities()
    calibrations()
    finite_limits()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
