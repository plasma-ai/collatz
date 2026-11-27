"""Exact finite checks of the bounded-defect coefficient-lift theorem.

Default: TM contact orders 1,2,3,4,7,8,12,16; five other binary
patterns at orders 2,4,8; complete amplitude-ten blocking at 2,4;
full circuit quotients at 1..4; signed-cycle and seed-seven controls.
--quick uses TM 2,4, other patterns at 2, blocking at 2, and hulls 1,2.
Both modes check all 256 eight-bit complete-word score identities.
All arithmetic decisions are exact; logarithms only display measurements.
Uses python-flint and retained L3965-L3967 geometry plus L1451 controls.
No external inputs. Expected runtime: seconds to a minute. These finite
checks do not prove the universal inverse estimate or source irrationality.
"""

# ruff: noqa: E402
from __future__ import annotations

import importlib.util
import itertools
import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE / 'util'))
import cycle_geometry
import quotient
import uniform_lift as ul
from guards import checker, require


def complete_word_checks():
    for defects in itertools.product((0, 1), repeat=8):
        word, starts, exits = [], [], []
        for i, bit in enumerate(defects):
            starts.append(len(word))
            word.extend([1] * (7 + 5 * i + bit))
            exits.append(len(word))
            word.extend([0] + [1, 1, 0, 1, 0] * (5 + i))
        depths = [0] * len(word)
        for t in range(len(word) - 2, -1, -1):
            if word[t]:
                depths[t] = 1 + depths[t + 1]
        for i in range(7):
            e, nxt = exits[i], starts[i + 1]
            clearance = 3 * depths[nxt] - 2 * (nxt - e)
            require(
                clearance == 5 * i - 16 + 3 * defects[i + 1], 'complete-gap clearance'
            )
            drop = 3 * depths[starts[i]] - 2 * starts[i] - 3 * depths[nxt] + 2 * nxt
            require(
                drop == 20 * i + 51 + 5 * defects[i] - 3 * defects[i + 1],
                'deep score drop',
            )
            require(drop > 0, 'binary deep scores decrease')
            require(
                max(3 * depths[t] - 2 * (t - e) for t in range(e, nxt)) == 4,
                'every shallow letter is included',
            )
            if i >= 5:
                require(clearance > 4, 'next deep anchor dominates the shallow gap')


def blocked_checks(quick):
    amplitude, block = 10, 3
    bound = (
        ul.q ** (block * block) * ul.r ** (-amplitude * block) / (1 - 2 * ul.z1) ** 2
    )
    require(bound < ul.q / ul.r, 'complete blocking restores uniform curvature')
    old_tm, old_setup = ul.csk.tm, ul.fast_setup
    try:
        ul.csk.tm = lambda i: amplitude * (i.bit_count() % 2)
        raw, _, _, _ = old_setup(20)
        ratio = raw[13] * raw[15] / raw[14] ** 2
        require(ratio > 1, 'amplitude ten breaks unblocked log-concavity at 14')

        def setup(count):
            f, _, source, bits = old_setup(block * count)
            grouped = [sum(f[block * i : block * (i + 1)]) for i in range(count)]
            require(
                all(
                    grouped[i - 1] * grouped[i + 1] < bound * grouped[i] ** 2
                    for i in range(1, count - 1)
                ),
                'all checked complete blocks obey curvature',
            )
            return grouped, None, source, bits

        ul.fast_setup = setup
        rows = [
            ul.solve(n, label='amplitude 10 TM, complete block 3')
            for n in ((2,) if quick else (2, 4))
        ]
        return dict(curvature_ratio=str(ratio), bound=str(bound), results=rows)
    finally:
        ul.fast_setup, ul.csk.tm = old_setup, old_tm


def retained_zero_controls():
    path = (
        ROOT / 'wiki/theory/g1_tower/L1451_affine_carry_certificates/evidence/main.py'
    )
    spec = importlib.util.spec_from_file_location('affine_carry_zero_controls', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.zero_controls(checker)
    ratio = ul.Q(32, 25)
    require(ratio > 1, 'actual five-map inverse moments do not converge over the reals')
    source_sum = ul.Q(7) / (1 - ratio)
    require(
        source_sum == -25 and (-ul.Q(4, 25) * source_sum - 1) / 3 == 1,
        'five-map two-adic sum retains the actual source one',
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    constants = ul.constants()
    complete_word_checks()
    actual = [
        ul.solve(n) for n in ((2, 4) if args.quick else (1, 2, 3, 4, 7, 8, 12, 16))
    ]
    old_tm = ul.csk.tm
    try:
        patterns = (
            [0],
            [1],
            [0, 0, 1],
            [0] * 7 + [1] * 9,
            [0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1],
        )
        for pattern in patterns:
            ul.csk.tm = lambda i, pattern=pattern: pattern[i % len(pattern)]
            for n in (2,) if args.quick else (2, 4, 8):
                actual.append(
                    ul.solve(n, label='periodic defects ' + ''.join(map(str, pattern)))
                )
    finally:
        ul.csk.tm = old_tm
    require(len(actual) == (7 if args.quick else 23), 'complete actual-word test grid')
    require(
        all(
            len(case['forms']) == 2
            and all(
                f['exact_gain_positive'] and f['root_negative'] for f in case['forms']
            )
            for case in actual
        ),
        'every checked actual-word pair has positive full gain and negative root',
    )
    artificial = ul.solve(8, source_override=7)
    require(
        artificial['lattice_only_control']
        and sum(f.get('exact_zero', False) for f in artificial['forms']) == 1,
        'artificial-residue control is labeled and retains its zero',
    )
    blocked = blocked_checks(args.quick)
    require(
        all(
            all(f['exact_gain_positive'] and f['root_negative'] for f in case['forms'])
            for case in blocked['results']
        ),
        'complete blocking has positive finite paid tests',
    )
    hulls = [quotient.run(n) for n in ((1, 2) if args.quick else (1, 2, 3, 4))]
    require(
        all(
            len(row['forms']) == 2
            and all(f['exact_gain_positive'] for f in row['forms'])
            for row in hulls
        ),
        'full circuit quotient finite tests',
    )
    cycles = [cycle_geometry.run(n) for n in (2, 4)]
    require(
        all(sum(f['actual_zero'] for f in row['forms']) == 1 for row in cycles),
        'each actual signed-cycle order retains its primitive zero',
    )
    retained_zero_controls()
    for multiplier, eta in ((3, -1), (5, 1), (5, -1)):
        ul.fast_setup(12, multiplier=multiplier, eta=eta)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(
        json.dumps(
            dict(
                constants=constants,
                actual=actual,
                artificial=artificial,
                blocking=blocked,
                hulls=hulls,
                cycles=cycles,
            ),
            indent=2,
        )
        + '\n'
    )
    print(
        f'Actual-word cases: {len(actual)}; blocked cases: {len(blocked["results"])}.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
