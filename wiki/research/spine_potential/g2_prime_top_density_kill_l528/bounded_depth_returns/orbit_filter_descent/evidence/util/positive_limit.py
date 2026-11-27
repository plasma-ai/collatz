"""Positive-limit filter calibration and finite offset searches at one fixed source."""
import json
from fractions import Fraction as F
from pathlib import Path
from .exact import T, literal_x_chain
HERE = Path(__file__).resolve().parents[1] / 'assets'
P, Q = (243, 128)

def coeffs(D, N):
    n, K, psi = (D - 1, N, [])
    for i in range(n):
        a = K * pow(Q ** (n - i), -1, P) % P
        if a > 121:
            a -= P
        psi.append(a)
        K = (K - a * Q ** (n - i)) // P
    psi.append(K)
    co = [-psi[0]] + [psi[i - 1] - psi[i] for i in range(1, D)] + [psi[-1]]
    if not sum(co) == 0:
        raise RuntimeError('sum(co) == 0')
    if not sum((a * P ** i * Q ** (D - i) for i, a in enumerate(co))) == 115 * N:
        raise RuntimeError('sum((a * P ** i * Q ** (D - i) for i, a in enumerate(co))) == 115 * N')
    if not max(map(abs, psi)) <= 135:
        raise RuntimeError('max(map(abs, psi)) <= 135')
    if not max(map(abs, co)) <= 270:
        raise RuntimeError('max(map(abs, co)) <= 270')
    return co

def rounded_n(rho, D):
    value = rho * Q ** D / 115
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)

def survives(y, cap):
    for t in range(cap):
        a = 0
        for _ in range(7):
            a += y & 1
            y = T(y)
        if a != 5:
            return t
    return cap

def main():
    fixture = json.loads((HERE / 'first_filter_fixture.json').read_text())
    tape = fixture['input_word']
    xs = literal_x_chain(tape)
    n, L = (xs[0], len(tape))
    b0 = (17 * n - 55 - 20 * tape[0]) // 32
    if not 32 * b0 == 17 * n - 55 - 20 * tape[0]:
        raise RuntimeError('32 * b0 == 17 * n - 55 - 20 * tape[0]')
    if not survives(b0, L - 1) == L - 1:
        raise RuntimeError('survives(b0, L - 1) == L - 1')
    calibration = []
    rho = F(17, 32)
    for D in sorted({8, 16, L // 2, L - 2, L - 1, L}):
        N = rounded_n(rho, D)
        co = coeffs(D, N)
        slope = F(115 * N, Q ** D)
        z = sum((a * x for a, x in zip(co, xs)))
        h = sum((abs(a) for a in co)) // 2
        error_bound = abs(slope - rho) * (n + F(287, 115))
        total_bound = error_bound + F(36 * h, 115) + F(844, 115)
        if not abs(z - b0) <= total_bound:
            raise RuntimeError('abs(z - b0) <= total_bound')
        calibration.append(dict(D=D, N=N, slope=str(slope), max_coeff=max(map(abs, co)), coefficient_l1=2 * h, offset=z - b0, leading_error_bound=str(error_bound), total_bound_ceiling=-(-total_bound.numerator // total_bound.denominator)))
    scans = []
    D = L
    for rho in (F(17, 32), F(1, 2), F(1, 3), F(1, 4), F(1, 8)):
        N = rounded_n(rho, D)
        co = coeffs(D, N)
        z = sum((a * x for a, x in zip(co, xs)))
        radius = 100 * (D + 1)
        histogram = {}
        best = []
        maximum = -1
        for E in range(-radius, radius + 1):
            y = z - E
            if not 0 < y < n:
                raise RuntimeError('0 < y < n')
            length = survives(y, L - 1)
            histogram[length] = histogram.get(length, 0) + 1
            if length > maximum:
                maximum, best = (length, [dict(E=E, y=y)])
            elif length == maximum:
                best.append(dict(E=E, y=y))
        scans.append(dict(rho=str(rho), D=D, radius=radius, maximum=maximum, histogram=histogram, best=best, known_b_offset=z - b0 if rho == F(17, 32) else None))
    out = dict(source=n, input_blocks=L, known_b=b0, calibration=calibration, scans=scans)
    return out
