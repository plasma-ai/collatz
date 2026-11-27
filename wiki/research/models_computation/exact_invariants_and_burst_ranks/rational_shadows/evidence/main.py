"""Exact rational-shadow, packet, and logarithmic-rebate evidence.

From the repository root, run this file with uv run --no-sync python.
Checks exact rational cocycles and anchoring, 1023 finite inverse words,
positive return realizations, interval overlaps, the fixed-source relaxation,
all four complete control cycles, twelve packet lifts and twelve localized
installations, both retained bounded-alphabet plateaus, and the fixed
compressed-height counterexample. Arithmetic is integer or Fraction only.
Inputs are embedded or in sibling assets; no runtime artifacts are needed.
Expected runtime is a few seconds. Universal statements rest on their
displayed proofs. No enumeration here proves convergence or any digit bound.
"""

import json

from tools import Checker, evidence_parser
from util import accounting, finite, packets


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--verbose', action='store_true', help='print each exact check')
    args = parser.parse_args()
    checker = Checker(quiet=not args.verbose)
    accounting.run_checks(checker)
    packet_result = packets.run_checks(checker)
    finite_result = finite.run_checks(checker)
    print(
        json.dumps(
            {
                'root_packets': len(packet_result['root_certificates']),
                'localized_packets': len(packet_result['localized_certificates']),
                **finite_result,
            }
        )
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
