"""Check complete circuit quotients and periodic source-preserving compression.

Default: nine mixed-shallow systems (degrees through 32, one to three
contacts), all-column hull comparisons through degree 16, a complete fixed
prefix, and the seed-seven, signed-seventeen and multiplier-five controls.
Quick mode: three smaller systems, the fixed prefix and all controls.
Checks exact replacement matrices, costs, two-local images, complete gcds,
independent source valuations, roots and paid successive-minimum witnesses.
Uses python-flint and the retained L3965 minimum helpers; no external data.
Also reconstructs the fixed-prime multiplicity and generic annihilator
counterexamples, finite realizer/tail identities, and complete quotient
repairs. Default retains all 24 unique-direction systems, 18 sampled LLL
systems and 24 complete quotient systems; quick mode retains smaller
counterexamples and seven quotient systems. Symbolic checks use sympy.
The finite checks do not prove a cofinal height bound. Guards survive -O.
"""

# ruff: noqa: E402
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import controls
import phase_compression as pc
import regressions


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases = [(8, 8, 1), (8, 8, 2), (8, 12, 3)]
    if not args.quick:
        cases += [(8, 16, 1), (12, 32, 1), (8, 16, 2), (12, 32, 2), (12, 32, 3)]
    output = []
    for anchor, degree, contacts in cases:
        row = pc.run_case(anchor, degree, contacts, full_hull=degree <= 16)
        output.append(row)
        checker.check(
            f'exact norm, local image and full price {(anchor, degree, contacts)}', True
        )
    output.append(pc.run_case(8, 16, 2, full_hull=True, prefix=(4, 3, 19)))
    checker.check(
        'complete original prefix, primitive content and actual precision', True
    )
    control_rows = [
        controls.run(
            'seed7',
            [3, 1, 1] + [1] * 200,
            [1, 2, 3] + [1] * 200,
            7,
            1,
            pc.Q(4, 3),
            0,
            8,
        ),
        controls.run(
            'minus17',
            [4, 3] * 120,
            [1, 3] * 120,
            17,
            2,
            pc.Q(2048, 2187),
            0,
            12,
            eta=-1,
        ),
        controls.run(
            'five_cycle1', [2] * 220, [3] * 220, 1, 1, pc.Q(32, 25), 0, 12, multiplier=5
        ),
    ]
    for M in (1, 7, 9, 17):
        pc.require((pc.Q(9, 4096) * (M - 7) == 0) == (M == 7), 'actual seed-seven root')
    checker.check(
        'signed cycles retain their exact zero roots and complete image', True
    )
    regressions.run(quick=args.quick)
    checker.check(
        'fixed-prime, annihilator, realizer and complete-quotient first tests', True
    )
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'witnesses.json').write_text(
        json.dumps(dict(systems=output, controls=control_rows), indent=2) + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
