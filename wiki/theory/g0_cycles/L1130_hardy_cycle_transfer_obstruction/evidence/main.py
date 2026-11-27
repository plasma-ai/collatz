#!/usr/bin/env python3
"""Exact finite diagnostics for L1130 and its cycle controls.

Default: four roots through inverse depth eight; --quick uses depth four.
Checks literal integer paths, boundary identities, norms and rational/affine
controls. Uses integers, Fraction and tools.Checker; writes nothing and takes
under five seconds. The infinite proof is in the claim's _proof.md.
"""

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(n, p=3, c=1):
    return n // 2 if n % 2 == 0 else (p * n + c) // 2


def children(y):
    require(y > 1 and y % 2 == 1 and y % 3 != 0, 'invalid odd parent')
    exponents = (2, 4, 6) if y % 3 == 1 else (3, 5, 7)
    result = []
    rejected = 0
    for a in exponents:
        numerator = 2**a * y - 1
        require(numerator % 3 == 0, 'inverse numerator not divisible by three')
        x = numerator // 3
        if x % 3 == 0:
            rejected += 1
            continue
        require(x > y and x % 2 == 1, 'inverse child has wrong size or parity')
        require(3 * x + 1 == 2**a * y and a <= 7, 'inverse exponent is wrong')
        result.append((x, a))
    require(len(result) == 2 and rejected == 1, 'inverse branching is not binary')
    return result


def add_path(coefficients, x, length, weight):
    n = x
    for j in range(length):
        require(n > 0 and n % 2 == (j == 0), 'literal path has wrong parity')
        coefficients[n] += weight
        n = shortcut(n)
    return n


def push(coefficients, p=3, c=1):
    result = defaultdict(Fraction)
    for n, value in coefficients.items():
        result[shortcut(n, p, c)] += value
    return dict(result)


def difference(left, right):
    return {
        n: value
        for n in left.keys() | right.keys()
        if (value := left.get(n, 0) - right.get(n, 0))
    }


def norm_squared(coefficients):
    return sum((v * v for v in coefficients.values()), Fraction())


def finite_flow(k, depth):
    require(k >= 2 and k % 3 != 0, 'invalid root parameter')
    root = (4**k - 1) // 3
    coefficients = defaultdict(Fraction)
    require(add_path(coefficients, root, 2 * k, Fraction(1)) == 1,
            'root does not have its stated exit')
    level = [root]
    seen = {root}
    for d in range(1, depth + 1):
        next_level = []
        for y in level:
            for x, a in children(y):
                require(x not in seen, 'odd tree vertex repeats')
                seen.add(x)
                next_level.append(x)
                require(add_path(coefficients, x, a, Fraction(1, 2**d)) == y,
                        'child path misses its parent')
        require(len(next_level) == 2**d, 'tree level has wrong size')
        level = next_level
    return dict(coefficients), set(level), seen


def cycle(start, p=3, c=1):
    values = []
    n = start
    for _ in range(100):
        require(n not in values, 'control repeats before returning to its start')
        values.append(n)
        n = shortcut(n, p, c)
        if n == start:
            return values
    raise ValueError('control did not close within the declared bound')


def polynomial_residual(values, p=3, c=1):
    # Negative controls use Laurent exponents.
    left = defaultdict(int)
    right = defaultdict(int)
    for n in values:
        left[2 * n] += 2
        sign = -1 if n % 2 else 1
        right[n] += 1 + sign
        right[p * n + c] += 1 - sign
    return difference(left, right)


def rational_control(numerators, denominator):
    values = [Fraction(n, denominator) for n in numerators]
    for x, y in zip(values, values[1:] + values[:1]):
        require(x.denominator % 2 == 1, 'rational denominator is not odd')
        actual = x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2
        require(actual == y, 'rational cycle does not follow the shortcut map')
    ordered = sorted(values)
    gap = min(b - a for a, b in zip(ordered, ordered[1:]))
    parity = [x.numerator % 2 for x in values]
    blocks = sum(parity[i] == 1 and parity[i - 1] == 0 for i in range(len(parity)))
    return ''.join(map(str, parity)), blocks, min(values), gap


def run(checker, depth):
    roots = (2, 4, 5, 7)
    flows = {}
    for k in roots:
        f, leaves, seen = finite_flow(k, depth)
        checker.check(f'k={k}: literal binary tree and exit',
                      len(seen) == 2 ** (depth + 1) - 1)
        checker.check(f'k={k}: odd tree is disjoint from previous roots',
                      all(not seen.intersection(old[2]) for old in flows.values()))
        expected = {1: Fraction(1)}
        expected.update({x: -Fraction(1, 2**depth) for x in leaves})
        checker.check(f'k={k}: exact finite boundary identity',
                      difference(push(f), f) == expected)
        checker.check(f'k={k}: square-norm bound', norm_squared(f) <= 2 * k + 13)
        flows[k] = f, leaves, seen

    base = flows[2][0]
    for k in roots[1:]:
        h = difference(flows[k][0], base)
        checker.check(f'k={k}: difference residual norm',
                      norm_squared(difference(push(h), h)) == Fraction(2, 2**depth))
        checker.check(f'k={k}: separating root coordinates',
                      all(h.get((4**j - 1) // 3, 0) == int(j == k)
                          for j in roots[1:]))

    for m in (1, 2, 8, 32):
        # Unnormalized u: ||u||^2=m and ||(I-L*)u||^2=2.
        u = {3 * 2**j: Fraction(1) for j in range(m)}
        adjoint_u = {2 * n: value for n, value in u.items()}
        no_odd_predecessor = all((2 * n - 1) % 3 != 0 for n in u)
        checker.check(f'M={m}: adjoint doubling residual',
                      no_odd_predecessor and norm_squared(u) == m
                      and norm_squared(difference(adjoint_u, u)) == 2)
        v = {2**j: Fraction(1, m) for j in range(2, m + 2)}
        checker.check(f'M={m}: ell^1 transient-chain residual',
                      sum(v.values()) == 1
                      and sum(abs(x) for x in difference(push(v), v).values())
                      == Fraction(2, m))

    for p, c, starts in (
        (3, 1, (1, -1, -5, -17)),
        (3, -1, (1, 5, 17)),
        (5, 1, (1, 13, 17)),
    ):
        for start in starts:
            values = cycle(start, p, c)
            fixed = {n: Fraction(1) for n in values}
            checker.check(f'p={p}, c={c}, start={start}: actual cycle identities',
                          push(fixed, p, c) == fixed
                          and not polynomial_residual(values, p, c))

    checker.check('one-block rational witness and real spacing',
                  rational_control((19, 31, 49, 76, 38), 5)
                  == ('11100', 1, Fraction(19, 5), Fraction(7, 5)))
    checker.check('two-block rational witness and real spacing',
                  rational_control((23, 37, 58, 29, 46), 5)
                  == ('11010', 2, Fraction(23, 5), Fraction(6, 5)))


def main():
    arguments = evidence_parser('Check finite inverse flows and cycle controls.').parse_args()
    depth = 4 if arguments.quick else 8
    print(f'Finite author diagnostics only: four roots, inverse depth {depth}.')
    checker = Checker()
    try:
        run(checker, depth)
    except ValueError as error:
        checker.check('construction preconditions and literal paths', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
