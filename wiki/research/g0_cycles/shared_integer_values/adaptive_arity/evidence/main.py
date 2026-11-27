"""Exact evidence for L2185--L2187 and the adaptive-arity research comparison.

Default: reconstruct the retained 15601-state word, replay the complete
all-rank balanced four-value and signed arity-at-most-three certificates,
check the six-value repair, prefix alternative, exact-zero witnesses and
literal integer controls. Integer keys and exact valuations are used.
The full run takes several minutes with peak memory below 4 GiB.
--quick omits both large absence certificates and cannot certify L2185.
No output files are needed. Inputs are owner-local; all guards survive -O.
"""

import json
from pathlib import Path

from util import four_value, local_tests, small_arity
from util.common import cycle

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    try:
        word = json.loads((Path(__file__).parent / "assets/word.json").read_text())
        values, denominator = cycle(word)
        local_tests.controls()
        check.check("literal rows and offset-module controls", True)
        local_tests.adaptive_prefix(word, values, denominator)
        check.check("retained word, six-value repair and prefix inequalities", True)
        local_tests.exact_zeros()
        check.check("rational-cycle and ordinary-integer-prefix exact zeros", True)
        local_tests.first_tests()
        check.check("finite first tests of the further comparisons", True)
        four_value.validate()
        check.check("certificate algorithm against exhaustive small instances", True)
        if args.quick:
            print("REDUCED RUN: both large all-rank absence certificates omitted")
        else:
            four_value.verify(values, denominator)
            check.check("all-rank balanced four-value absence certificate", True)
            small_arity.verify(values, denominator)
            check.check("all-rank signed arity at most three absence certificate", True)
    except (ValueError, OSError, OverflowError) as error:
        check.check("exact evidence completed", False, str(error))
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
