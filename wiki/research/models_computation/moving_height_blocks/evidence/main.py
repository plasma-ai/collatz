"""Exact finite tests of sixteen moving-height blocks; no universal claim.

From the repository root:
  uv run --no-sync python \
    wiki/research/models_computation/moving_height_blocks/evidence/main.py

Uses Python integers and the shared Checker. Default: six calibrations, the
fourteenth-boundary example, four native cycle controls, and both prescribed
rational-shadow panels under all three maps. Expected runtime: under two
minutes. --quick checks just the individual examples and three lifted shadows.
Controls report only absence of descent through sixteen blocks, not divergence.
"""

from tools import Checker, evidence_parser
from util.blocks import lift, slow_check, step, trace
from util.panels import MAPS, SOURCES, panel, periodic_words, prefix_words


EXPECTED = {
    ('periodic', 3, 1): {1: 57, 2: 472, 3: 692, 4: 243, 5: 45,
                          6: 6, 7: 10, 8: 5},
    ('periodic', 3, -1): {1: 62, 2: 449, 3: 743, 4: 203, 5: 38,
                           6: 6, 7: 2, 17: 21},
    ('periodic', 5, 1): {1: 4, 2: 8, 3: 3, 4: 3, 5: 2, 6: 3, 17: 1506},
    ('prefix', 3, 1): {1: 36, 2: 1633, 3: 109, 4: 1, 7: 16,
                        8: 20, 12: 50, 14: 45},
    ('prefix', 3, -1): {1: 41, 2: 1789, 3: 74, 4: 6},
    ('prefix', 5, 1): {3: 1, 17: 190},
}


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for x, expected in zip(SOURCES, [7, 8, 12, 3, 3, 4], strict=True):
        result = trace(x)
        check.check(f'calibration of {x.bit_length()} bits',
                    result['first_descent'] == expected
                    and result['final_below_source'] and slow_check(result))
    x = SOURCES[2]
    n1, a1 = step(x)
    check.check('original window comparison remains 788 > 665',
                trace(x)['rows'][-1]['total_A'] == 788
                and a1 + (n1 ** 16).bit_length() - 1 == 665)
    result = trace(4934522710657)
    check.check('fourteenth-boundary example',
                result['first_descent'] == 14 and slow_check(result))
    controls = [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]
    for d, c, x in controls:
        result = trace(x, d, c)
        check.check(f'native control {d}n{c:+d} at {x}',
                    result['first_descent'] is None
                    and not result['reached_one'] and slow_check(result))
    for d, c in MAPS:
        x, spec = lift([1, 2], 32, d, c)
        result = trace(x, d, c)
        check.check(f'checked shadow lift {d}n{c:+d}',
                    spec['V'] == 96 and slow_check(result)
                    and ((result['first_descent'] is not None)
                         if (d, c) == (3, 1) else True))
    if args.quick:
        print('Reduced scope: individual examples and three shadow lifts.')
    else:
        check.check('85 rotated periodic words', len(periodic_words()) == 85)
        check.check('191 expanding literal prefixes', len(list(prefix_words())) == 191)
        for family in ['periodic', 'prefix']:
            for d, c in MAPS:
                result = panel(family, d, c)
                check.check(f'{family}, {d}n{c:+d}, full first-descent histogram',
                            result['histogram'] == EXPECTED[(family, d, c)])
                if (d, c) == (3, 1):
                    check.check(f'{family}, fixed sixteenth endpoint',
                                result['endpoint_failures'] == 0)
                    expected_stats = ((1495, 1059, 1056, 1)
                                      if family == 'periodic'
                                      else (1738, 5466, 5464, 12))
                    check.check(f'{family}, source and prescribed-bit scope',
                                (result['distinct_sources'], result['max_bits'],
                                 result['max_V'], result['max_shadow_blocks'])
                                == expected_stats)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
