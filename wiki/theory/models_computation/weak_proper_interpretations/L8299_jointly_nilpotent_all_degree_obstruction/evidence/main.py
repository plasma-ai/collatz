"""Finite exact residue, moment and native-witness checks for the written proof."""

from fractions import Fraction
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def shortcut(n):
    return (3*n+1)//2 if n & 1 else n//2


def imbalance(n):
    return 2*(n.bit_count()-1)-(n.bit_length()-1)


def value(n, kind, degree):
    digits = [int(bit) for bit in bin(n)[3:]]
    length = len(digits)
    if kind in ('elementary', 'mixed'):
        order = degree if kind == 'elementary' else 2
        coefficients = [1]+[0]*order
        for bit in digits:
            sign = 2*bit-1
            for k in range(order, 0, -1):
                coefficients[k] += sign*coefficients[k-1]
        readout = coefficients[order]
        if kind == 'mixed':
            readout += 3*length-2*imbalance(n)+7
    elif kind == 'inversion':
        readout = sum((2*i-length+1)*(2*bit-1) for i, bit in enumerate(digits))
    elif kind == 'weighted':
        readout = sum(i*(2*bit-1) for i, bit in enumerate(digits))
    else:
        raise ValueError('unknown witness family')
    return length+readout*readout


def residue_families(checker):
    for numerator, denominator, parity in ((-19, 11, (1, 1, 1, 0)), (-1, 1, (1,))):
        for length in (20, 40, 80, 200):
            residue = numerator*pow(denominator, -1, 1 << length) % (1 << length)
            offsets = []
            valid = True
            for prefix in (4, 5, 1234567):
                n = (prefix << length)+residue
                ones = 0
                for i in range(length):
                    valid = valid and n >= prefix and n % 2 == parity[i % len(parity)]
                    ones += n % 2
                    n = shortcut(n)
                offsets.append(n-3**ones*prefix)
            expected = 4 if numerator == -19 else length
            checker.check(f'residue {numerator}/{denominator}, length {length}',
                          valid and len(set(offsets)) == 1 and offsets[0] >= 0
                          and 2*residue.bit_count()-length == expected)
    numerator = -19
    states = []
    bits = []
    for _ in range(24):
        states.append(numerator)
        bit = numerator & 1
        bits.append(bit)
        numerator = (numerator-11*bit)//2
    checker.check('balanced digit period is an exact rational-state return',
                  bits[:4] == [1, 1, 1, 0] and bits[4:14] == [0, 1, 1, 1, 0, 1, 0, 0, 0, 1]
                  and states[4] == states[14])


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE / 'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        residue_families(checker)
        rows = json.loads((args.assets / 'native_witnesses.json').read_text())
        expected_families = [('elementary', degree) for degree in range(1, 7)] + [('inversion', 2), ('weighted', 2), ('mixed', 2)]
        checker.check('all nine retained witness families', [(r['kind'], r['degree']) for r in rows] == expected_families)
        for row in rows:
            n, target, before, after = row['witness']
            checker.check(f"{row['kind']} degree {row['degree']}: exact failing native edge",
                          n >= 3 and target == shortcut(n) and before < after
                          and value(n, row['kind'], row['degree']) == before
                          and value(target, row['kind'], row['degree']) == after)
            length, k = row['j'], row['K']
            residue = -19*pow(11, -1, 1 << length) % (1 << length)
            total = 0
            for m in range(1 << k, 1 << (k+1)):
                start = (m << length)+residue
                finish = start
                for _ in range(length):
                    finish = shortcut(finish)
                total += value(start, row['kind'], row['degree'])-value(finish, row['kind'], row['degree'])
            checker.check(f"{row['kind']} degree {row['degree']}: exact negative segment sum", total == row['total'] and total < 0)
        moments = []
        for h in range(1, 300):
            mean = Fraction(sum(imbalance(n) for n in range(h, 2*h)), h)
            correction = Fraction(sum(imbalance(n)**2-(n.bit_length()-1) for n in range(h, 2*h)), h)
            moments.append(abs(mean) <= 8 and abs(correction) <= 32)
        checker.check('finite interval checks of the proved uniform moment bounds', all(moments))
    except (OSError, ValueError, KeyError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
