"""Exact polynomial specialization, exterior height and selector evidence.

Run from the repository root with uv run --no-sync python followed by this
file's repository-relative path. Uses Python exact integers and Fractions,
single-threaded python-flint, and tools.Checker; no external inputs.
The full check validates 13 filtered-kernel assets and 25 exterior/selection
assets: polynomial zero identities, the permanent index-seven witnesses,
intrinsic minimal-degree height, nine odd free inputs, primitive exterior
division and price, joint saturation, source-pair ranks, weighted valuations,
root removal, the coprime near-root failure and all 15 periodic phases.
It also checks the exact polynomial inequalities used for n>=400.
Expected runtime below two minutes, memory below 4 GiB. --quick runs the same
finite coverage. Infinite statements rely on the accompanying arguments;
finite witnesses prove neither a cofinal selector nor L528. All obligations
remain active under python -O.
"""

from pathlib import Path
import runpy

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    expected_filtered = {
        'derivative_0011010011010.json',
        'derivative_0100110100110.json',
        'derivative_0110100110100.json',
        'graded_tm_6.json',
        *{
            f'free_{word}_{n}.json'
            for word in ('tm', 'p10', 'packet')
            for n in (6, 9, 12)
        },
    }
    expected_exterior = {
        'root_plane_p10_6_2.json',
        'near_root_tm6.json',
        'plane_tm_6_2.json',
        'plane_p10_6_3.json',
        'plane_tm_9_3.json',
        'plane_p10_9_4.json',
        'collapsed_tm_6_2.json',
        'collapsed_p10_6_3.json',
        'degenerate_tm_6_2.json',
        'degenerate_p10_9_4.json',
    }
    # Phase filenames are checked against their exact word and phase below;
    # the fixed fixture set is populated from the retained names at filing.
    expected_exterior.update(PHASE_FILES)
    for group, expected in (
        ('filtered', expected_filtered),
        ('exterior', expected_exterior),
    ):
        actual = {p.name for p in (BASE / 'assets' / group).glob('*.json')}
        checker.check(
            group + ' complete fixture coverage',
            actual == expected,
            repr(sorted(actual.symmetric_difference(expected))),
        )
        try:
            runpy.run_path(str(BASE / 'util' / (group + '.py')), run_name='__main__')
        except Exception as error:
            checker.check(group + ' exact obligations', False, str(error))
        else:
            checker.check(group + ' exact obligations', True)
    return checker.finish()


PHASE_FILES = {
    'phase_held_p10_0.json',
    'phase_least_p10_0.json',
    'phase_held_p10_1.json',
    'phase_least_p10_7.json',
    'phase_least_p10_4.json',
    'phase_least_p10_9.json',
    'phase_held_p10_2.json',
    'phase_least_p10_6.json',
    'phase_least_p10_1.json',
    'phase_least_p10_5.json',
    'phase_least_p10_2.json',
    'phase_least_p10_3.json',
    'phase_held_p10_3.json',
    'phase_held_p10_4.json',
    'phase_least_p10_8.json',
}

if __name__ == '__main__':
    raise SystemExit(main())
