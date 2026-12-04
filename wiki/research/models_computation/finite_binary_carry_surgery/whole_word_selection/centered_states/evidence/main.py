"""Exact centered-state evidence, with finite scope stated by each leg.

Integer and Fraction arithmetic; embedded word witnesses; no cached output.
The entry point checks the coefficient certificates, native cycles and all
declared finite domains. Infinite conclusions rely on the written reductions.
It does not prove arbitrary unit-source coverage or raise verification tier.
"""
from __future__ import annotations

from contextlib import redirect_stdout
from io import StringIO

from util import controls, finite_graph, grammars, smooth, states, structure

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    checker = Checker()
    cases = [
        ('all-type minimax supporting domain', structure.minimax_check),
        ('complete short centered libraries', structure.library_check),
        ('aligned swap covariance', structure.check_swap_pullback),
        ('finite compiler graph and inverse repair', finite_graph.check),
        ('B/H coefficient certificate', grammars.cap_certificate),
        ('B/H native closed examples', grammars.closed_checks),
        ('source-driven states and all-traversal control tails', states.tail_check),
        ('two-state coefficient certificate', grammars.formal_caps),
        ('two-state native closed examples', grammars.native_grammar),
        ('genuine period doubling', grammars.winding_witness),
        ('pinned constants and exact placement failure', grammars.pinned_certificates),
        ('complete 6-smooth scale repair and bounded windings', smooth.check),
        ('contracting all-j calibration', structure.old_all_j),
        ('finite 5x+1 height control', structure.control_finite_graph),
        ('original divisibility controls and offset235 certificate', controls.check),
    ]
    for name, run in cases:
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
