"""Exact shorter-period positive-mixture tests after cyclic symmetrization."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from collections import Counter

from .trace_and_binary import compositions, period, phases, require, trace


def pow2(exponent):
    return F(1 << exponent) if exponent >= 0 else F(1, 1 << -exponent)


def prefix(word, start, length):
    return sum(word[(start + j) % len(word)] for j in range(length))


def cone_columns(word, order):
    k, total = len(word), sum(word)
    require(k % order == total % order == 0, "ineligible return")
    t, a = k // order, total // order
    raw = [[sum(pow2(prefix(word, r, h * t + i) - h * a)
                for h in range(order)) for i in range(t + 1)] for r in range(t)]
    require(all(c[t] == pow2(a) * c[0] for c in raw), "trace profile return")
    return [tuple(x / c[0] for x in c[:t]) for c in raw], [c[0] for c in raw]


def solve_independent(columns, target):
    """Return the unique solution on independent columns, else None."""
    n, m = len(columns), len(target)
    matrix = [[F(columns[j][i]) for j in range(n)] + [F(target[i])]
              for i in range(m)]
    row = 0
    for col in range(n):
        pivot = next((i for i in range(row, m) if matrix[i][col]), None)
        if pivot is None:
            return None
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        scale = matrix[row][col]
        matrix[row] = [x / scale for x in matrix[row]]
        for i in range(m):
            if i == row:
                continue
            scale = matrix[i][col]
            matrix[i] = [x - scale * y for x, y in zip(matrix[i], matrix[row])]
        row += 1
    if any(all(not x for x in r[:n]) and r[n] for r in matrix):
        return None
    solution = tuple(matrix[i][n] for i in range(n))
    require(all(sum(columns[j][i] * solution[j] for j in range(n)) == target[i]
                for i in range(m)), "linear solution")
    return solution


def nonnegative_solution(columns, target):
    for size in range(1, len(columns) + 1):
        for support in combinations(range(len(columns)), size):
            solution = solve_independent([columns[j] for j in support], target)
            if solution is not None and min(solution) >= 0:
                out = [F(0)] * len(columns)
                for j, coefficient in zip(support, solution):
                    out[j] = coefficient
                return tuple(out)
    return None


def target_vector(word):
    return tuple(F(1 << sum(word[:i])) for i in range(len(word)))


def mixture(word, order, target, barycentric):
    t, a = len(word) // order, sum(word) // order
    columns, masses = cone_columns(word, order)
    coefficients = [F(0)] * len(word)
    for r in range(t):
        for h in range(order):
            coefficients[r + h * t] = (barycentric[r] / masses[r]
                * pow2(prefix(word, r, h * t) - h * a))
    source = phases(word)
    target_values = phases(target)
    repeated = target * order
    for i in range(len(word) + 1):
        row = [c * pow2(prefix(word, j, i) - prefix(repeated, 0, i))
               for j, c in enumerate(coefficients)]
        require(sum(row) == 1, "full row normalization")
        require(sum(row[j] * source[(i + j) % len(word)] for j in range(len(word)))
                == target_values[i % t], "full target reconstruction")
    delta = (1 << sum(word)) - 3 ** len(word)
    coefficient_denominator = lcm(*(c.denominator for c in coefficients))
    return {"target": target, "barycentric": [str(x) for x in barycentric],
            "coefficients": [str(x) for x in coefficients],
            "denominator": coefficient_denominator,
            "denominator_gcd": gcd(coefficient_denominator, delta)}


def obstruction(word, order):
    t, a = len(word) // order, sum(word) // order
    columns, masses = cone_columns(word, order)
    targets = list(compositions(a, t))
    require(all(nonnegative_solution(columns, target_vector(v)) is None for v in targets),
            "not an obstruction")
    # Full-rank simplex: each failed target has a negative barycentric entry.
    rows = [tuple(columns[j][i] for j in range(t)) for i in range(t)]
    duals = []
    for v in targets:
        b = target_vector(v)
        solution = solve_independent(columns, b)
        require(solution is not None and min(solution) < 0, "simplex obstruction")
        index = next(j for j, x in enumerate(solution) if x < 0)
        dual = solve_independent(rows, tuple(F(j == index) for j in range(t)))
        require(dual is not None, "dual solution")
        require(all(sum(y * x for y, x in zip(dual, c)) >= 0 for c in columns),
                "dual nonnegative on cone")
        value = sum(y * x for y, x in zip(dual, b))
        require(value < 0, "dual rejects target")
        duals.append({"target": v, "dual": [str(x) for x in dual],
                      "value": str(value)})
    return {"word": word, "columns": [[str(x) for x in c] for c in columns],
            "duals": duals, "minimum": str(min(phases(word))),
            "maximum": str(max(phases(word))), "q": phases(word)[0].denominator}


def census():
    k, total, order = 9, 15, 3
    targets = list(compositions(total // order, k // order))
    counts = Counter()
    first_obstruction = None
    first_extension = None
    first_rational_extension = None
    for word in compositions(total, k):
        if period(word) != k:
            continue
        counts["primitive"] += 1
        columns, masses = cone_columns(word, order)
        successes = []
        for target in targets:
            coefficients = nonnegative_solution(columns, target_vector(target))
            if coefficients is not None:
                successes.append((target, coefficients))
        counts["positive_feasible" if successes else "positive_infeasible"] += 1
        if not successes:
            if max(word) > 2 and min(phases(word)) > 3 and first_obstruction is None:
                first_obstruction = obstruction(word, order)
            continue
        direct = trace(word, order, full=False)
        if "c" not in direct:
            counts["beyond_direct_mass"] += 1
            if first_extension is None:
                for target, coefficients in successes:
                    test = mixture(word, order, target, coefficients)
                    if first_rational_extension is None:
                        first_rational_extension = {"word": word, "trace": direct,
                            "mixture": test, "minimum": str(min(phases(word)))}
                    if test["denominator_gcd"] == 1:
                        first_extension = {"word": word, "trace": direct, "mixture": test,
                                           "minimum": str(min(phases(word)))}
                        break
    require(first_obstruction is not None, "no nonbinary size-guarded obstruction")
    report = {"cell": [k, total, order], "counts": dict(counts),
              "obstruction": first_obstruction, "extension": first_extension,
              "rational_extension": first_rational_extension}
    return report
