"""Exact author checks for cycle-prefix transport and bounded inverse closure.

The full default run recomputes the 32868-state closure and all declared
finite grammar panels. --quick omits only the closure and the nine longer
negative-17 head panels. Integer/fraction arithmetic and local source code
are the only inputs; no cached search result is consumed and nothing is
written. These tests do not estimate residual occupation or prove Collatz.
"""

from tools import Checker, evidence_parser
from util.common import bind
from util.compressor import check_compressor, check_explicit_prefixes
from util.controls import (
    check_boundaries,
    check_carries,
    check_common_phases,
    check_lifted_companion,
    check_native_cycles,
)
from util.heads import check_head_panels, check_heads
from util.incoming import check_closure, check_oracle, check_two_head_panels


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    bind(checker)
    check_oracle()
    check_heads()
    check_two_head_panels()
    check_compressor()
    check_explicit_prefixes()
    check_carries()
    check_common_phases()
    check_lifted_companion()
    check_boundaries()
    check_native_cycles()
    if not args.quick:
        check_head_panels()
        check_closure()
    print('Scope:', 'quick' if args.quick else 'full',
          '; original-record production and positive residual energy remain open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
