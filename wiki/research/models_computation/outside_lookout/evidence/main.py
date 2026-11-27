"""Exact tests for abelian stabilization and frieze mutation imports.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/outside_lookout/evidence/main.py

Reconstruct four integer control cycles, two positive rational 3x+1 cycles,
and the trivial 3x+1 cycle. Check their affine equations, exact valuations,
unit determinants, cyclic frame changes, and subcritical stabilization.
Check all unit-addition counts through the rational denominator, the genuine
7 -> 11 -> 17 -> 13 prefix, and the complete finite numerical mutation graph
of the A3 seed (3,5,3). All arithmetic is integral or Fraction arithmetic.
Inputs are embedded; no files, network, or PDFs are needed. Runtime is a few
seconds or less. These are finite witnesses, not a Collatz proof or a source
proof audit; the accompanying pages give the general algebraic arguments.
"""

from fractions import Fraction as F
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


FIXTURES = (
    ('minus3_5', 3, -1, (5, 7), (1, 2), (5, 7, 10)),
    ('minus3_17', 3, -1, (17, 25, 37, 55, 41, 61, 91),
     (1, 1, 1, 2, 1, 1, 4),
     (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
    ('plus5_13', 5, 1, (13, 33, 83), (1, 1, 5),
     (13, 33, 83, 208, 104, 52, 26)),
    ('plus5_17', 5, 1, (17, 43, 27), (1, 3, 3),
     (17, 43, 108, 54, 27, 68, 34)),
    ('plus3_1', 3, 1, (1,), (2,), (1, 2)),
    ('rational_19_5', 3, 1, ('19/5', '31/5', '49/5'), (1, 1, 3), None),
    ('rational_5_7', 3, 1, ('5/7', '11/7'), (1, 3), None),
)


def odd_step(x, m, c):
    """Syracuse step on a positive rational with odd numerator/denominator."""
    if x <= 0 or x.numerator % 2 != 1 or x.denominator % 2 != 1:
        raise ValueError('not a positive odd 2-adic rational unit')
    y, a = m*x+c, 0
    if y <= 0:
        raise ValueError('nonpositive image')
    while y.numerator % 2 == 0:
        y /= 2
        a += 1
    if a == 0:
        raise ValueError('missing division by two')
    return y, a


def reconstruct(start, m, c, shortcut=False):
    values, valuations, x = [], [], F(start)
    while x not in values:
        if len(values) >= 1000:
            raise RuntimeError('cycle reconstruction exhausted its bound')
        values.append(x)
        if shortcut:
            if x.denominator != 1:
                raise ValueError('integer shortcut controls only')
            x = (m*x+c)/2 if x.numerator % 2 else x/2
        else:
            x, a = odd_step(x, m, c)
            valuations.append(a)
    if x != start:
        raise ValueError('fixture has a preperiod')
    return values, valuations


def cycle_candidate(exponents, m, c):
    """Compose affine branches, independently of forward orbit iteration."""
    offset, denominator_power = 0, 1
    for a in exponents:
        offset = m*offset + denominator_power
        denominator_power *= 2**a
    determinant = denominator_power-m**len(exponents)
    return F(c*offset, determinant), offset, determinant


def laplacian_apply(values, exponents, m):
    return [2**exponents[i-1]*x-m*values[i-1]
            for i, x in enumerate(values)]


def stabilize(exponents, m, additions=1, reverse=False):
    """Legal batched firings of cyclic unary processors, with explicit cap."""
    q = [2**exponents[i-1] for i in range(len(exponents))]
    if prod(q) <= m**len(q):
        raise ValueError('the halting hypothesis fails')
    chips = [threshold-1+additions for threshold in q]
    odometer = [0]*len(q)
    order = list(range(len(q)))
    if reverse:
        order.reverse()
    batches = 0
    while any(x >= t for x, t in zip(chips, q)):
        for i in order:
            count = chips[i]//q[i]
            if count:
                chips[i] -= count*q[i]
                chips[(i+1) % len(q)] += count*m
                odometer[i] += count
                batches += 1
                if batches > 100000:
                    raise RuntimeError('stabilization exhausted its bound')
    residual = [q[i]-1-chips[i] for i in range(len(q))]
    return odometer, chips, residual


def multiply(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def determinant(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def inverse(a):
    d = determinant(a)
    return ((a[1][1]/d, -a[0][1]/d), (-a[1][0]/d, a[0][0]/d))


def blocks(values, exponents, m):
    return [((F(2**a), x), (F(m), values[(i+1) % len(values)]))
            for i, (x, a) in enumerate(zip(values, exponents))]


def sink_mutations(seed):
    left, middle, right = map(F, seed)
    return ((middle+1)/left, (left*right+1)/middle, (middle+1)/right)


def mutate(seed, matrix, k):
    incoming = prod(seed[j]**max(matrix[j][k], 0) for j in range(3))
    outgoing = prod(seed[j]**max(-matrix[j][k], 0) for j in range(3))
    changed = list(seed)
    changed[k] = (incoming+outgoing)/seed[k]
    updated = tuple(tuple(
        -matrix[i][j] if i == k or j == k else
        matrix[i][j]
        + max(matrix[i][k], 0)*max(matrix[k][j], 0)
        - max(-matrix[i][k], 0)*max(-matrix[k][j], 0)
        for j in range(3)) for i in range(3))
    return tuple(changed), updated


def check_mutation_graph(check):
    matrix = ((0, 1, 0), (-1, 0, -1), (0, 1, 0))
    initial = (tuple(map(F, (3, 5, 3))), matrix)
    seen, todo = {initial}, [initial]
    while todo:
        state = todo.pop()
        for k in range(3):
            new = mutate(*state, k)
            if new not in seen:
                if len(seen) >= 1000:
                    raise RuntimeError('mutation graph did not close')
                seen.add(new)
                todo.append(new)
    check.check('A3 entire numerical mutation graph is positive integral',
                all(x > 0 and x.denominator == 1
                    for seed, _ in seen for x in seed))
    check.check('A3 reported closed state count', len(seen) == 42)
    check.check('A3 original cluster has no unit', all(x > 1 for x in initial[0]))
    state = initial
    path = [state[0]]
    for k in (1, 0, 2, 1):
        state = mutate(*state, k)
        path.append(state[0])
    check.check('A3 checked mutations reach a different all-one cluster',
                path == [tuple(map(F, s)) for s in
                         ((3, 5, 3), (3, 2, 3), (1, 2, 3),
                          (1, 2, 1), (1, 1, 1))])
    print(f'A3 numerical mutation graph: {len(seen)} states; all positive integral.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    identity = ((F(1), F(0)), (F(0), F(1)))
    for name, m, c, listed, exponents, shortcut in FIXTURES:
        expected = list(map(F, listed))
        values, actual_exponents = reconstruct(expected[0], m, c)
        check.check(name+' exact odd cycle', values == expected)
        check.check(name+' exact valuations', actual_exponents == list(exponents))
        if shortcut is not None:
            actual, _ = reconstruct(expected[0], m, c, shortcut=True)
            check.check(name+' full shortcut cycle', actual == list(map(F, shortcut)))
        candidate, offset, delta = cycle_candidate(exponents, m, c)
        check.check(name+' affine candidate', candidate == expected[0])
        check.check(name+' literal unit equations',
                    laplacian_apply(values, exponents, m) == [c]*len(values))
        bs = blocks(values, exponents, m)
        check.check(name+' block determinants retain sign',
                    all(determinant(b) == c for b in bs))
        if c == -1:
            swapped = [tuple((row[1], row[0]) for row in b) for b in bs]
            check.check(name+' column swap restores positive unit determinant',
                        all(determinant(b) == 1 and
                            all(x > 0 and x.denominator == 1 for row in b for x in row)
                            for b in swapped))
        seams = [multiply(inverse(b), bs[(i+1) % len(bs)])
                 for i, b in enumerate(bs)]
        total = identity
        for h in seams:
            total = multiply(total, h)
        check.check(name+' cyclic frame identity', total == identity)
        check.check(name+' nonconstant profile has a negative seam',
                    len(set(exponents)) == 1 or
                    any(x < 0 for h in seams for row in h for x in row))
        central = [sink_mutations((m, values[(i+1) % len(values)], x))[1]
                   for i, x in enumerate(values)]
        check.check(name+' oriented plus-exchange sign test',
                    all(z == 2**a for z, a in zip(central, exponents)) == (c == 1))
        ratio = F(m**len(values), 2**sum(exponents))
        check.check(name+' production discriminates offset sign here',
                    (ratio < 1) == (c == 1))
        if c == 1:
            d = lcm(*(x.denominator for x in values))
            check.check(name+' common odd denominator',
                        all(x.denominator == d for x in values) and d % 2 == 1)
            check.check(name+' original gcd denominator',
                        d == delta//gcd(offset, delta))
            for k in range(1, d+1):
                odo, final, residual = stabilize(exponents, m, k)
                alternate = stabilize(exponents, m, k, reverse=True)
                check.check(f'{name} addition {k} order independence',
                            (odo, final, residual) == alternate)
                check.check(f'{name} addition {k} chip balance',
                            laplacian_apply(odo, exponents, m) ==
                            [k+z for z in residual])
                check.check(f'{name} addition {k} exact return predicate',
                            (not any(residual)) ==
                            all((k*x).denominator == 1 for x in values))
                check.check(f'{name} addition {k} stable and nonnegative',
                            all(0 <= final[i] < 2**exponents[i-1]
                                for i in range(len(values))))
            odo, _, residual = stabilize(exponents, m)
            if d == 1:
                check.check(name+' integral cycle is the legal odometer',
                            list(map(F, odo)) == values)
            print(f'{name}: rho^r={ratio}; denominator={d}; '
                  f'unit odometer={odo}; residual={residual}')
            if min(values) >= 1:
                intervals = [(F(m, 2**a), values[(i+1) % len(values)]/x)
                             for i, (x, a) in enumerate(zip(values, exponents))]
                check.check(name+' different dyadic branch cones are disjoint',
                            all(exponents[i] == exponents[j] or
                                intervals[i][1] < intervals[j][0] or
                                intervals[j][1] < intervals[i][0]
                                for i in range(len(values))
                                for j in range(i+1, len(values))))
        else:
            check.check(name+' spectral hypothesis fails', delta < 0 and ratio > 1)
            print(f'{name}: rho^r={ratio}; not subcritical.')

    prefix, exponents, x = [F(7)], [], F(7)
    for _ in range(3):
        x, a = odd_step(x, 3, 1)
        prefix.append(x)
        exponents.append(a)
    check.check('genuine prefix', prefix == list(map(F, (7, 11, 17, 13))))
    check.check('central relation does not supply peripheral integrality',
                sink_mutations((3, 11, 7)) == (F(4), F(2), F(12, 7)))
    check.check('alternative diamond orientation also fails',
                sink_mutations((3, 2, 7)) == (F(1), F(11), F(3, 7)))
    check.check('5x+1 control at 13 fails peripheral integrality',
                sink_mutations((5, 33, 13)) == (F(34, 5), F(2), F(34, 13)))
    check.check('5x+1 control at 17 fails peripheral integrality',
                sink_mutations((5, 43, 17)) == (F(44, 5), F(2), F(44, 17)))
    check.check('rational unit diamond fails peripheral integrality',
                sink_mutations((3, F(31, 5), F(19, 5))) ==
                (F(12, 5), F(2), F(36, 19)))
    check.check('3x-1 swapped diamond at 5 still fails',
                sink_mutations((2, 5, 7)) == (F(3), F(3), F(6, 7)))
    check.check('3x-1 swapped diamond at 17 still fails',
                sink_mutations((2, 17, 25)) == (F(9), F(3), F(18, 25)))
    b11 = ((F(2), F(11)), (F(3), F(17)))
    b17 = ((F(4), F(17)), (F(3), F(13)))
    check.check('actual positive integer prefix has signed seam',
                multiply(inverse(b11), b17) == ((F(35), F(146)), (F(-6), F(-25))))
    check_mutation_graph(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
