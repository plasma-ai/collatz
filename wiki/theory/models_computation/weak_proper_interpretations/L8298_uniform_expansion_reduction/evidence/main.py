"""Exact interfaces for the uniformly expanding affine reductions."""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def mv(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def inverse(a):
    det = a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return [[a[1][1]/det, -a[0][1]/det], [-a[1][0]/det, a[0][0]/det]]


def add(a, b):
    return [x+y for x, y in zip(a, b)]


def native_segment(checker):
    valid = True
    for k in range(2, 101):
        n = 2**k-1
        for i in range(k):
            valid = valid and n == 3**i * 2**(k-i)-1 and n >= 3 and n % 2 == 1
            n = (3*n+1)//2
        valid = valid and n == 3**k-1
    checker.check('literal native all-ones segments', valid)


def inverse_series(checker):
    maps = [[[Q(2), Q(0)], [Q(0), Q(-2)]],
            [[Q(6, 5), Q(-8, 5)], [Q(8, 5), Q(6, 5)]]]
    translations = [[Q(1), Q(-2)], [Q(3), Q(1)]]
    inverses = list(map(inverse, maps))
    ident = [[Q(1), Q(0)], [Q(0), Q(1)]]
    checker.check('noncommuting conformal fixtures have exact inverses',
                  all(mm(a, b) == ident for a, b in zip(maps, inverses))
                  and mm(maps[0], maps[1]) != mm(maps[1], maps[0]))

    def partial(word, seed):
        inv = ident
        state = seed[:]
        series = seed[:]
        for bit in word:
            b = int(bit)
            state = add(mv(maps[b], state), translations[b])
            inv = mm(inv, inverses[b])
            series = add(series, mv(inv, translations[b]))
        return series, mv(inv, state)

    seed = [Q(2), Q(-1)]
    identity_ok = recursion_ok = True
    for n in range(1, 513):
        word = bin(n)[3:]
        a, b = partial(word, seed)
        identity_ok = identity_ok and a == b
        for digit in (0, 1):
            lhs = partial(str(digit)+word, seed)[0]
            next_seed = add(mv(maps[digit], seed), translations[digit])
            rhs = mv(inverses[digit], partial(word, next_seed)[0])
            recursion_ok = recursion_ok and lhs == rhs
    checker.check('finite inverse-series identity on actual words', identity_ok)
    checker.check('finite first-digit continuation identity', recursion_ok)


def block_series(checker):
    r = [Q(2), Q(-2)]
    lower = [Q(1, 2), Q(-1, 3)]
    cross = [Q(1), Q(2)]
    upper_shift = [Q(1), Q(-3)]
    lower_shift = [Q(1), Q(-2)]
    valid = True
    for n in range(1, 513):
        x, y = Q(2), Q(-1)
        normalized = x
        top_product = Q(1)
        for bit in bin(n)[3:]:
            b = int(bit)
            forcing = cross[b]*y+upper_shift[b]
            x, y = r[b]*x+forcing, lower[b]*y+lower_shift[b]
            top_product *= r[b]
            normalized += forcing/top_product
        valid = valid and normalized == x/top_product
    checker.check('dominated top-block finite series identity', valid)
    a = [[Q(1), Q(2)], [Q(0), Q(1)]]
    b = [[Q(1), Q(0)], [Q(2), Q(1)]]
    product = mm(a, b)
    trace = product[0][0]+product[1][1]
    determinant = product[0][0]*product[1][1]-product[0][1]*product[1][0]
    checker.check('individual-radius replacement has an expanding product',
                  trace == 6 and determinant == 1 and 4**2-trace*4+determinant < 0)


def controls(checker):
    checker.check('constant states fail the actual 3 to 5 length gain',
                  (3*3+1)//2 == 5 and 5 .bit_length()-3 .bit_length() == 1)
    valid = True
    for a, sign, orbit in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        images = [n//2 if n % 2 == 0 else (a*n+sign)//2 for n in orbit]
        valid = valid and images == orbit[1:]+orbit[:1]
    checker.check('bounded controls keep constant weak values', valid)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    native_segment(checker)
    inverse_series(checker)
    block_series(checker)
    controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
