"""Exact Laurent polynomial arithmetic and complete positive-real trials."""

from collections import Counter
from fractions import Fraction

from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)


def orbit(n, length, a=3, c=1):
    result = []
    for _ in range(length):
        result.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return result


def multiply(p, q):
    result = Counter()
    for (t, x), a in p.items():
        for (v, y), b in q.items():
            result[t + v, x + y] += a * b
    return {key: value for key, value in result.items() if value}


def norm(p):
    return sum(value * value for value in p.values())


def weighted_norm(row, weight):
    return sum(
        a * b * row.get(x + d, 0) for x, a in row.items() for d, b in weight.items()
    )


def correlations(q, g):
    result = Counter()
    for poly in (q, g):
        for (t, x), a in poly.items():
            for (v, y), b in poly.items():
                if t >= v:
                    result[t - v, x - y] += a * b
    lam = {d: a for (t, d), a in result.items() if t == 0 and a}
    positive = {}
    for (t, d), a in result.items():
        if t > 0 and a:
            positive.setdefault(t, {})[d] = a
    return lam, positive


def coefficients(positive, majorant, maximum):
    rows = [{0: 1}]
    for j in range(1, maximum + 1):
        row = Counter()
        for p, cp in positive.items():
            if p > j:
                continue
            scale = majorant ** (p - 1)
            for d, a in cp.items():
                for e, b in rows[j - p].items():
                    row[d + e] -= scale * a * b
        rows.append({d: a for d, a in row.items() if a})
    return rows


def trial(case):
    n, a, c, length = (case[k] for k in ('source', 'a', 'c', 'N'))
    xs = orbit(n, length, a, c)
    if case['marking'] == 'depth':
        arguments = [(a - 2) * x + c for x in xs]
        require(all(y > 0 for y in arguments), 'positive literal depth arguments')
        exponents = [(y & -y).bit_length() - 1 for y in arguments]
    else:
        require(case['marking'] == 'original', 'declared marking')
        exponents = xs
    graph = {(t, x): 1 for t, x in enumerate(exponents)}
    q = {(t, d): value for t, d, value in case['seed']}
    require(
        {d: value for (t, d), value in q.items() if t == 0} == {0: 1},
        'seed has its entire time-zero row equal to one',
    )
    g0 = multiply(q, graph)
    lam, positive = correlations(q, g0)
    majorant = sum(abs(value) for value in lam.values())
    require(lam[0] == norm(q) + norm(g0), 'constant term is complete seed energy')
    weight = {d: -value for d, value in lam.items()}
    weight[0] += 2 * majorant
    degree = case['degree']
    aa = coefficients(positive, majorant, degree)
    denominator = (degree + 1) * majorant**degree
    k = {
        (j, d): (degree + 1 - j) * majorant ** (degree - j) * value
        for j in range(degree + 1)
        for d, value in aa[j].items()
    }
    h, g = multiply(q, k), multiply(g0, k)
    require(multiply(h, graph) == g, 'independent complete product grouping')
    require(
        {d: value for (t, d), value in h.items() if t == 0} == {0: denominator},
        'all normalized time-zero coefficients',
    )
    denominator_squared = denominator * denominator
    require(
        norm(h) <= 4 * norm(q) * denominator_squared,
        'uniform complete multiplier norm bound',
    )
    if case['seed'] == [[0, 0, 1]]:
        require(norm(h) < 2 * denominator_squared, 'sharper unprefactored bound')
    final_time = max(t for t, _ in g)
    require(
        final_time == max(t for t, _ in h) + length - 1, 'last product time is retained'
    )
    terminal = sum(value * value for (t, d), value in g.items() if t >= length)
    require(terminal > 0, 'nonzero terminal product energy is retained')
    certificate = Fraction(0)
    for j in range(1, degree + 1):
        term = weighted_norm(aa[j], weight)
        require(term >= 0, 'positive weighted coefficient contribution')
        certificate += Fraction(term, majorant ** (2 * j))
    upper = lam[0] - certificate
    require(upper >= 2, 'complete energy certificate respects constant rows')
    return {
        'energy': str(Fraction(norm(h) + norm(g), denominator_squared)),
        'multiplier_energy': str(Fraction(norm(h), denominator_squared)),
        'terminal_energy': str(Fraction(terminal, denominator_squared)),
        'rational_complete_energy_upper': str(upper),
        'final_time': final_time,
    }


def elementary_checks():
    # The full original-graph N=2 rational energy is exactly 21/8.
    aa = coefficients({1: {-2: 1}}, 3, 12)
    for j, row in enumerate(aa):
        require(row == {-2 * j: (-1) ** j}, 'N=2 descending exact coefficients')
    partial = sum(Fraction(norm(row), 3 ** (2 * j)) for j, row in enumerate(aa) if j)
    require(
        3 * (1 - partial) == Fraction(21, 8) + Fraction(3, 8 * 9**12),
        'complete rational certificate has the exact geometric remainder',
    )
    # A full-time polynomial line step can improve energy and still have an
    # interior time zero. At u=1 its value at s=1 is negative.
    xs = orbit(15, 9)
    graph = {(t, x): 1 for t, x in enumerate(xs)}
    _, pp = correlations({(0, 0): 1}, graph)
    factor = {(0, 0): Fraction(1)}
    for p, row in pp.items():
        for d, value in row.items():
            factor[p, d] = -Fraction(53, 1024) * value
    require(
        norm(factor) + norm(multiply(factor, graph)) < 10,
        'full-time trial strictly improves its complete energy',
    )
    require(
        sum(factor.values()) == 1 - Fraction(477, 256),
        'same improved trial has a real time zero between zero and one',
    )
