"""Check exact finite presentations of the specified min-plus series.

Run: uv run --no-sync python wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/main.py
Python integer arithmetic and six exact linear-integer Z3 queries; normally
under a minute. Full and --quick have identical coverage. Check both suffix
invariants, all finite table and potential identities, the complete products,
and scalar evaluations for 1<=n<=10000. The proof supplies the all-word
implication; this is author evidence, not a Collatz descent certificate.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.quotients import (clipped_machine, dense_presentation, product, require,
                            sequential, sparse_invariants, value)

ASSETS = Path(__file__).resolve().parent / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def sparse():
    parameters = read('sparse_model.json')
    sparse_invariants(parameters)
    machines = [read(f'behavioural_{i}.json') for i in range(2)]
    for i in range(2):
        require(clipped_machine(parameters[i], i) == machines[i], 'Entire clipped machine')
        require(len(machines[i]['transitions']) == (16, 22)[i], 'Exact clipped state count')
        for n in range(1, 10001):
            require(value(parameters[i], n) == sequential(machines[i], n), 'Literal sparse replay')
    require(len(product(machines)) == 50, 'Complete clipped product')


def dense():
    parameters = read('dense_model.json')
    machines = []
    for i in range(2):
        old, new = read(f'dense_machine_{i}.json'), read(f'dense_minimized_{i}.json')
        certificate = read(f'dense_minimization_certificate_{i}.json')
        dense_presentation(parameters[i], old, new, certificate)
        require(len(old['transitions']) == (251, 978)[i], 'Dense closure count')
        require(len(new['transitions']) == (187, 529)[i], 'Dense reduced count')
        for n in range(1, 10001):
            require(value(parameters[i], n) == sequential(new, n), 'Literal dense replay')
        machines.append(new)
    require(len(product(machines)) == 20916, 'Complete reduced dense product')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in [('suffix clipping and exact sparse presentations', sparse),
                             ('dense closures and complete weighted quotient identities', dense)]:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
