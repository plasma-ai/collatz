"""Exact finite tests for necklace rigidity repairs; no asymptotic claim."""

import itertools
import json
from pathlib import Path

import sympy as sp

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def finite_semigroup(check, generators, expected, dimension):
    seen = {tuple(sp.eye(dimension))}
    todo = [sp.eye(dimension)]
    while todo:
        value = todo.pop()
        for generator in generators:
            result = generator * value
            key = tuple(result)
            if key not in seen:
                seen.add(key)
                todo.append(result)
                if len(seen) > expected:
                    raise ValueError('semigroup exceeded declared finite closure')
    matrices = [sp.Matrix(dimension, dimension, key) for key in seen]
    check.check('complete finite semigroup', len(seen) == expected)
    check.check('constant spectral radius', all(
        max(abs(value) for value in matrix.eigenvals()) == 1 for matrix in matrices))
    algebra = sp.Matrix.hstack(*[sp.Matrix(dimension*dimension, 1, key) for key in seen])
    check.check('full matrix algebra proves irreducibility', algebra.rank() == dimension**2)
    check.check('singular members present', any(matrix.det() == 0 for matrix in matrices))


def matrix_controls(check):
    finite_semigroup(check, (sp.Matrix([[0, -1], [1, 0]]),
                             sp.Matrix([[1, 1], [0, 0]])), 12, 2)
    finite_semigroup(check, (sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]),
                             sp.Matrix([[1, 1, -1], [0, 0, 0], [0, 0, 0]])), 21, 3)
    zero = sp.Matrix([[0, 2], [sp.Rational(1, 2), 0]])
    one = sp.Matrix([[0, sp.Rational(1, 2)], [2, 0]])

    def product(word):
        result = sp.eye(2)
        for bit in word:
            result = (one if bit == '1' else zero)*result
        return result

    for length in (1, 3, 5, 7):
        for word in itertools.product('01', repeat=length):
            value = product(word)
            check.check('odd antidiagonal involution', value**2 == sp.eye(2)
                        and value.trace() == 0 and value.det() == -1)
    check.check('even word exposes growth', product('01') == sp.diag(sp.Rational(1, 4), 4))
    check.check('even-period repair detects unequal rates',
                product('00010101') == sp.diag(sp.Rational(1, 64), 64)
                and product('00111111') == sp.eye(2))
    orbit, value = [], 21
    while value not in orbit:
        orbit.append(value)
        value = 3*value % 255
    check.check('actual multiplication-three cycle at even period', value == 21 and 63 in orbit)


def counts(value, length, block):
    mask = (1 << length)-1
    rotated = [((value << k) | (value >> (length-k))) & mask if k else value
               for k in range(block)]
    result = []
    for pattern in range(1 << block):
        positions = mask
        for k, bits in enumerate(rotated):
            positions &= bits if pattern & (1 << k) else bits ^ mask
        result.append(positions.bit_count())
    return result


def score(value, length):
    return max(abs(8*count-length*(8 >> block)) for block in (1, 2, 3)
               for count in counts(value, length, block))


def cyclic_blocks(check, records):
    check.check('declared exponent coverage', [item['p'] for item in records]
                == list(range(3, 20, 2)) + [31])
    for record in records[:-1]:
        length = record['p']
        modulus = (1 << length)-1
        seen = bytearray(modulus)
        rows = []
        for representative in range(1, modulus):
            if seen[representative]:
                continue
            todo = [representative]
            seen[representative] = 1
            best, bestword, size = 100000, 0, 0
            while todo:
                value = todo.pop()
                size += 1
                current = score(value, length)
                if current < best:
                    best, bestword = current, value
                for target in (2*value % modulus, 3*value % modulus):
                    if not seen[target]:
                        seen[target] = 1
                        todo.append(target)
            rows.append({'rep': representative, 'size': size, 'score': best,
                         'word': format(bestword, f'0{length}b')})
        check.check(f'complete orbit optima at exponent {length}',
                    rows == record['orbits'] and record['denominator_for_score'] == 8*length)

    record = records[-1]
    modulus = (1 << 31)-1
    order = 715827882
    factors = (2, 3, 7, 11, 31, 151, 331)
    check.check('prime modulus at exponent thirty-one',
                all(modulus % divisor for divisor in range(3, 46341, 2)))
    check.check('complete subgroup order factorization', sp.prod(factors) == order)
    check.check('exact order of three', pow(3, order, modulus) == 1 and all(
        pow(3, order//prime, modulus) != 1 for prime in factors))
    check.check('two lies in the subgroup of index three',
                order % 31 == 0 and pow(2, 31, modulus) == 1 and 2 != 1)
    labels = set()
    for label, word in record['witnesses'].items():
        value = int(word, 2)
        labels.add(pow(value, order, modulus))
        check.check('optimal actual word in the recorded coset', len(word) == 31
                    and 0 < value < modulus and pow(value, order, modulus) == int(label)
                    and score(value, 31) == 7)
    check.check('all three cosets covered optimally', len(labels) == 3
                and record['optimal_score'] == 7 and record['denominator_for_score'] == 248)


def actual_controls(check):
    for cycle in ((5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)):
        negative, native, odd = cycle[0], 2**30-cycle[0], 0
        for step, expected in enumerate(cycle):
            check.check('bounded signed cycle', negative == expected)
            if negative & 1:
                negative = (3*negative-1)//2
                odd += 1
            else:
                negative //= 2
            native = (3*native+1)//2 if native & 1 else native//2
            check.check('literal finite negative-integer transport',
                        native == 3**odd*2**(29-step)-negative and native > 0)
        check.check('signed control returns', negative == cycle[0])
    for length in range(1, 31):
        lower, upper = 3*4**length, 4*4**length
        m = (lower+3**length)//3**length
        target = 3**length*m-1
        value = 2**length*m-1
        check.check('leading-prefix cylinder contains far endpoint', lower <= target < upper)
        for _ in range(length):
            check.check('native odd step above bounded tail', value >= 3 and value & 1 == 1)
            value = (3*value+1)//2
        check.check('exact finite climb', value == target)

    a = sp.Rational(1, 2)
    zero = sp.Matrix([[1, -1, 0], [0, a, -1], [a-1, 1-a, 0]])
    one = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    values = [sp.zeros(3, 1), sp.zeros(3, 1)]
    for n in range(2, 771):
        values.append(zero*values[n//2] if n % 2 == 0
                      else one*values[n//2]+sp.Matrix([0, 0, 1]))
    basis, rank = [], 0
    for n in range(1, 257):
        column = sp.Matrix.vstack(values[n], values[3*n], values[3*n+1],
                                  values[3*n+2], sp.ones(1, 1))
        matrix = sp.Matrix.hstack(*basis, column)
        new_rank = matrix.rank()
        if new_rank > rank:
            basis.append(column)
            rank = new_rank
        if rank == 13:
            break
    check.check('joint homogeneous span exceeds the single-state span', rank == 13)


def scaled_resets(check):
    t = sp.Symbol('t')
    a = sp.Rational(1, 2)
    base = sp.Matrix([[1, -1, 0], [0, a, -1], [a-1, 1-a, 0]])
    one = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    row = sp.Matrix([[0, 0, 1]])
    records = json.loads((HERE/'assets/scaled_resets.json').read_text())
    check.check('four specified damping repairs',
                [(item['scale'], item['p']) for item in records]
                == [('1/8', 11), ('1/4', 9), ('1/2', 9), ('3/4', 3)])
    for record in records:
        scale = sp.Rational(record['scale'])
        length = record['p']
        zero = scale*base
        source = (zero*one)**((length-1)//2)*zero
        target = zero*one**(length-1)
        trace, determinant = sp.Rational(record['source_trace']), sp.Rational(record['source_det2'])
        target_trace = sp.Rational(record['target_trace'])
        target_determinant = sp.Rational(record['target_det2'])
        check.check('exact damped source polynomial', sp.expand(
            source.charpoly(t).as_expr()-t*(t*t-trace*t+determinant)) == 0)
        check.check('strict Schur stability of damped source',
                    1-determinant > 0 and 1-trace+determinant > 0
                    and 1+trace+determinant > 0)
        check.check('exact damped target polynomial', sp.expand(
            target.charpoly(t).as_expr()-t*(t*t-target_trace*t+target_determinant)) == 0)
        check.check('damped target expands', target_determinant > 1
                    or 1-target_trace+target_determinant < 0
                    or 1+target_trace+target_determinant < 0)
        check.check('damped target growing modes have last coordinate',
                    sp.Matrix.vstack(row, row*target, row*target**2).det() != 0)
        check.check('same carry-zero literal block transfer',
                    3*((2**length-2)//3) == 2**length-2)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    try:
        matrix_controls(check)
        actual_controls(check)
        scaled_resets(check)
        cyclic_blocks(check, json.loads((HERE/'assets/cyclic_blocks.json').read_text()))
    except (ValueError, KeyError, TypeError, IndexError, OSError, ArithmeticError) as error:
        check.check('execution', False, str(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
