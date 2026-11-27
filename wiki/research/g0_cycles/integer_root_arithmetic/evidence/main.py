"""Exact evidence for integer roots, repeated factors and canonical carries.

Run from the repository root with uv run --no-sync python and this path.
Default coverage includes all 312455 necklaces at (27,17). --quick retains
the same finite coverage. --section selects a documented mathematical part.
No computation here proves the source irrationality measure or excludes
cycles in unbounded degree. All failure checks remain active under -O.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import (
    block_calibration,
    census,
    far_spacing,
    fixtures,
    light_repeat_family,
    require,
    small_necklaces,
    window_exceptions,
)


HERE = Path(__file__).resolve().parent


def json_value(value):
    """Normalize tuples and integer object keys for exact asset comparison."""
    return json.loads(json.dumps(value))


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def check_carries():
    result = small_necklaces()
    require(result['small_necklaces_checked'] == 1419, 'complete small-word range')
    result['resultant_and_spacing_controls'] = fixtures()
    require(
        result['controls'][1]['carries'] == [1, 0, 1, 0, -1], 'first rational control'
    )
    require(
        result['controls'][2]['carries'] == [1, -1, -1, 1, 0], 'second rational control'
    )
    require(
        not any(result['controls'][4]['carries']), '3x-1 zero-carry control retained'
    )
    require(
        not any(result['controls'][6]['carries']), '5x+1 zero-carry control retained'
    )
    return result


def check_window():
    result = window_exceptions()
    require(
        json_value(result) == asset('finite_calibration.json')['window_exceptions'],
        'all tail comparisons and ten exceptional necklaces match exact asset',
    )
    return result


def check_blocks():
    result = block_calibration()
    require(
        json_value(result) == asset('finite_calibration.json')['block_calibration'],
        'all surviving block cells and divisibility hits match exact asset',
    )
    require(result['1']['words_tested'] == 3, 'one-block finite remainder')
    require(result['2']['words_tested'] == 1596, 'two-block finite remainder')
    return result


def check_spacing():
    word = asset('spacing_word.json')['far_spacing_word']
    return {
        'far_spacing': far_spacing(word),
        'light_repeat_family': light_repeat_family(),
    }


def check_census():
    result = census(27, 17)
    require(json_value(result) == asset('census_27_17.json'), 'full exact census asset')
    total_positions = 27 * result['necklaces']
    good = sum(g * count for g, count in result['quarter_histogram'].items())
    adjacent = result['quarter_adjacent_pairs']['(1, 1)']
    require(
        (total_positions, good, adjacent) == (8436285, 2108510, 832507),
        'exact single-position and adjacent-position counts',
    )
    require(
        adjacent * total_positions != good * good, 'independence is false in this cell'
    )
    mean = Fraction(good, result['necklaces'])
    second = Fraction(
        sum(g * g * count for g, count in result['quarter_histogram'].items()),
        result['necklaces'],
    )
    require(second - mean * mean == Fraction(27378243582, 3905125081), 'exact variance')
    return result


def main():
    parser = evidence_parser(__doc__)
    sections = {
        'carries': check_carries,
        'window': check_window,
        'blocks': check_blocks,
        'spacing': check_spacing,
        'census': check_census,
    }
    parser.add_argument('--section', choices=['all', *sections], default='all')
    args = parser.parse_args()
    selected = (
        sections if args.section == 'all' else {args.section: sections[args.section]}
    )
    checks = Checker()
    results = {}
    for name, compute in selected.items():
        try:
            results[name] = compute()
        except (ValueError, AssertionError, ArithmeticError) as error:
            checks.check(name, False, str(error))
        else:
            checks.check(name, True)
    if checks.passed:
        output = HERE / 'output'
        output.mkdir(exist_ok=True)
        (output / f'{args.section}.json').write_text(
            json.dumps(results, indent=2) + '\n'
        )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
