"""Rebuild affine mode faces, exact image lifts and integer-source controls.

Default: N=2,4,6,8,12,16 mode and whole-term forms; four-input images
at N=4,8,12,16 and two aligned images; exact two-input saturation lifts;
12 literal tests for four pair-balanced defect sequences; eight integer
controls. Source values are independently replayed at two cutoffs. Exact
Python/python-flint arithmetic, normally a few minutes. --quick uses
N=2,4 for single forms and N=4 for images, retaining the pair-balanced
and integer controls. Every check is explicit under python -O.
Selection gives upper bounds on image minima, never shortest certificates.
Run: uv run --no-sync python wiki/theory/g1_tower/L3982_affine_mode_image/evidence/main.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import image as im
import saturation as sat
from verification import replay

dp, ma = im.dp, im.ma


def main():
    args = evidence_parser(__doc__).parse_args()
    records, images, local, pair = [], [], [], []
    for kind in ('modes', 'terms'):
        for n in (2, 4) if args.quick else (2, 4, 6, 8, 12, 16):
            row = ma.run(n, 1, kind)
            records.append(row)
            dp.check(
                row['positive_gain'] == (kind == 'modes' and n == 2),
                'finite single-mode price scope',
            )
    for n in (4,) if args.quick else (4, 8, 12, 16):
        image = im.run(n, [1, 2, 3, 4])
        dp.check(image['index_v2'] == image['precision'], 'four-input binary index')
        dp.check(
            image['index_v3'] == 56 and image['index_6free'] == '1',
            'four-input exact residual index',
        )
        dp.check(
            image['best_positive'] and image['best_positive']['positive_gain'],
            'positive guarded finite image witness',
        )
        images.append(image)
        local.append(sat.local_image(image))
    if not args.quick:
        for n in (8, 12):
            images.append(im.run(n, [1, 2, 3, 4], align=True))
    for image in images:
        for row in image['inputs']:
            c = [int(v) for v in row['coefficients']]
            dp.check(
                row['H'] == sat.predicted_H(row['N'], row['a']),
                'exact mode binary face',
            )
            dp.check(all(v % 2 for v in c), 'both primitive coefficients odd')
            dp.check(dp.sh.valuation(c[0], 3) == 0, 'constant is a three-unit')
            dp.check(
                dp.sh.valuation(c[1], 3) == dp.gd.b(row['a']) + 3,
                'exact slope ternary face',
            )
        records.extend(image['inputs'])
        records.extend(image[k] for k in ('best', 'best_positive') if image.get(k))
    records.extend(z['best'] for z in local)
    for name, eta in (
        ('zero', lambda k: 0),
        ('one', lambda k: 1),
        ('period_three', lambda k: int(k % 3 == 1)),
        ('square_popcount', lambda k: (k * k).bit_count() % 2),
    ):
        for n, a in ((3, 1), (4, 2), (6, 3)):
            pair.append(sat.pair_balanced_test(eta, n, a, name))
    controls = [sat.integer_control(m, v) for m in (7, 5, 1, -1) for v in (256, 1024)]
    summary = replay(records)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'result.json').write_text(
        json.dumps(
            dict(
                quick=args.quick,
                summary=summary,
                records=records,
                images=images,
                local_images=local,
                pair_balanced=pair,
                integer_controls=controls,
            ),
            indent=2,
        )
        + '\n'
    )
    print(json.dumps(summary), flush=True)
    return dp.gd.gp.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
