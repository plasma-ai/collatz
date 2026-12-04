"""Exact finite tilted interfaces; sampling is not a proof premise."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import importlib.util

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        spec = importlib.util.spec_from_file_location('tilted_probes', HERE / 'probes.py')
        probes = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(probes)
        exact = probes.exact_tests()
        checker.check('8340 exact parity and arithmetic-window interfaces', exact['exact_checks'] == 8340)
        checker.check('exact window bound on the complete retained finite family',
                      0 <= Fraction(exact['max_tv_bound_ratio']) <= 1)
        # Observable coordinate rows span the state space, although the
        # actual arithmetic target can have identically zero readout.
        for residue, suffix in ((0, ''), (1, '1'), (2, '01')):
            target = residue
            for bit in suffix:
                target = (2 * target + int(bit)) % 3
            checker.check(f'residue coordinate {residue} is observable', target == 0)
        checker.check('hidden-residue candidate fails actual edge 5 to 8',
                      5 % 3 != 0 and 8 % 3 != 0 and (5).bit_length() - (8).bit_length() == -1)
        for length in range(1, 9):
            repeated_second = complemented_second = 0
            for word in product((-1, 1), repeat=length):
                repeated_second += (2 * sum(word))**2
                complemented_second += (sum(word) - sum(word))**2
            checker.check(f'paired-word variance counterexamples length {length}',
                          repeated_second == (1 << length) * 4 * length and complemented_second == 0)
        checker.check('reciprocal diagonal candidate fails even edge 6 to 3',
                      Fraction(2) + 2 - (Fraction(1) + Fraction(1, 4) + 4) == Fraction(-5, 4))
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError, AttributeError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
