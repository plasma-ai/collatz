"""Mixed-shift coefficient lattices and rigorously bounded real errors."""
import contextlib
import io
import json
from functools import lru_cache
from math import gcd
from flint import fmpq, fmpz_mat
from util.coupled import solve, C
from util.common import verify

@lru_cache(None)
def real_beta(precision):
    total = fmpq(0)
    for j in range(10000):
        term = fmpq(2) ** (2 * j + C.phi(j)) / fmpq(3) ** (j + C.phi(j) + 1)
        ratio = fmpq(4, 3) * fmpq(2, 3) ** ((j + 3) // 3)
        if ratio < 1:
            tail = term / (1 - ratio)
            if tail * (1 << precision) < 1:
                return (total, tail)
        total += term
    raise RuntimeError('real tail limit exhausted')

def ceil_log(value):
    if value == 0:
        return None
    numerator, denominator = (abs(int(value.numerator)), int(value.denominator))
    exponent = numerator.bit_length() - denominator.bit_length()
    above = numerator > denominator << exponent if exponent >= 0 else numerator << -exponent > denominator
    return exponent + int(above)

def floor_log(value):
    if value == 0:
        return None
    exponent = ceil_log(value)
    power = fmpq(2) ** exponent
    return exponent if value == power else exponent - 1

def mix(forms, label):
    V = max((v for row, v in forms))
    basis = []
    for row, v in forms:
        generators = fmpz_mat(basis + [[c << V - v for c in row]])
        h, t = generators.hnf(transform=True)
        verify(t * generators == h and abs(t.det()) == 1, 't * generators == h and abs(t.det()) == 1')
        basis = [[int(h[i, j]) for j in range(2)] for i in range(h.nrows()) if any((h[i, j] for j in range(2)))]
    base = fmpz_mat(basis)
    verify(base.nrows() == 2, 'base.nrows() == 2')
    det = abs(int(base.det()))
    reduced, t = base.lll(transform=True)
    verify(t * base == reduced and abs(t.det()) == 1, 't * base == reduced and abs(t.det()) == 1')
    precision = max(V + 1024, 2 * sum((abs(int(x)) for x in reduced.entries())).bit_length() + 256)
    modulus = 1 << precision
    rho = C.seed(precision)
    candidates = []
    for a in range(-8, 9):
        for b in range(-8, 9):
            row = [a * int(reduced[0, j]) + b * int(reduced[1, j]) for j in range(2)]
            if not row[1]:
                continue
            content = gcd(*row)
            row = [c // content for c in row]
            value = C.evaluate(row, rho, modulus)
            verify(value, 'value')
            H = sum(map(abs, row)).bit_length()
            v = C.v2(value)
            candidates.append((v - H, row, H, v))
    best = max(candidates, key=lambda x: x[0])
    negative = [candidate for candidate in candidates if candidate[1][0] * candidate[1][1] > 0]
    best_negative = max(negative, key=lambda x: x[0]) if negative else None
    reports = []
    for candidate in (best, best_negative):
        if candidate is None:
            reports.append(None)
            continue
        margin, row, H, v = candidate
        precision = ((2 * H + 128) // 1024 + 1) * 1024
        beta, error = real_beta(precision)
        center = row[0] - row[1] * beta
        upper = abs(center) + abs(row[1]) * error
        lower = max(fmpq(0), abs(center) - abs(row[1]) * error)
        verify(0 <= lower <= upper, '0 <= lower <= upper')
        reports.append(dict(margin=margin, H=H, V=v, root_negative=row[0] * row[1] > 0, real_error_upper_log=ceil_log(upper), real_error_lower_log=floor_log(lower), certified_small_real_error=3 * upper < 1))
    report = dict(label=label, number_forms=len(forms), aligned_precision=V, index_v2=C.v2(det), odd_index_bits=(det >> C.v2(det)).bit_length(), best=reports[0], best_negative=reports[1])
    print(json.dumps(report))
    return report
