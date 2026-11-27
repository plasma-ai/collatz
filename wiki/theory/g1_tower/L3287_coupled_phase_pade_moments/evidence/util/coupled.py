"""Point-aligned three-phase Pade linear forms, with complete height costs."""
import json
import sys
from functools import lru_cache
from math import gcd, lcm
from flint import fmpq, fmpq_mat, fmpz_mat
from util.common import C, verify
sys.set_int_max_str_digits(0)

@lru_cache(None)
def phase_coefficient(r, j, multiplier):
    q = fmpq(multiplier, 2)
    return q ** (-r * j - 3 * j * (j + 1) // 2)

def nullspace(rows):
    matrix = fmpq_mat(rows)
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next((j for j in range(matrix.ncols()) if reduced[i, j])))
    free = [j for j in range(matrix.ncols()) if j not in pivots]
    basis = []
    for column in free:
        row = [fmpq(0)] * matrix.ncols()
        row[column] = 1
        for i, pivot in enumerate(pivots):
            row[pivot] = -reduced[i, column]
        vector = fmpq_mat([[entry] for entry in row])
        verify(not any((matrix * vector).entries()), 'not any((matrix * vector).entries())')
        basis.append(row)
    return (basis, rank)

def solve(D, D0, k, multiplier=3, deficit=0):
    q, z = (fmpq(multiplier, 2), fmpq(4, multiplier))
    Q = q ** 3
    w0 = z ** 3
    w = w0 * Q ** (-k)
    weights = [(z / q) ** r for r in range(3)]
    prefixes = [sum((q ** (-r * j) * w0 ** j * Q ** (-j * (j + 1) // 2) for j in range(k))) for r in range(3)]
    tails = [q ** (-r * k) * w0 ** k * Q ** (-k * (k + 1) // 2) for r in range(3)]
    if k < 0:
        prefixes, tails = ([], [])
        for r in range(3):
            alpha, beta = (fmpq(0), fmpq(1))
            for j in range(-k):
                coefficient = q ** (-r) * w0 * Q ** j
                alpha, beta = (1 + coefficient * alpha, coefficient * beta)
            prefixes.append(-alpha / beta)
            tails.append(1 / beta)
    offset = sum((weights[r] * prefixes[r] for r in range(3)))
    target = [weights[r] * tails[r] for r in range(3)]
    labels = [(-1, d) for d in range(D0 + 1)]
    labels += [(r, d) for r in range(3) for d in range(D + 1)]
    N = len(labels) - 3 - deficit
    rows = []
    for j in range(N):
        rows.append([fmpq(int(j == d)) if r == -1 else phase_coefficient(r, j - d, multiplier) if j >= d else fmpq(0) for r, d in labels])
    for r0 in (1, 2):
        rows.append([target[0] * w ** d if r == r0 else -target[r0] * w ** d if r == 0 else fmpq(0) for r, d in labels])
    vectors, rank = nullspace(rows)
    results = []
    forms = []
    for vector in vectors:
        evaluations = [sum((coefficient * w ** d for coefficient, (r, d) in zip(vector, labels) if r == which)) for which in (-1, 0, 1, 2)]
        theta = evaluations[1] / target[0]
        verify(all((evaluations[r + 1] == theta * target[r] for r in range(3))), 'all((evaluations[r + 1] == theta * target[r] for r in range(3)))')
        if not theta:
            continue
        raw = [evaluations[0] - theta * offset, -multiplier * theta]
        denominator = lcm(*(int(x.denominator) for x in raw))
        coefficients = [int(x * denominator) for x in raw]
        content = gcd(*coefficients)
        primitive = [c // content for c in coefficients]
        H = sum(map(abs, primitive)).bit_length()
        precision = max(1024, 2 * H + 256)
        value = 0
        for _ in range(4):
            modulus = 1 << precision
            rho = C.seed(precision, multiplier, 1)
            value = C.evaluate(primitive, rho, modulus)
            if value:
                break
            precision *= 2
        verify(value, "value: 'insufficient nonzero evaluation precision'")
        valuation = C.v2(value)
        forms.append((primitive, valuation))
        next_coefficient = sum((coefficient * (fmpq(int(N == d)) if r == -1 else phase_coefficient(r, N - d, multiplier) if N >= d else fmpq(0)) for coefficient, (r, d) in zip(vector, labels)))
        results.append(dict(H=H, V=valuation, margin=valuation - H, root_negative=primitive[0] * primitive[1] > 0, content_v2=C.v2(content), denominator_bits=denominator.bit_length(), next_coefficient_nonzero=bool(next_coefficient)))
    verify(results, "results: 'point alignment produced no nonconstant bank form'")
    reduced_results = []
    index_data = None
    if deficit:
        V = max((v for row, v in forms))
        generators = fmpz_mat([[c << V - v for c in row] for row, v in forms])
        hermite, transform = generators.hnf(transform=True)
        verify(transform * generators == hermite and abs(transform.det()) == 1, 'transform * generators == hermite and abs(transform.det()) == 1')
        active = [[int(hermite[i, j]) for j in range(2)] for i in range(hermite.nrows()) if any((hermite[i, j] for j in range(2)))]
        base = fmpz_mat(active)
        if base.nrows() == 2:
            det = abs(int(base.det()))
            index_data = dict(aligned_precision=V, index_v2=C.v2(det), odd_index_bits=(det >> C.v2(det)).bit_length())
        reduced, transform = base.lll(transform=True)
        verify(transform * base == reduced and abs(transform.det()) == 1, 'transform * base == reduced and abs(transform.det()) == 1')
        precision = max(2 * sum((abs(int(x)) for x in reduced.entries())).bit_length() + 256, V + 1024)
        modulus = 1 << precision
        rho = C.seed(precision, multiplier, 1)
        for c0 in range(-8, 9):
            for c1 in range(-8, 9) if reduced.nrows() == 2 else (0,):
                coefficients = [c0 * int(reduced[0, j]) + (c1 * int(reduced[1, j]) if reduced.nrows() == 2 else 0) for j in range(2)]
                if not coefficients[1]:
                    continue
                content = gcd(*coefficients)
                primitive = [c // content for c in coefficients]
                value = C.evaluate(primitive, rho, modulus)
                verify(value, "value: 'precision lost in primitive recombination'")
                H = sum(map(abs, primitive)).bit_length()
                v = C.v2(value)
                reduced_results.append(dict(H=H, V=v, margin=v - H, root_negative=primitive[0] * primitive[1] > 0))
    best = max(results, key=lambda row: row['margin'])
    best_reduced = max(reduced_results, key=lambda row: row['margin']) if reduced_results else None
    negative = [row for row in reduced_results if row['root_negative']]
    best_negative = max(negative, key=lambda row: row['margin']) if negative else None
    print(json.dumps(dict(D=D, D0=D0, k=k, multiplier=multiplier, cancellation_order_at_least=N, kernel_dimension=len(vectors), equation_rank=rank, deficit=deficit, index_data=index_data, best_reduced=best_reduced, best_negative=best_negative, **best)), flush=True)
    return forms
