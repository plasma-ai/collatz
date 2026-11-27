"""Recompute finite phase-sensitive cycle certificates and counterexamples.

Run from the repository root with uv run --no-sync python and this path.
Default coverage is the source-qualified small-block calibration, literal
supplier counterexamples, complete transport windows, signed auxiliaries,
the global-height obstruction, proper-factor, swap and phase-pair tests,
fixed-modulus rounding, the nonseparation witness and auxiliary repair
diagnostics. Claim entry points select their documented section.
--section all runs all sections, including the complete 2^25-start correlation
calculation. --quick only omits that correlation calculation and reports it.
Arithmetic is integer/Fraction; the correlation calculation uses bounded int64
NumPy arrays (33 iterations from starts below 2^25 stay below 2^45).
No network, external files, Lean, success logs or private paths are consumed.
Normally seconds per section and under a few minutes for all sections; under
1 GiB working memory. The programs write no output files. Universal statements
rest on the proofs, and these are finite author checks, not independent review.
"""
import json

from tools import evidence_parser
from util import exact, transport, suppliers, auxiliary, height_obstruction, run_factors, word_operations, fixed_modulus


def main():
    sections = {
        'carries': exact.carries,
        'family': exact.family,
        'splits': exact.splits,
        'windows': exact.windows,
        'collisions': exact.collisions,
        'adic': exact.adic,
        'compact': exact.compact,
        'bounded_collision': exact.bounded_collision,
        'calibration': exact.calibration,
        'failures': exact.failures,
        'transport': transport.transport,
        'suppliers': suppliers.suppliers,
        'auxiliary': auxiliary.auxiliary,
        'height_obstruction': height_obstruction.height_obstruction,
        'run_factors': run_factors.run_factors,
        'swaps': word_operations.swaps,
        'overlaps': word_operations.overlaps,
        'pairs': word_operations.pairs,
        'fixed_modulus': fixed_modulus.fixed_modulus,
        'nonseparation': fixed_modulus.nonseparation,
        'auxiliary_repairs': fixed_modulus.auxiliary_repairs,
    }
    parser = evidence_parser(__doc__)
    parser.add_argument('--section', choices=['research', 'all', *sections], default='research')
    args = parser.parse_args()
    names = list(sections) if args.section == 'all' else (
        ['calibration', 'failures', 'transport', 'suppliers', 'auxiliary',
         'height_obstruction', 'run_factors', 'swaps', 'overlaps', 'pairs',
         'fixed_modulus', 'nonseparation', 'auxiliary_repairs']
        if args.section == 'research' else [args.section])
    for name in names:
        result = sections[name](quick=args.quick) if name == 'windows' else sections[name]()
        print(name, json.dumps(result, sort_keys=True), flush=True)
    return exact.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
