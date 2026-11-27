"""Rebuild junction constraints, deflation charges and their exact controls.

Run from the repository root; expected runtime is a few seconds. Finite
vector tests do not prove universal realizability or cycle exclusion.
All-height support lists are conditional on L7856 section 3. No cached
output is read. The logarithmic scale comparison is illustrative only.
"""

from __future__ import annotations

import contextlib
import json
from pathlib import Path

from util import augmentation, junctions

from tools import Checker, evidence_parser


def main() -> int:
    """Run every declared finite domain with optimization-immune guards."""
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    for module, guard in ((augmentation, augmentation.check),
                          (junctions, junctions.require)):
        active = False
        try:
            guard(False, 'deliberate guard test')
        except AssertionError:
            active = True
        check.check(f'{module.__name__} guards survive optimization', active)
    with (output / 'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        local = junctions.run()
        algebra = augmentation.run()
    (output / 'exact.json').write_text(
        json.dumps({'junctions': local, 'augmentation': algebra},
                   indent=2, default=str) + '\n'
    )
    check.check('complete declared local vector domain', local['counts'] == {
        'tested': 3948, 'dependent': 720, 'same_sign_equal': 504,
        'same_sign_unequal': 168, 'opposite_sign': 48,
    })
    check.check('retained valuation-one domain',
                algebra['anchors']['tested'] == 360
                and algebra['anchors']['dependent'] == 114)
    check.check('exact whole-state integer charge domain',
                algebra['charges']['exact_tests'] == 129)
    check.check('ordinary retained-prime lifts and control cycles',
                len(local['literal']['lifts']) == 7
                and len(local['literal']['controls']) == 7)
    check.check('literal powerful neighboring states',
                algebra['powerful_pair']['index'] == 77
                and algebra['powerful_pair']['input_digits'] == 148
                and algebra['powerful_pair']['output_digits'] == 149)
    check.check('conditional inert positive window',
                algebra['window']['count'] == 34
                and [r['u'] for r in algebra['window']['coset']]
                == [31, 47, 71, 107])
    check.check('conditional complete small-support list',
                algebra['primes31']['count'] == 482
                and algebra['primes31']['eligible'] == 86)
    print('Support-list completeness remains conditional on L7856 section 3.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
