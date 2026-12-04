"""Replay whole-word selection certificates and precisely bounded repairs.

Checks exact finite joins and decoders, all phases of the retained native
fixtures, a complete bounded offset graph, and the stated failure witnesses.
The analytic all-r conclusions require the accompanying proofs. No universal
unit selector, independent review or proof of L526 is asserted.

Full command from the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence/main.py
Dependencies: Python standard library, the repository tools harness and the
two local util modules. Arithmetic is integer or Fraction throughout.
Expected runtime is seconds to a few minutes, dominated by the stated
finite window joins. The owning pages specify every finite input range.
"""

from contextlib import redirect_stdout
from io import StringIO

from tools import Checker, evidence_parser
from util import continuation_checks as continuation
from util import word_checks as words


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--details', action='store_true',
                        help='print reconstructed arithmetic and finite counts')
    args = parser.parse_args()
    checker = Checker()
    checks = [
        ('power bounds, offset-235 certificate and native insertion controls', words.audit),
        ('complete same-type window joins on six native fixtures', words.rewrite),
        ('mechanical and single-valley connector first tests', words.upward),
        ('complete changed-type window joins', words.typechange),
        ('native parity spacing, reversal and transpose witnesses', words.structural),
        ('minimum bounds and full long-window certificates', words.minimum_bound),
        ('complete bounded offset-13 graph and all-windings obstruction', words.pure_insertion_control),
        ('source-dependent quotient returns for every bounded period', words.quotient_returns),
        ('valuation decoder and complete endpoint quotient ranges', words.valuation_selection),
        ('decoder equivalence to actual endpoints and odd counts', continuation.decoder_semantics),
        ('bounded quotient orbits with transient cycle extraction', continuation.basin_quotients),
        ('highest-bit prefix and unit open-path cap counterexample', continuation.high_bit),
        ('necessary replaced-source length estimates', continuation.edit_length),
        ('highest-bit seeds from every fixture phase', continuation.phase_high_bits),
        ('capped inverse reconstruction and greedy dead-end witnesses', continuation.inverse_quotients),
        ('backward integrality modulo the full power of 3', continuation.reverse_spacing),
        ('first changed-parity guard continuation counterexample', continuation.first_split_guard),
        ('complete smaller outputs and all-phase native controls', continuation.exact_outputs_and_controls),
    ]
    for name, run in checks:
        output = StringIO()
        try:
            with redirect_stdout(output):
                run()
        except Exception as error:
            checker.check(name, False, repr(error))
            print(output.getvalue(), end='')
        else:
            checker.check(name, True)
            if args.details:
                print(output.getvalue(), end='')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
