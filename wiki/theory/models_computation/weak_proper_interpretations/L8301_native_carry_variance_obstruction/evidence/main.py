"""Exact carry interfaces, contraction ranks, trace obstruction and exceptions.

Rational and finite-field arithmetic only. These finite interfaces supplement,
but do not certify, the asymptotic variance or O(3) classification proofs.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser

EDGES = [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 1),
         (1, 2, 0, 0), (2, 1, 1, 0), (2, 2, 1, 1)]
PRIME = 1000003


def eye(d):
    return [[int(i == j) for j in range(d)] for i in range(d)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def word(bits, rotations):
    out = eye(len(rotations[0]))
    for bit in bits:
        out = mm(rotations[int(bit)], out)
    return out


def rank(a, prime):
    a = [row[:] for row in a]
    pivot = 0
    for column in range(len(a[0])):
        selected = next((row for row in range(pivot, len(a)) if a[row][column] % prime), None)
        if selected is None:
            continue
        a[pivot], a[selected] = a[selected], a[pivot]
        inverse = pow(a[pivot][column], -1, prime)
        a[pivot] = [x * inverse % prime for x in a[pivot]]
        for row in range(pivot + 1, len(a)):
            coefficient = a[row][column]
            if coefficient:
                a[row] = [(x-coefficient*y) % prime for x, y in zip(a[row], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def operators(rotations, prime):
    d = len(rotations[0])
    reduced = [[[F(x).numerator * pow(F(x).denominator, -1, prime) % prime
                 for x in row] for row in r] for r in rotations]
    size = 3*d*d
    average = [[0] * size for _ in range(size)]
    difference = [[0] * size for _ in range(size)]
    incoming = [[(h, b, e) for h, k, b, e in EDGES if k == vertex] for vertex in range(3)]
    for k in range(3):
        if len(incoming[k]) != 2:
            raise ValueError('carry vertex does not have two inputs')
        for i, (h, b, e) in enumerate(incoming[k]):
            for row in range(d):
                for column in range(d):
                    dest = k*d*d + row + d*column
                    for u in range(d):
                        for v in range(d):
                            source = h*d*d + u + d*v
                            coefficient = reduced[b][row][u] * reduced[e][column][v] % prime
                            average[dest][source] = (average[dest][source] + coefficient*pow(2, -1, prime)) % prime
                            difference[dest][source] = (difference[dest][source] + (1 if i == 0 else -1)*coefficient) % prime
    return average, difference


def ranks(rotations, powers):
    average, difference = operators(rotations, PRIME)
    stack = []
    power = difference
    result = []
    for _ in range(powers):
        stack += power
        result.append(rank(stack, PRIME))
        power = [[x % PRIME for x in row] for row in mm(power, average)]
    return result


def carry_interfaces(checker):
    for length in range(1, 11):
        paths = [(h, 1, 3+h, h, '') for h in range(3)]
        for _ in range(length):
            paths = [(k, 2*x+b, 2*y+e, initial, bits+str(e))
                     for h, x, y, initial, bits in paths
                     for old, k, b, e in EDGES if old == h]
        valid = len(paths) == 3*(1 << length) and all(y == 3*x+h for h, x, y, _, _ in paths)
        valid = valid and all(sorted(x for k, x, _, _, _ in paths if k == h)
                              == list(range(1 << length, 1 << (length+1))) for h in range(3))
        valid = valid and all(len({bits for _, _, _, initial, bits in paths if initial == h})
                              == 1 << length for h in range(3))
        checker.check(f'length {length}: actual prefixes and both marginal laws', valid)


def exact_contractions(checker):
    checker.check('finite-field modulus is prime',
                  all(PRIME % divisor for divisor in range(2, 1001)))
    r0 = [[1, 0, 0], [0, F(3, 5), F(-4, 5)], [0, F(4, 5), F(3, 5)]]
    r1 = [[F(5, 13), 0, F(12, 13)], [0, 1, 0], [F(-12, 13), 0, F(5, 13)]]
    a = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    b = [[0, 0, -1], [-1, 0, 0], [0, 1, 0]]
    checker.check('both rational pairs are orthogonal',
                  all(mm(transpose(r), r) == eye(3) for r in (r0, r1, a, b)))
    checker.check('distinct rational axes have strict carry contraction', ranks([r0, r1], 2) == [26, 27])
    checker.check('tetrahedral pair has strict carry contraction', ranks([a, b], 3) == [22, 26, 27])
    h = 0
    valid = True
    for bit, output in zip('000011', '001001'):
        edge = next((edge for edge in EDGES if edge[0] == h and edge[2:] == (int(bit), int(output))), None)
        if edge is None:
            valid = False
            break
        h = edge[1]
    checker.check('six-edge trace contradiction uses a closed carry path', valid and h == 0)
    checker.check('incompatible exact traces',
                  trace(word('000011', [a, b])) == -1 and word('001001', [a, b]) == eye(3))
    checker.check('identical-rotation control has an exact constant section',
                  all(mm(r0, mm(eye(3), transpose(r0))) == eye(3) for _ in EDGES))


def exceptional_section(checker):
    def reduced_permutation(offset):
        return [[int(row == (2*i+offset) % 5) - int(row == (8+offset) % 5)
                 for i in range(4)] for row in range(4)]
    rotations = [reduced_permutation(1), reduced_permutation(0)]
    gram = [[1+int(i == j) for j in range(4)] for i in range(4)]
    inverse = [[F(int(i == j))-F(1, 5) for j in range(4)] for i in range(4)]
    sections = [reduced_permutation(2*h+1) for h in range(3)]
    covariance = [mm(section, inverse) for section in sections]
    checker.check('four-dimensional metric and its inverse', mm(gram, inverse) == eye(4))
    checker.check('reduced residue maps preserve the positive metric I+J',
                  all(mm(transpose(r), mm(gram, r)) == gram for r in rotations))
    checker.check('nonzero coherent carry sections on all six edges',
                  all(mm(rotations[b], sections[h]) == mm(sections[k], rotations[e])
                      and mm(rotations[b], mm(covariance[h], transpose(rotations[e]))) == covariance[k]
                      for h, k, b, e in EDGES) and any(any(row) for row in covariance[0]))


def scalar_interfaces(checker):
    def shortcut(n, a=3, c=1):
        return (a*n+c)//2 if n & 1 else n//2
    cycle = [47, 31, 62, 41, 20, 13, 26, 53, 107, 71, 47]
    weights = [0, 0, 0, -1, 0, 0, 1, 1, 0, 0]
    checker.check('reducible scalar positive cycle',
                  sum(weights) == 1 and all((w == 0 and shortcut(b) == a)
                                           or (w == 1 and b == 2*a+1)
                                           or (w == -1 and a == 2*b+1)
                                           for a, b, w in zip(cycle, cycle[1:], weights)))
    def kappa(n):
        return sum((-1)**(i-(n % (1 << i)).bit_count())
                   for i in range(n.bit_length()) if n >> i & 1)
    checker.check('reflection-complement words isolate the planar drift',
                  (kappa(35), kappa(105), (35).bit_count(), (105).bit_count()) == (1, 0, 3, 4))
    checker.check('bounded arithmetic controls',
                  [shortcut(n, 3, -1) for n in (5, 7, 10)] == [7, 10, 5]
                  and [shortcut(n, 5, 1) for n in (1, 3, 8, 4, 2)] == [3, 8, 4, 2, 1])


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    try:
        carry_interfaces(checker)
        exact_contractions(checker)
        exceptional_section(checker)
        scalar_interfaces(checker)
    except (ValueError, TypeError, IndexError, ArithmeticError) as error:
        checker.check('execution', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
