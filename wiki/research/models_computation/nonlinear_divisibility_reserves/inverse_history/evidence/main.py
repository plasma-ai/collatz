"""Exact evidence for inverse-history reserves and their scoped obstructions.

From the repository root, run:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py

The default and --quick run all seven finite legs. --part selects a stated
subset. Python integers and Fraction arithmetic replay literal parity/halt
guards, actual inverse roots, joint residue identities, shadow intervals,
periodic defects, unpaid creation edges, exact Hankel minors, and guarded
rank first tests on all three partial maps. Runtime is about half a minute on an
ordinary workstation, with no network or private inputs. The proofs, not
this finite battery, justify universal statements; no global clock floor or
Collatz solution is certified. Outputs are disposable and ignored.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    added_guards,
    guarded_period,
    hankel,
    joint_domains,
    periodic_budget,
    root_compensation,
    template_credit,
)

BASE = Path(__file__).resolve().parent
LEGS = {
    'joint_domains': joint_domains.check,
    'root_compensation': root_compensation.check,
    'hankel': hankel.check,
    'periodic_budget': periodic_budget.check,
    'template_credit': template_credit.check,
    'guarded_period': guarded_period.check,
    'added_guards': added_guards.check,
}


def check_witnesses(name: str, output: Path, checker: Checker) -> None:
    """Compare regenerated native witnesses with the retained exact inputs."""
    fixtures = json.loads((BASE / 'assets' / 'fixtures.json').read_text())
    if name == 'template_credit':
        result = json.loads((output / 'template_credit.json').read_text())
        checker.check(
            'retained creation roots and successors',
            result['counterexamples'] == fixtures[name],
        )
    elif name == 'joint_domains':
        result = json.loads((output / 'joint_domains.json').read_text())
        checker.check(
            'retained narrow-band native source',
            result['narrow_band_native_counterexample'] == fixtures['narrow_band'],
        )
        checker.check(
            'four retained native control cycles',
            result['controls'] == fixtures['controls'],
        )
        checker.check(
            'declared complete word/cut coverage',
            result['two_sided_checks'] == 20480 and result['clock_edges'] == 18434,
        )
    elif name == 'hankel':
        result = json.loads((output / 'hankel.json').read_text())
        actual = [
            {k: row[k] for k in retained}
            for row, retained in zip(
                result['msequence_minors'], fixtures[name], strict=True
            )
        ]
        checker.check('retained native Hankel witnesses', actual == fixtures[name])


def main() -> int:
    """Run every selected leg and propagate failures, including under -O."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--part', choices=list(LEGS))
    args = parser.parse_args()
    checker = Checker()
    for name, function in LEGS.items():
        if args.part is not None and args.part != name:
            continue
        output = BASE / 'output' / name
        output.mkdir(parents=True, exist_ok=True)
        try:
            function(output)
            checker.check(name, True)
            check_witnesses(name, output, checker)
        except (
            ArithmeticError,
            AssertionError,
            ValueError,
            KeyError,
            IndexError,
            OSError,
        ) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
