"""Original top-bit trace: exact identities, counterexamples and finite B2 tests.

Default: all finite checks, all four post-prefix recharge witnesses, odd
sources below 2**24, eligible children of odd heads below 2**20, and every
head first-arrival certificate through depth 60. No all-integer inference.
--quick reduces those three ranges to 2**16, 2**12, depth 30 and retains
the first two recharge witnesses, including the scalar-rank counterexample.
Uses standard-library integers/arrays and tools.Checker, works under -O,
writes no output files and requires no scratch inputs or cached successes.
"""

import json

from tools import evidence_parser
from util.backward import backward_checks
from util.census import certificate_census, head_children_census, smaller_start_census
from util.common import CHECK
from util.prefix import block_checks, control_checks, failure_checks, prefix_checks, word_checks
from util.recharge import recharge_checks


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=('all', 'prefix', 'recharge', 'fixtures', 'census'), default='all')
    args = parser.parse_args()
    out = {'scope': 'reduced finite domains' if args.quick else 'full declared finite domains',
           'section': args.section}
    if args.section in ('all', 'prefix'):
        prefix_checks()
    if args.section in ('all', 'fixtures'):
        failure_checks()
        word_checks()
        block_checks()
        out['local_backward_terminals'] = backward_checks()
    if args.section in ('all', 'recharge'):
        out['postprefix_recharge'] = recharge_checks(args.quick)
    if args.section in ('all', 'census'):
        out['source_census'] = smaller_start_census(16 if args.quick else 24)
        out['head_census'] = head_children_census(12 if args.quick else 20)
        out['certificate_census'] = certificate_census(30 if args.quick else 60)
    control_checks()
    print(json.dumps(out, indent=2))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
