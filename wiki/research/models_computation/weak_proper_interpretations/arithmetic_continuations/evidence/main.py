"""Exact finite first tests for the remaining affine construction branches.

The tests do not establish the missing general variance, rigidity or invariant
set arguments. No numerical solver or numerical eigenvalue is used.
"""

from collections import deque
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def identity(d):
    return [[int(i == j) for j in range(d)] for i in range(d)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def mv(a, x):
    return [sum(t*u for t, u in zip(row, x)) for row in a]


def state(n, maps, seed):
    value = list(seed)
    for bit in bin(n)[3:]:
        value = mv(maps[int(bit)], value)
    return value


def quadratic(form, value):
    return sum(x*y for x, y in zip(value, mv(form, value)))


def carry_moments(multiplier, offset, length, maps, seed, form):
    if not (multiplier > 0 and multiplier % 2 and offset >= 0 and length >= 0):
        raise ValueError('invalid arithmetic carry inputs')
    d = len(seed)
    acc = {offset: (1, [row[:] for row in form])}
    for _ in range(length):
        following = {}
        for carry, (count, pulled) in acc.items():
            for bit in (0, 1):
                output = (multiplier*bit+carry) & 1
                new_carry = (multiplier*bit+carry)//2
                new_form = mm(transpose(maps[output]), mm(pulled, maps[output]))
                if new_carry not in following:
                    following[new_carry] = count, new_form
                else:
                    old_count, old_form = following[new_carry]
                    following[new_carry] = (old_count+count,
                        [[old_form[i][j]+new_form[i][j] for j in range(d)] for i in range(d)])
        acc = following
    count = sum(row[0] for row in acc.values())
    if count != 1 << length:
        raise ValueError('carry counts lost input mass')
    total_length = sum(count*(length+(multiplier+h).bit_length()-1) for h, (count, _) in acc.items())
    energy = sum(quadratic(pulled, state(multiplier+h, maps, seed)) for h, (_, pulled) in acc.items())
    return count, total_length, energy


def carry_tests(checker):
    maps = [[[2*int(i == (2*j+b) % 3) for j in range(3)] for i in range(3)] for b in (0, 1)]
    examples = [
        ('imbalance', [[[1, -1], [0, 1]], [[1, 1], [0, 1]]], [0, 1], [[1, 0], [0, 0]]),
        ('binary value', [[[2, 0], [0, 1]], [[2, 1], [0, 1]]], [1, 1], [[1, 0], [0, 0]]),
        ('hidden residue', maps, [0, 1, 0], [[1, 0, 0], [0, 0, 0], [0, 0, 0]]),
    ]
    for name, maps, seed, form in examples:
        for order in range(1, 9):
            multiplier = 3**order
            offset = 2*multiplier//3
            numerals = [multiplier*m+offset for m in range(128, 256)]
            direct = (128, sum(n.bit_length()-1 for n in numerals),
                      sum(quadratic(form, state(n, maps, seed)) for n in numerals))
            checker.check(f'{name}, multiplier 3^{order}: actual carry moments',
                          carry_moments(multiplier, offset, 7, maps, seed, form) == direct)
    _, maps, seed, form = examples[-1]
    for length in (7, 12, 20):
        checker.check(f'length {length}: residue-observability counterexample',
                      carry_moments(3, 1, length, maps, seed, form)[2] == 0
                      and carry_moments(1, 0, length, maps, seed, form)[2] > 0)


def potential_rows(modulus):
    inverse = pow(2, -1, modulus)
    states = [(2, 0)]
    seen = set(states)
    todo = deque(states)
    edges = []
    while todo:
        h, r = todo.popleft()
        s = (3*r-h+2) % modulus
        for b in (0, 1):
            e = (3*b+h) & 1
            following = ((3*b+h)//2, inverse*(r-1+b) % modulus)
            edges.append(((h, r), following, b, e, r, s))
            if following not in seen:
                seen.add(following)
                states.append(following)
                todo.append(following)
    index = {value: i for i, value in enumerate(states)}
    size = len(states)+2*modulus
    rows = []
    for old, new, bit, output, r, s in edges:
        row = [0]*size
        row[len(states)+output*modulus+s] += 1
        row[len(states)+bit*modulus+r] -= 1
        row[index[new]] -= 1
        row[index[old]] += 1
        rows.append(row)
    for b in (0, 1):
        rows.append([int(len(states)+b*modulus <= i < len(states)+(b+1)*modulus) for i in range(size)])
    return rows, len(states)+modulus


def potential_certificates(checker, assets):
    records = json.loads((assets/'residue_potential_weights.json').read_text())
    checker.check('five stated potential systems', [r['modulus'] for r in records] == [5, 7, 11, 13, 17])
    for record, support in zip(records, (13, 18, 32, 33, 47)):
        rows, target_index = potential_rows(record['modulus'])
        certificate = record['rowspace_certificate']
        indices = [entry['row'] for entry in certificate]
        valid = (len(certificate) == support and len(set(indices)) == support
                 and all(type(i) is int and 0 <= i < len(rows) for i in indices))
        checker.check(f"modulus {record['modulus']}: certificate inputs", valid)
        if not valid:
            raise ValueError('invalid potential certificate')
        result = [F(0)]*len(rows[0])
        for entry in certificate:
            coefficient = F(entry['coefficient'])
            result = [x+coefficient*y for x, y in zip(result, rows[entry['row']])]
        checker.check(f"modulus {record['modulus']}: exact c1[0] row identity",
                      result == [int(i == target_index) for i in range(len(result))])


def periodic_tests(checker):
    maps = [[[F(6, 5), F(1, 20)], [F(1, 20), F(11, 10)]],
            [[F(11, 10), F(1, 20)], [F(1, 20), F(6, 5)]]]
    def product(numerator, denominator):
        period = 1
        while pow(2, period, denominator) != 1:
            period += 1
        block = numerator*((1 << period)-1)//denominator
        value = identity(2)
        for i in range(period):
            value = mm(value, maps[(block >> i) & 1])
        return value
    def determinant(a):
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    for denominator, difference in ((11, F(0)), (17, F(-28037, 10000000)), (31, F(-12121, 400000))):
        left, right = product(1, denominator), product(3, denominator)
        checker.check(f'denominator {denominator}: exact periodic rate discriminator',
                      determinant(left) == determinant(right)
                      and right[0][0]+right[1][1]-left[0][0]-left[1][1] == difference
                      and all(x > 0 for a in (left, right) for row in a for x in row))


def nonidempotent_certificates(checker, assets):
    records = json.loads((assets/'nonidempotent_dual_weights.json').read_text())
    checker.check('three specified nonidempotent witnesses', len(records) == 3)
    for number, record in enumerate(records):
        spec = record['spec']
        a0 = [[1, F(spec['a']), F(spec['b'])], [0, F(spec['lam']), F(spec['c'])], [0, 0, 0]]
        a1 = [[1, 1, 0], [0, 1, 1], [0, 0, 1]]
        c0, c1 = list(map(F, spec['c0'])), [0, 0, 1]
        @lru_cache(None)
        def actual(n):
            if n == 1:
                return (0, 0, 0)
            old = actual(n//2)
            return tuple(x+y for x, y in zip(mv(a1 if n & 1 else a0, old), c1 if n & 1 else c0))
        def feature(z):
            return [z[i]*z[j]*(1 if i == j else 2) for i in range(3) for j in range(i, 3)]
        total, length, valid = [F(0)]*6, F(0), True
        for entry in record['certificate']:
            weight = F(entry['weight'])
            valid = valid and weight > 0
            kind, *args = entry['condition']
            if kind == 'edge':
                n, target = args
                valid = valid and type(n) is int and n >= 3 and target == ((3*n+1)//2 if n & 1 else n//2)
                row = [x-y for x, y in zip(feature(actual(n)), feature(actual(target)))]
                rhs = target.bit_length()-n.bit_length()
            elif kind == 'psd':
                row, rhs = feature(list(map(F, args[0]))), 0
            else:
                raise ValueError('invalid dual condition')
            total = [x+weight*y for x, y in zip(total, row)]
            length += weight*rhs
        checker.check(f'nonidempotent example {number}: positive exact dual contradiction',
                      valid and total == [0]*6 and length == 1 and mm(a0, a0) != a0)


def parity_weight_identity(checker):
    for length in range(1, 13):
        weights = []
        for residue in range(1 << length):
            n, ones = residue, 0
            for _ in range(length):
                bit = n & 1
                ones += bit
                n = (3*n+1)//2 if bit else n//2
            weights.append(F(3**ones, 4**length))
        half = 1 << (length-1)
        primitive_average = sum((weights[r]-weights[r+half])**2 for r in range(half))
        checker.check(f'length {length}: primitive Fourier mean-square via exact Parseval',
                      sum(weights) == 1 and primitive_average == F(1, 4)*F(5, 8)**(length-1))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE/'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        carry_tests(checker)
        potential_certificates(checker, args.assets)
        periodic_tests(checker)
        nonidempotent_certificates(checker, args.assets)
        parity_weight_identity(checker)
    except (OSError, ValueError, KeyError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
