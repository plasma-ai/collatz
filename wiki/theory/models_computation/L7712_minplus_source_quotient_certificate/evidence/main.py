"""Replay the halving certificate and the finite-union scope example.

Run: uv run --no-sync python wiki/theory/models_computation/L7712_minplus_source_quotient_certificate/evidence/main.py
Exact integer arithmetic with None as genuine infinity, normally seconds.
Full and --quick check 97 finite certificate inequalities, all halving
inputs 2<=n<=10000, and the whole-cone swap identities. The theorem is a
sufficient implication. No all-input Collatz certificate is supplied.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.simulation import check, mm


def require(ok, message):
    if not ok:
        raise ValueError(message)


def halving():
    path = Path(__file__).resolve().parent / 'assets/halving_certificate.json'
    result = check(json.loads(path.read_text()))
    require(result['exact_matrix_inequalities'] == 97, 'Complete finite certificate count')


def union():
    c0, c1 = [[-1, -1], [None, None]], [[None, None], [-1, -1]]
    swap, identity = [[None, 0], [0, None]], [[0, None], [None, 0]]
    require(mm(swap, c0) == mm(c1, identity), 'Whole first cone maps to second')
    require(mm(swap, c1) == mm(c0, identity), 'Whole second cone maps to first')
    for c in (c0, c1):
        require([min(x for x in column if x is not None) for column in zip(*c)] == [-1, -1],
                'Both cones pay in every source column')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in [('complete halving simulation', halving),
                             ('finite union and whole-cone transitions', union)]:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
