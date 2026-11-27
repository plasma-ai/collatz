"""Explicit Vandermonde parametrization of the coupled three-phase Pade space."""
import contextlib
import io
import json
from math import gcd, lcm
from flint import fmpq
from util.coupled import C, nullspace, phase_coefficient, solve
from util.common import verify

def canonical(row):
    content = gcd(*row)
    row = [c // content for c in row]
    if row[1] < 0:
        row = [-c for c in row]
    return tuple(row)

def moments(D, k, deficit=0, multiplier=3, sign=1):
    verify(0 <= deficit <= 3 * D, '0 <= deficit <= 3 * D')
    q = fmpq(multiplier, 2)
    Q, w0 = (q ** 3, fmpq(4, multiplier) ** 3)
    w = w0 * Q ** (-k)
    weights = [(fmpq(4, multiplier) / q) ** r for r in range(3)]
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
    targets = [weights[r] * tails[r] for r in range(3)]
    offset = sum((weights[r] * prefixes[r] for r in range(3)))
    poch = [fmpq(1)]
    for j in range(1, 3 * D + 3):
        poch.append(poch[-1] * (q ** j - 1))
    data = []
    for e in range(-2, 3 * D + 1):
        r = -e % 3
        d = (e + r) // 3
        verify(0 <= r <= 2 and 0 <= d <= D and (e == 3 * d - r), '0 <= r <= 2 and 0 <= d <= D and (e == 3 * d - r)')
        x = q ** e
        derivative = (-1) ** (3 * D - e) * q ** (3 * D * e - (e * e + e + 6) // 2) * poch[e + 2] * poch[3 * D - e]
        direct = fmpq(1)
        for f in range(-2, 3 * D + 1):
            if f != e:
                direct *= x - q ** f
        verify(derivative == direct, 'derivative == direct')
        scale = q ** (r * d - 3 * d * (d - 1) // 2)
        data.append((r, d, x, derivative, scale))
    max_degree = deficit + 2
    evaluations = [[sum((x ** j * w ** d / (derivative * scale * x ** D) for r, d, x, derivative, scale in data if r == phase)) for j in range(max_degree + 1)] for phase in range(3)]
    alignment = [[targets[0] * evaluations[phase][j] - targets[phase] * evaluations[0][j] for j in range(max_degree + 1)] for phase in (1, 2)]
    h_basis, rank = nullspace(alignment)
    results, primitive_forms = ([], [])
    for h in h_basis:
        p = [[fmpq(0)] * (D + 1) for _ in range(3)]
        for r, d, x, derivative, scale in data:
            hx = sum((h[j] * x ** j for j in range(len(h))))
            p[r][d] = hx / (derivative * scale * x ** D)
        p_constant = [-sum((p[r][d] * phase_coefficient(r, j - d, multiplier) for r in range(3) for d in range(min(D, j) + 1))) for j in range(D)]
        N = 4 * D - deficit
        for j in range(N):
            coefficient = p_constant[j] if j < D else fmpq(0)
            coefficient += sum((p[r][d] * phase_coefficient(r, j - d, multiplier) for r in range(3) for d in range(min(D, j) + 1)))
            verify(coefficient == 0, 'coefficient == 0')
        point_values = [sum((p[r][d] * w ** d for d in range(D + 1))) for r in range(3)]
        theta = point_values[0] / targets[0]
        verify(all((point_values[r] == theta * targets[r] for r in range(3))), 'all((point_values[r] == theta * targets[r] for r in range(3)))')
        if not theta:
            continue
        constant = sum((p_constant[d] * w ** d for d in range(D)))
        raw = [constant - theta * offset, -sign * multiplier * theta]
        denominator = lcm(*(int(c.denominator) for c in raw))
        integral = [int(c * denominator) for c in raw]
        primitive = canonical(integral)
        H = sum(map(abs, primitive)).bit_length()
        precision = max(1024, 2 * H + 256)
        value = C.evaluate(primitive, C.seed(precision, multiplier, sign), 1 << precision)
        verify(value, 'value')
        V = C.v2(value)
        primitive_forms.append(primitive)
        endpoints = [sum((h[j] * q ** (-r * j) for j in range(len(h)))) for r in range(3)]
        endpoint_signs = [int(value > 0) - int(value < 0) for value in endpoints]
        results.append(dict(H=H, V=V, margin=V - H, root_negative=primitive[0] * primitive[1] > 0, denominator_bits=denominator.bit_length(), content_v2=C.v2(gcd(*integral)), h_endpoint_signs=endpoint_signs, two_endpoint_root_brackets=len(h) == 3 and endpoints[0] * endpoints[1] < 0 and (endpoints[1] * endpoints[2] < 0)))
    verify(results, 'results')
    if deficit == 0 and sign == 1:
        with contextlib.redirect_stdout(io.StringIO()):
            original = solve(D, D - 1, k, multiplier=multiplier)
        verify({canonical(row) for row, _ in original} == set(primitive_forms), '{canonical(row) for row, _ in original} == set(primitive_forms)')
    report = dict(D=D, k=k, deficit=deficit, multiplier=multiplier, sign=sign, alignment_rank=rank, dimension=len(h_basis), parametrizing_degree=max_degree, best=max(results, key=lambda row: row['margin']))
    print(json.dumps(report))
    return report
