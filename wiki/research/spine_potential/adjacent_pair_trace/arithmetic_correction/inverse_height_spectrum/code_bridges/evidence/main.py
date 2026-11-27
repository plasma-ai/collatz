"""Full exact evidence for L1553--L1555 and their scoped bridge obstructions.

Default and only scope: 8061 inverse-node controls through depth12; regular,
adaptive and same-center ordinary bridge families through j=100; all 4096
terminal words and all 63 integer heads for the capped family; exact bounds
and one 12301-symbol ordinary unit realizer at j=4096; both small adaptive
selectors, the 162-cell certificate and 48 retained finite source-table rows; signed and quinary controls.
The displayed numeric table inputs are retained in table_codes.json.
No library source, cached output, network, or private input is read.
The written proofs establish the infinite statements. Seconds to minutes,
standard library plus the shared tools harness, well below 1GiB memory.
"""
import sys
from pathlib import Path
from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'util'))
import bridge_checks as bridge
import measure_checks as measure


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    groups = [
        ('pure-period capped optimality controls', bridge.verify_capped_period),
        ('whole-cylinder regular unit bridge', bridge.verify_original_family),
        ('adaptive and same-cycle unit repairs', bridge.verify_adaptive_and_same_center),
        ('complete denominator and fixed-tail obstructions', bridge.verify_obstructions),
        ('signed and quinary controls', bridge.verify_controls),
        ('all 4096 tails, 63 heads, potential bounds and large literal realizer',
         bridge.verify_eventual_capped_optimality),
        ('fixed-code means and both adaptive singleton counterexamples',
         measure.verify_small),
        ('full 162-cell positive-ones-ratio adaptive certificate',
         measure.verify_certificate),
        ('displayed finite table guards, partitions and exact means',
         measure.verify_displayed_tables),
    ]
    for name, run in groups:
        try:
            run()
        except Exception as exc:
            check.check(name, False, str(exc))
        else:
            check.check(name, True)
    print(f'Exact bridge subchecks: {bridge.checks}; measure subchecks: {measure.checks}')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
