"""Reproduce finite obstructions and complete quotient repairs.

These checks retain their finite scope. In particular LLL sampling never
becomes a minimum certificate, and negative samples never bound all forms.
"""

import json
from pathlib import Path

import quotient_hull as qh
import repair_tests as rt
import slack_test as st
import word_tests as wt


def run(quick=False):
    out = Path(__file__).resolve().parents[1] / 'output'
    out.mkdir(exist_ok=True)
    rt.symbolic()
    wt.main()
    if quick:
        ds = [4 + 2 * i for i in range(160)]
        row = rt.cramer(ds, [1] * 160, 4)
        rt.require(
            rt.vp(int(row['odd_content']), 5) == 6, 'quadratic fixed-prime content'
        )
    else:
        rt.first_tests()
        st.run()
    records = []
    cases = ((4, 3), (8, 4)) if quick else ((4, 3), (4, 2), (8, 7), (8, 4), (12, 6))
    for family in ('tm', 'irregular'):
        for degree, contacts in cases:
            records.append(qh.run(family, degree, contacts))
    for degree in (4,) if quick else (4, 8, 12):
        records.append(
            qh.run(
                'seed7',
                degree,
                1,
                [3, 1, 1] + [1] * 200,
                [1, 2, 3] + [1] * 200,
                source_M=7,
                start=degree,
            )
        )
        records.append(
            qh.run(
                'minus17',
                degree,
                1,
                [4, 3] * 110,
                [1, 3] * 110,
                source_M=17,
                start=2 * degree,
                eta=-1,
            )
        )
    records.append(
        qh.run('five_cycle1', 4, 1, [2] * 200, [3] * 200, source_M=1, multiplier=5)
    )
    if not quick:
        burst = []
        for i in range(40):
            burst.extend([7 + 6 * i] + [2] * (2 * i + 5))
        for degree in (4, 12):
            records.append(
                qh.run('shallow_burst', degree, 1, burst, [1] * len(burst), start=203)
            )
            corridor = [7 + 6 * i for i in range(100)]
            records.append(
                qh.run(
                    'even_corridor',
                    degree,
                    1,
                    corridor,
                    [d + 9 for d in corridor],
                    start=40,
                )
            )
        mixed, anchors = [], []
        for i in range(40):
            anchors.append(len(mixed))
            mixed.append(7 + 6 * i)
            length = 6 * i + 15
            pairs, rem = divmod(length, 5)
            if rem == 1:
                pairs -= 1
                rem += 5
            shallow = [2, 1] * pairs + {0: [], 2: [1], 3: [2], 4: [1, 1], 6: [2, 2]}[
                rem
            ]
            rt.require(sum(d + 1 for d in shallow) == length, 'complete mixed gap')
            mixed.extend(shallow)
        for degree in (4, 12, 24):
            records.append(
                qh.run(
                    'mixed_shallow',
                    degree,
                    1,
                    mixed,
                    [1] * len(mixed),
                    start=anchors[12] - 1,
                )
            )
    (out / 'quotient_repairs.json').write_text(json.dumps(records, indent=2) + '\n')
    return records
