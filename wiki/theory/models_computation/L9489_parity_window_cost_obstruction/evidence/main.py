"""Check literal parity families, the register interface, and finite controls.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L9489_parity_window_cost_obstruction/evidence/main.py

Requires the project tools package and NumPy/SciPy for LP discovery.
Runtime is under a minute; --quick has the same coverage. The argument
for arbitrary readers is analytic, not a consequence of finite sampling.
All claimed contradictions are exact, including rational LP certificates.
No output files or network access are needed.
"""

from tools import Checker, evidence_parser

from util import families, finite_readers, registers


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    literal = families.run_checks()
    checker.check('93 contracting predecessor families', literal['predecessor_cases'] == 93)
    checker.check('15 exact same-length parity-run transfers', len(literal['shift_cases']) == 15)
    interface = registers.run_checks()
    checker.check('exact affine register identity on 4097 ordinary odd inputs',
                  interface['register_samples'] == 4097)
    checker.check('3928 whole-source odd-step window shifts',
                  interface['checked_shift_pairs'] == 3928)
    checker.check('four fixed-modulus collisions defeat residue-only registers',
                  len(interface['fixed_modulus_counterexamples']) == 4)
    finite = finite_readers.run_checks()
    checker.check('2624 unit odd edges outside W in the finite reader tests',
                  finite['edges'] == 2624)
    checker.check('no surviving normalized parity readers through three states',
                  not finite['parity_survivors'])
    checker.check('the three finite reader censuses cover 1,12,216 tables',
                  [sum(row['verdicts'].values()) for row in finite['parity_census']]
                  == [1, 12, 216])
    checker.check('joint radix-six digit and valuation features have an exact contradiction',
                  finite['joint6_result']['verdict'] == 'UNSAT_CERTIFIED')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
