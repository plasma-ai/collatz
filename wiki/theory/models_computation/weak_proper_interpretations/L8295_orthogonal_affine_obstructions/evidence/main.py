"""Exact orthogonal affine covariance witnesses and scalar interfaces."""

from fractions import Fraction as Q
from pathlib import Path
import json

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def identity(d):
    return [[Q(int(i == j)) for j in range(d)] for i in range(d)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, x):
    return [sum(t * u for t, u in zip(row, x)) for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


def perm(images):
    return [[Q(int(i == images[j])) for j in range(len(images))] for i in range(len(images))]


def fixtures():
    rotation0 = [[Q(1), Q(0), Q(0)], [Q(0), Q(3, 5), Q(-4, 5)], [Q(0), Q(4, 5), Q(3, 5)]]
    rotation1 = [[Q(3, 5), Q(-4, 5), Q(0)], [Q(4, 5), Q(3, 5), Q(0)], [Q(0), Q(0), Q(1)]]
    return [
        ('permutation_three.json', 20, [perm([1, 2, 0]), perm([1, 0, 2])], 2),
        ('rational_rotations.json', 34, [rotation0, rotation1], 0),
        ('permutation_five.json', 63, [perm([(2*r+1) % 5 for r in range(5)]),
                                     perm([(2*r) % 5 for r in range(5)])], 4),
    ]


def step(n, a=3, sign=1):
    return n // 2 if n % 2 == 0 else (a*n+sign) // 2


def feature(n, maps):
    d = len(maps[0])
    blocks = [identity(d), [[Q(0) for _ in range(d)] for _ in range(d)],
              [[Q(0) for _ in range(d)] for _ in range(d)]]
    for bit in bin(n)[3:]:
        b = int(bit)
        blocks = [mm(maps[b], block) for block in blocks]
        for i in range(d):
            blocks[b+1][i][i] += 1
    return [[x for block in blocks for x in block[i]] for i in range(d)]


def replay(checker, folder, filename, count, expected_maps, order):
    data = json.loads((folder / filename).read_text())
    maps = [[[Q(str(x)) for x in row] for row in data[key]] for key in ('R0', 'R1')]
    starts, weights = data['starts'], [Q(x) for x in data['weights']]
    valid = (maps == expected_maps and len(starts) == len(weights) == count
             and len(set(starts)) == count and all(type(n) is int and n >= 3 for n in starts)
             and all(w > 0 for w in weights))
    checker.check(filename + ': exact inputs and positive native support', valid)
    if not valid:
        raise ValueError('invalid witness inputs: ' + filename)
    d = len(maps[0])
    checker.check(filename + ': orthogonality', all(mm(transpose(a), a) == identity(d) for a in maps))
    moment = [[Q(0) for _ in range(3*d)] for _ in range(3*d)]
    length = Q(0)
    for n, weight in zip(starts, weights):
        target = step(n)
        before, after = feature(n, maps), feature(target, maps)
        length += weight * (target.bit_length() - n.bit_length())
        for i in range(3*d):
            for j in range(3*d):
                moment[i][j] += weight * sum(after[k][i]*after[k][j] - before[k][i]*before[k][j] for k in range(d))
    target = [[Q(0) for _ in range(3*d)] for _ in range(3*d)]
    if order:
        power = identity(d)
        projector = [[Q(0) for _ in range(d)] for _ in range(d)]
        for _ in range(order):
            projector = [[projector[i][j] + power[i][j] for j in range(d)] for i in range(d)]
            power = mm(maps[1], power)
        checker.check(filename + ': odd finite-order projector', power == identity(d))
        square = mm(transpose(projector), projector)
        for i in range(d):
            for j in range(d):
                target[2*d+i][2*d+j] = square[i][j]
    else:
        target[8][8] = Q(1)
        checker.check(filename + ': fixed axis and nonfixed plane',
                      mv(maps[1], [Q(0), Q(0), Q(1)]) == [0, 0, 1]
                      and (1-maps[1][0][0])*(1-maps[1][1][1])-maps[1][0][1]*maps[1][1][0] != 0)
    checker.check(filename + ': complete rational covariance', moment == target)
    checker.check(filename + ': exact zero length balance', length == 0)
    theta = [Q(i-d, 3) for i in range(3*d)]
    bridge = True
    for n in range(1, 257):
        state = theta[:d]
        for bit in bin(n)[3:]:
            b = int(bit)
            state = [x+y for x, y in zip(mv(maps[b], state), theta[d+d*b:2*d+d*b])]
        bridge = bridge and state == mv(feature(n, maps), theta)
    checker.check(filename + ': independent actual affine-state bridge', bridge)


def scalar_interfaces(checker):
    cycle = [47, 31, 62, 41, 20, 13, 26, 53, 107, 71, 47]
    weights = [0, 0, 0, -1, 0, 0, 1, 1, 0, 0]
    valid = True
    for a, b, w in zip(cycle, cycle[1:], weights):
        valid = valid and ((w == 0 and step(b) == a)
                          or (w == 1 and b == 2*a+1)
                          or (w == -1 and a == 2*b+1))
    checker.check('positive scalar cycle', valid and sum(weights) == 1)
    checker.check('three elementary count pairs',
                  [(h.bit_count(), (3*h).bit_count()) for h in (5, 23, 11)] == [(2, 4), (4, 3), (3, 2)])
    concatenation = True
    for j in range(2, 41):
        for h in (5, 23, 11):
            joined = (h << (j+3)) + (1 << j) - 1
            concatenation = concatenation and (joined.bit_count(), (3*joined).bit_count()) == (h.bit_count()+j, (3*h).bit_count()+j)
    checker.check('carry-free extension of count pairs', concatenation)

    def kappa(h):
        return sum((-1)**(i-(h % (1 << i)).bit_count()) for i in range(h.bit_length()) if h >> i & 1)
    checker.check('two-dimensional word identity', (kappa(35), kappa(105)) == (1, 0))
    rotation = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]
    reflection = [[Q(1), Q(0)], [Q(0), Q(-1)]]
    exact = True
    for h in range(1, 257):
        v = [Q(1), Q(0)]
        for bit in bin(h)[2:]:
            v = mv(rotation if bit == '1' else reflection, v)
        exponent = kappa(h)
        expected = [Q(1), Q(0)]
        for _ in range(abs(exponent)):
            expected = mv(rotation if exponent >= 0 else transpose(rotation), expected)
        exact = exact and v == expected
    checker.check('complement action agrees with the angle formula', exact)
    controls = True
    for a, sign, orbit in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        controls = controls and [step(n, a, sign) for n in orbit] == orbit[1:] + orbit[:1]
    checker.check('bounded controls admit constant weak values', controls)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets', type=Path, default=HERE / 'assets')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        for fixture in fixtures():
            replay(checker, args.assets, *fixture)
        scalar_interfaces(checker)
    except (OSError, ValueError, TypeError, IndexError, KeyError, ArithmeticError) as err:
        checker.check('execution', False, str(err))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
