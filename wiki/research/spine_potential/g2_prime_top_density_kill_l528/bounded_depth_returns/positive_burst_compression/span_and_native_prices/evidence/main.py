"""Exact finite evidence for integer spans and adaptive native arithmetic.

Default coverage: four periodic last-minimum witnesses and a one-bit repair;
all complete divided images at strict c=2 windows of orders 2..5; all-prime
support through order 6 and the stated seeded samples at 7..10; native span
samples through order 24; cutoff-three and single-pivot counterexamples;
rank-one price obstructions at 32,36,48 and the same-anchor wide repair;
complete polynomial lifts including order 32; jet lower bounds; literal
language, cycle and mixed-schedule controls. --quick omits the order-32
polynomial reconstruction and ninety-chart extensions, uses only the first periodic lower-bound witness,
and reduces the enumerations and native span samples. It still checks the
order-32 ordinary vectors and all other retained compact lift certificates.
Integer decisions are exact; printed logarithms are descriptive. No files
are written. Passing proves neither a cofinal supplier nor L528.
"""

import sys

from util.census import complete_local, controls, mixed, spans, support
from util.replay import (
    exchange_families, image, jets, local_obstructions, native_prices, periodic_spans,
)

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls()
    mixed()
    checker.check('literal languages, signed-three and five cycles, mixed repair', True)
    periodic_spans(args.quick)
    checker.check('periodic span lower bounds and exact one-bit paid repair', True)
    local_obstructions()
    jets()
    checker.check('cutoff-three and single-pivot obstructions, complete repairs and jet duals', True)
    native_prices()
    checker.check('primitive narrow lower bounds and same-anchor wide rational span', True)
    for label in ('TM_6_5_9', 'TM_12_7_9', '1010010101_9_6_9',
                  '0011_12_2_9', '1010010101_12_2_9', 'TM_6_5_25', 'TM_12_7_25'):
        image(f'image_{label}.json')
    if not args.quick:
        image('image_TM_32_2_9.json')
        exchange_families()
    checker.check('complete divided polynomial lifts with all coefficient and scalar costs', True)
    complete_local(args.quick)
    support(args.quick)
    spans(args.quick)
    checker.check('declared finite complete-image, support and full-span ranges', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
