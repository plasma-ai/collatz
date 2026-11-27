"""Verify L1570's four-function certificate and its complete source prices.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integer and Fraction arithmetic, the adjacent coefficient asset,
and tools.Checker. Normally takes under thirty seconds. No external
mathematical library or private file is required. Finite certificates imply
the infinite statements only through the written transport argument.
"""

from fractions import Fraction as F
from itertools import permutations
import json
from math import prod
from pathlib import Path

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)


def check(test, label):
    if not CHECKER.check(label, bool(test)):
        raise RuntimeError(label)


def trim(poly):
    poly = list(poly)
    while poly and not poly[-1]:
        poly.pop()
    return poly


def add(left, right):
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return trim(out)


def mul(left, right):
    if not left or not right:
        return []
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def value(poly, x):
    out = F(0)
    for coefficient in reversed(poly):
        out = out * x + coefficient
    return out


def sign(perm):
    return (-1) ** sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm)))


def determinant(matrix):
    return sum(sign(perm) * prod(matrix[i][j] for i, j in enumerate(perm)) for perm in permutations(range(len(matrix))))


def polynomial_determinant(matrix):
    out = []
    for perm in permutations(range(len(matrix))):
        term = [sign(perm)]
        for i, j in enumerate(perm):
            term = mul(term, matrix[i][j])
        out = add(out, term)
    return out


def rs(j):
    return (-1) ** ((j & (j >> 1)).bit_count())


def functions(length):
    r = [rs(j) for j in range(length)]
    g = [0] * length
    for start, coefficient in ((9, 1), (15, -1)):
        while start < length:
            g[start] = coefficient
            start *= 2
    return [[1] + [0] * (length - 1), r, [(-1) ** j * v for j, v in enumerate(r)], g]


def certificate_valid(rows):
    if len(rows) != 4 or any(len(row) != 4 for row in rows):
        return False
    fs = functions(96)
    for row in rows:
        contact = []
        for poly, series in zip(row, fs):
            contact = add(contact, mul(poly, series))
        if any(contact[:64]):
            return False
    return polynomial_determinant(rows) == [0] * 64 + [-735153752309760]


def transport(beta, n):
    a = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    z = beta
    for _ in range(n):
        m = [[1, 0, 0, 0], [0, 1, z, 0], [0, 1, -z, 0], [z**9 - z**15, 0, 0, 1]]
        a = [[sum(a[i][k] * m[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        z *= z
    return a


def source(p, q, digits, coset):
    modulus = q ** len(digits)
    ip = pow(p, -1, modulus)
    beta = q * ip % modulus
    bank = 0
    for bit in reversed(digits):
        bank = (beta * bank + bit) % modulus
    y = (-(p - q) * ip * bank) % modulus
    if coset is not None:
        y += ((coset - y) * pow(modulus, -1, p - q) % (p - q)) * modulus
    if y < 100:
        y += (p - q) * modulus
    return y


def states(p, q, digits, y):
    out = [y]
    for bit in digits:
        numerator = p * out[-1] + (p - q) * bit
        check(numerator % q == 0, 'every intermediate normalized state is integral')
        out.append(numerator // q)
    return out


def native(p, q, digits, ys):
    if (p, q) == (9, 8):
        xs, words = [2 * y - 5 for y in ys], ('110', '101')
    elif (p, q) == (243, 128):
        check(all((y - 106) % 115 == 0 for y in ys), 'complete native coset 106')
        xs, words = [36 * ((y - 106) // 115) + 31 for y in ys], ('1110110', '1101110')
    elif (p, q) == (2187, 2048):
        check(all(y % 139 == 0 for y in ys), 'complete native coset zero')
        xs, words = [128 * (y // 139) - 17 for y in ys], ('11110111000', '11110110100')
    else:
        return
    for x, target, bit in zip(xs, xs[1:], digits):
        check(x > 0, 'positive native source')
        for letter in words[bit]:
            check(x % 2 == int(letter), 'literal native parity guard')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        check(x == target, 'literal native block endpoint')


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    data = json.loads((Path(__file__).parent / 'assets/contact_rows.json').read_text())
    rows = data['rows']
    check(certificate_valid(rows), 'all contact equations and complete polynomial determinant')
    degrees = [max(len(poly) - 1 for poly in row) for row in rows]
    norms = [sum(abs(v) for poly in row for v in poly) for row in rows]
    check(degrees == [16] * 4, 'four degree-sixteen rows')
    check(norms == [3870296, 1915444, 206888, 75712], 'exact row norms')
    check(data['N'] == 64 and data['degrees'] == degrees and data['norms'] == norms, 'asset metadata agrees with computed certificate')
    contacts = []
    for row in rows:
        contact = []
        for poly, series in zip(row, functions(96)):
            contact = add(contact, mul(poly, series))
        contacts.append(next(i for i, coefficient in enumerate(contact) if coefficient))
    check(contacts == data['orders'] == [64]*4, 'exact first contact orders')
    check(data['determinant_constant'] == -735153752309760, 'determinant metadata')
    h = prod(sorted(norms)[1:])
    check(h == 1533730103496608512, 'largest three-row norm product')
    corrupted = json.loads(json.dumps(rows))
    corrupted[0][0][0] += 1
    check(not certificate_valid(corrupted), 'one changed coefficient is rejected')
    check(not certificate_valid(rows[:-1]), 'missing independent direction is rejected')

    for p, q, words, constants in (
        (9, 8, ('110', '101'), (5, 7)),
        (243, 128, ('1110110', '1101110'), (251, 287)),
        (2187, 2048, ('11110111000', '11110110100'), (2363, 2491)),
    ):
        for word, expected in zip(words, constants):
            slope, intercept = F(1), F(0)
            for bit in word:
                slope = slope * (3 if bit == '1' else 1) / 2
                intercept = (3*intercept+1)/2 if bit == '1' else intercept/2
            check(slope == F(p, q) and intercept == F(expected, q),
                  'universal native affine word coefficients')

    fs = functions(2048)
    one, r, s, g = fs
    for j in range(1024):
        check(r[2*j] == r[j] and r[2*j+1] == s[j], 'R dyadic equations')
        check(s[2*j] == r[j] and s[2*j+1] == -s[j], 'S dyadic equations')
    for j in range(2048):
        rhs = (1 if j == 9 else -1 if j == 15 else 0) + (g[j//2] if j % 2 == 0 else 0)
        check(g[j] == rhs, 'complete defect recursion')
        check(r[j] - 2*g[j] in (-1, 1), 'literal sign flip, no extra alphabet')
    panels = 0
    for p, q, coset in ((3, 2, None), (9, 8, None), (243, 128, 106), (2187, 2048, 0)):
        check((q**128 > p**111) == (q != 2), 'exact native price margins and three-halves control')
        beta = F(q, p)
        for t in (2, 4, 8, 16):
            n, length = t.bit_length() - 1, 64*t
            a = transport(beta, n)
            check(determinant(a) != 0, 'transport is invertible')
            d0, d = 15*t//2, 111*t//2
            check(all((v*p**d0).denominator == 1 for row in a for v in row), 'whole transport conductor')
            aux = [[value(poly, beta**t) for poly in row] for row in rows]
            check(determinant(aux) == -735153752309760 * beta**(64*t), 'full basis specialization')
            for sigma in (-1, 1):
                signs = [sigma*(r[j] - 2*g[j]) for j in range(length)]
                digits = [(v+1)//2 for v in signs]
                y = source(p, q, digits, coset)
                ys = states(p, q, digits, y)
                native(p, q, digits, ys)
                bank = p*(2*y+1)+(p-q)*value(signs, beta)
                check(bank == p*beta**length*(2*ys[-1]+1), 'complete bank with fixed original integer')
                initial = [p*(2*y+1), sigma*(p-q), 0, -2*sigma*(p-q)]
                row = [sum(initial[k]*a[k][j] for k in range(4)) for j in range(4)]
                check(sum(abs(v) for v in row) <= 2*p*(abs(y)+3), 'uniform real source-row price')
                integers = []
                for omit in range(4):
                    minor = determinant([row] + [aux[j] for j in range(4) if j != omit])
                    z = minor*p**d
                    check(z.denominator == 1, 'entire minor conductor')
                    check(z.numerator % (q**length) == 0, 'full binary precision of every source minor')
                    check(abs(z) <= 2*p*(abs(y)+3)*h*p**d, 'full real source and auxiliary price')
                    integers.append(z.numerator)
                check(any(integers), 'a useful minor exists at this same source and scale')
                check(q**length <= 2*p*(abs(y)+3)*h*p**d, 'finite cylinder pays the original source height')
                panels += 1
    check(panels == 32, 'exact finite-panel coverage')
    # Actual controls retain their own literal itineraries. No structured
    # prefix is silently assigned to them.
    y = 1
    ceiling = []
    for _ in range(32):
        bit = y % 2
        ceiling.append(bit)
        y = (3*y+bit)//2
        check(y > 0, 'genuine positive three-halves ceiling chain')
    for sigma in (-1, 1):
        coded = [(1+sigma*(r[j]-2*g[j]))//2 for j in range(32)]
        check(coded != ceiling, 'no false assignment to ceiling control')
        check(coded != [1]*32 and coded != [0]*32, 'constant fixed controls are outside the structured code')
    for multiplier, offset, start, period in ((3, -1, 5, 3), (5, 1, 13, 7)):
        x = start
        for _ in range(period):
            x = (multiplier*x+offset)//2 if x % 2 else x//2
        check(x == start, 'signed and quinary positive control cycles persist')
    print(f'Complete source panels: {panels}; all literal intermediate guards retained.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
