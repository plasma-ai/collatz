"""Optional synthesis of a retained necessary formula, never a universal certificate.

Defaults to the unresolved weak-zero genuine-min three-counter formula.
All output goes to an explicit path or ignored evidence/output/. The case
definitions and exact failed models are inputs; cached solver verdicts are not.
"""

from pathlib import Path
import argparse
import json
import z3
from util.sparse_formula import build


def main():
    root = Path(__file__).resolve().parent
    cases = json.loads((root / 'assets/sparse_cases.json').read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--case', choices=sorted(cases), default='weak_growth_genuine_min_three'
    )
    parser.add_argument('--seconds', type=int, default=45)
    parser.add_argument('--seed', type=int, default=1)
    parser.add_argument(
        '--output', type=Path, default=root / 'output/sparse_candidate.json'
    )
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    if args.list:
        print('\n'.join(sorted(cases)))
        return 0
    if args.seconds <= 0:
        parser.error('--seconds must be positive')
    solver, variables = build(cases[args.case])
    solver.set(timeout=args.seconds * 1000, random_seed=args.seed)
    status = solver.check()
    result = dict(
        case=args.case,
        status=str(status),
        config=cases[args.case],
        scope='finite necessary formula with unbounded real parameters',
    )
    if status == z3.unknown:
        result['reason'] = solver.reason_unknown()
    if status == z3.sat:
        model = solver.model()

        def evaluate(value):
            if value is None:
                return None
            if isinstance(value, list):
                return [evaluate(x) for x in value]
            got = model.eval(value, model_completion=True)
            return z3.is_true(got) if z3.is_bool(got) else str(got)

        result['candidate'] = {key: evaluate(value) for key, value in variables.items()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(str(status) + ': finite formula only; output ' + str(args.output))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
