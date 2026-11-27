"""Scoped exact coefficient, closure, reset-product and scalar Pade diagnostics."""
from tools import evidence_parser
from util.common import CHECKER, verify
from util.structure import coefficient_test, operator_test
from util.explicit import two_reset, pade_test

def main():
    args = evidence_parser(__doc__).parse_args()
    expected = {7: (326, 326, True, 4), 14: (3477, 3477, True, 1),
                21: (14701, 14703, False, 0), 28: (41987, 41987, True, 8),
                35: (96822, 96822, True, 1), 42: (192521, 192526, False, 0),
                49: (345400, 345400, True, 12)}
    for n in ((7, 14, 21) if args.quick else tuple(expected)):
        row = coefficient_test(n)
        verify(tuple(row[key] for key in ('tropical_min', 'det_v', 'unique', 'second_gap'))
               == expected[n], 'exact local determinant and assignment witness')
    for n in (7, 14):
        operator_test(n)
    for label, depth in [('h3', lambda j: 1+(j+2)//3),
                         ('automatic', lambda j: 1+j+j.bit_count()%2)]:
        for j in ((7, 14) if args.quick else (7, 14, 28, 56)):
            for degree in (1, 2):
                two_reset(label, depth, j, degree)
    for n in ((14,) if args.quick else (14, 28, 56)):
        pade_test(n, 3)
    pade_test(14, 5)
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
