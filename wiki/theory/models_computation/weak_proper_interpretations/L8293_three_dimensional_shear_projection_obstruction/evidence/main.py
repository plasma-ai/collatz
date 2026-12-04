"""Exact numeral interfaces for the linear odd projection reduction."""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def mv(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scale(c, vector):
    return [c * x for x in vector]


def counts(n):
    bits = bin(n)[2:]
    return len(bits) - 1, bits.count('1') - 1, bits.count('0'), len(bits) - len(bits.rstrip('1'))


def projection(vector, row):
    dot = sum(a * b for a, b in zip(vector, row))
    return [[Q(a * b, dot) for b in row] for a in vector]


def bottom_tests(checker):
    exact = True
    collapse = True
    tail = True
    form = [[Q(3), Q(1), Q(1)], [Q(1), Q(3), Q(-1)], [Q(1), Q(-1), Q(3)]]

    def energy(v):
        return sum(a * b for a, b in zip(v, mv(form, v)))

    for vector, row in (([1, 2], [2, 0]), ([1, -2], [3, 1]),
                        ([0, 1], [2, 1]), ([1, 0], [1, 0])):
        p = projection(vector, row)
        for seed, c, d, u in (([Q(2), Q(-1)], [Q(3), Q(2)], Q(2), Q(-3)),
                              ([Q(-2), Q(4)], [Q(0), Q(1)], Q(0), Q(1, 2)),
                              ([Q(1), Q(1)], [Q(0), Q(3)], Q(2), Q(0))):
            e = [Q(0), d]
            a = mv(p, e)[0]
            b = mv(p, c)[0]
            constant = mv(p, seed)[0] + c[0] - b

            def state(n):
                q = seed
                for bit in bin(n)[3:]:
                    q = add(q, e) if bit == '1' else add(mv(p, q), c)
                return q

            for n in range(2, 513):
                length, ones, zeros, run = counts(n)
                y = state(n)[0]
                if zeros:
                    exact = exact and y == constant + a * ones + b * zeros - a * run
                    if a == b == 0:
                        collapse = collapse and y == constant
                yy = state(3 * n + 2)[0]
                before = [y + u, Q(0), d]
                after = [yy + u, Q(0), d]
                shift = u + form[0][2] * d / form[0][0]
                tail = tail and energy(after) - energy(before) == form[0][0] * ((yy + shift) ** 2 - (y + shift) ** 2)
    checker.check('idempotent bottom expansion on actual numerals', exact)
    checker.check('zero coefficients force a constant coordinate after a zero', collapse)
    checker.check('odd-tail leading norm comparison is a scalar squared difference', tail)


def scalar_tests(checker):
    families = True
    power = True
    for j in range(2, 61):
        m = (4 ** j - 1) // 3
        families = families and counts(m)[1:] == (j - 1, j - 1, 1)
        families = families and counts(3 * m + 2)[1:] == (1, 2 * j - 1, 1)
        m *= 4
        families = families and counts(m)[1:] == (j - 1, j + 1, 0)
        families = families and counts(3 * m + 2)[1:] == (2 * j, 1, 0)
        power = power and counts(2 ** j)[0] == j and counts(3 * 2 ** j + 2)[0] == j + 1
        power = power and counts(2 ** j)[3] == counts(3 * 2 ** j + 2)[3] == 0
    checker.check('two count families with independent actual leading digits', families)
    checker.check('power-of-two family has equal tails and one length gain', power)


def transfer_tests(checker):
    expansion = True
    transfer = True
    native = True
    matrices = [projection([1, 2], [2, 1]), [[Q(1), Q(0)], [Q(0), Q(1)]],
                [[Q(0), Q(0)], [Q(0), Q(0)]], [[Q(0), Q(0)], [Q(2), Q(1)]]]
    for f in matrices:
        for seed, translation, drift in (([Q(2), Q(-1)], [Q(-3), Q(4)], [Q(1), Q(2)]),
                                         ([Q(1, 2), Q(3)], [Q(2), Q(1, 3)], [Q(-2), Q(0)])):
            def state(bits):
                x = seed
                for bit in bits:
                    x = add(x, drift) if bit == '1' else add(mv(f, x), translation)
                return x

            for value in range(1, 513):
                bits = bin(value)[2:]
                zeros = bits.count('0')
                if not zeros:
                    continue
                ones = bits.count('1')
                run = len(bits) - len(bits.rstrip('1'))
                expected = add(mv(f, seed), add(scale(zeros - 1, mv(f, translation)), translation))
                expected = add(expected, add(scale(ones - run, mv(f, drift)), scale(run, drift)))
                expansion = expansion and state(bits) == expected
            for b in range(22, 124, 2):
                start = (5 << b) + 3774
                output = (1215 << (b - 6)) + 14336
                next_start = (5 << (b + 2)) + 3774
                current = start
                for _ in range(6):
                    current = current // 2 if current % 2 == 0 else (3 * current + 1) // 2
                native = native and current == output
                bits, next_bits = bin(output)[2:], bin(next_start)[2:]
                transfer = transfer and bits.startswith('10') and next_bits.startswith('10')
                transfer = transfer and len(bits) == len(next_bits) and state(bits[2:]) == state(next_bits[2:])
    checker.check('idempotent affine translation expansion after the common prefix', expansion)
    checker.check('matched-prefix transfer preserves actual affine states', transfer)
    checker.check('matched-prefix transfer has the actual six native steps', native)
    cycles = True
    for multiplier, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        images = [n // 2 if n % 2 == 0 else (multiplier * n + sign) // 2 for n in cycle]
        cycles = cycles and images == cycle[1:] + cycle[:1]
    checker.check('bounded control cycles allow constant weak values', cycles)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    bottom_tests(checker)
    scalar_tests(checker)
    transfer_tests(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
