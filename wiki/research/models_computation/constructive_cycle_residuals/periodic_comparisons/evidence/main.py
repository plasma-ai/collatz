"""Replay periodic comparison constructions, finite minima, fibres and controls.

Exact Python integers and Fraction; no external data or optional packages.
The default and --quick have the same coverage: two full minimal-length
catalogues, literal stored witnesses, inverse-decoder cross-checks through
12 bits, all constants through 7 bits, 20 source fibre subjects, 30 boundary
swaps, 15 integral native repetitions, and two padding families through t=24.
Run from the repository root with uv run --no-sync python followed by this
file's repository-relative path. Expected runtime: under two minutes on an
ordinary workstation, single threaded, below 4 GiB. No finite test proves
ordinary-source forcing. Explicit guards remain active under python -O.
"""
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util import checks, inverse, transfer

HERE = Path(__file__).resolve().parent


def witnesses():
    records = json.loads((HERE/'assets'/'witnesses.json').read_text())
    checks.need(len(records) == 2, 'two complete stored witnesses')
    for expected in records:
        actual = checks.check_certificate(expected['word'], expected['bits'], expected['rotation'])
        checks.need(actual == expected, 'all source, residual, literal and cost fields')


def minimal_lengths():
    subjects = [([1,1,1,2,3],33),([1,1,1,3,2],50)]
    for word, length in subjects:
        D,rho = checks.word_data(word)
        checks.need(all(x>D for x in rho), 'all-zero comparisons cannot be small')
        powers = [3**k for k in range(length+1)]
        for n in range(1,length):
            checks.need(next(inverse.candidates(word,n,powers),None) is None,
                        f'no reduced comparison at length {n} for {word}')
        checks.need(next(inverse.candidates(word,length,powers),None) is not None,
                    'the claimed first length succeeds')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    groups = [
        ('literal witnesses, original numerators, and exact costs', witnesses),
        ('shortest comparisons across complete odd-rotation lists', minimal_lengths),
        ('inverse catalogue versus exhaustive binary comparisons', inverse.selftest),
        ('native controls and normalized affine-fibre interfaces', checks.verify_interfaces),
        ('prefix fibres, tail correction, boundaries and transport failures', transfer.verify_transfer),
    ]
    for label, operation in groups:
        try:
            operation()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
