"""Exact evidence for anchored positive and signed burst compression.

Run from repository root: uv run --no-sync python <this path>.
Default/full: all eight specified Z_a roots, all starts at a=6,16, retained
slow/de Bruijn fixtures, exact two/three-group minima, enlarged fixed S,
signed-form scans, all P5 words through 18, no-33 cylinders through 24,
linear-algebra pivots, anchor coverage and cycle controls. Arithmetic is
integer/Fraction; floating logarithms describe output only. Expected runtime:
seconds to a few minutes. This is finite author evidence, not an infinite
orbit assertion or an independent verification of the Subspace Theorem proof.
"""

from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
from bursts import window_vectors  # noqa: E402
from anchors import orbit_bursts_to_one  # noqa: E402
from positive_groups import costs, minima  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    jobs = [
        (
            'positive_groups',
            [
                '--a',
                '6',
                '16',
                '36',
                '46',
                '56',
                '76',
                '86',
                '96',
                '--output',
                'positive_roots.json',
            ],
        ),
        (
            'positive_groups',
            ['--a', '6', '16', '--all-starts', '--output', 'positive_allstarts.json'],
        ),
        ('comparisons', []),
        ('anchor_coverage', []),
        ('corrections', []),
        ('signed_groups', []),
        ('subsums', []),
        ('source_windows', []),
    ]
    opt = ['-O'] if sys.flags.optimize else []
    for module, args in jobs:
        result = subprocess.run(
            [sys.executable, *opt, str(BASE / 'util' / (module + '.py')), *args],
            check=False,
        )
        checker.check(
            module + ' completed its exact obligations', result.returncode == 0
        )
    if not checker.passed:
        return checker.finish()

    def load(folder, name):
        return json.loads((BASE / folder / name).read_text())

    retained = load('assets', 'positive_minima.json')
    fresh = load('output', 'positive_roots.json')['za']
    lookup = {(r['a'], r['m']): r for r in fresh}
    checker.check(
        'all eight roots and both group counts covered',
        len(lookup) == len(retained) == 16,
    )
    for row in retained:
        found = lookup[(row['a'], row['m'])]['min_product']
        checker.check(
            'exact optimum and cuts a=' + str(row['a']) + ' m=' + str(row['m']),
            all(row[k] == found[k] for k in ('end', 'cuts', 'P')),
        )
        bb = orbit_bursts_to_one(int(row['source_n']))
        xx, gg, *_ = window_vectors(bb[: row['end'] + 1], 3, 1, row['cuts'])
        checker.check(
            'actual height witness a=' + str(row['a']) + ' m=' + str(row['m']),
            max(xx, *gg) == int(row['H']),
        )
    allstarts = load('output', 'positive_allstarts.json')['za']
    checker.check(
        'all-start anchor-window coverage',
        sum(r['anchors_tested'] for r in allstarts) == 14789,
    )
    cylinders = load('output', 'source_windows.json')['no33_cylinders']
    retained = load('assets', 'cylinder_minima.json')
    checker.check(
        'all no-33 words through 24 covered',
        cylinders['total_words'] == 317808 and len(cylinders['rows']) == 24,
    )
    checker.check(
        'exact minimizing ordinary-source witnesses',
        all(
            all(row[k] == new[k] for k in row)
            for row, new in zip(retained, cylinders['rows'], strict=True)
        ),
    )
    witnesses = load('assets', 'cost_witnesses.json')
    fresh_merge = load('output', 'signed_groups.json')['bounded_gap_merge']
    fresh_delete = load('output', 'source_windows.json')['moving_deletion']
    checker.check(
        'retained merge and deletion counterexamples',
        all(
            all(row[k] == new[k] for k in row)
            for old, newrows in (
                (witnesses['merge'], fresh_merge),
                (witnesses['deletion'], fresh_delete),
            )
            for row, new in zip(old, newrows, strict=True)
        ),
    )
    subsums = load('output', 'subsums.json')
    checker.check(
        'finite basis and original-orbit domains',
        subsums['linear_algebra']['configurations'] == 1920
        and subsums['P5']['words'] == 2046
        and subsums['P5']['groupings'] == 77818
        and subsums['initial_deletion']['checks'] == 186
        and len(subsums['controls']) == 32,
    )
    # Independent enumeration of cuts checks the integer dynamic program on
    # a small actual prefix; no logarithm is used to choose an optimum.
    from itertools import combinations
    from math import prod

    bb = orbit_bursts_to_one((28 * 16**6 - 8) // 11 - 1)
    cc = costs(bb)
    for end in range(3, 11):
        for m in (2, 3):
            brute = min(
                prod(cc[a, b - 1] for a, b in zip((0, *cuts), (*cuts, end)))
                for cuts in combinations(range(1, end), m - 1)
            )
            checker.check(
                'cut enumeration end=' + str(end) + ' groups=' + str(m),
                minima(cc, 0, end, m)[end][0] == brute,
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
