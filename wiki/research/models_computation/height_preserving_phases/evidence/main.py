"""Run all finite fixtures in both modes; outputs do not replace analytic proofs."""

import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import tree, one_defect

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    data = {}
    operations = {
        'tree phase diagnostics': tree.certificates,
        'one-defect certificates': one_defect.certificates
    }
    for name, operation in operations.items():
        try:
            data[name] = operation()
            checker.check(name, True)
        except (ArithmeticError, RuntimeError, ValueError) as error:
            checker.check(name, False, str(error))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(data, indent=2) + '\n')
    print('Exact finite identities and floating diagnostics; no exponential bound.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
