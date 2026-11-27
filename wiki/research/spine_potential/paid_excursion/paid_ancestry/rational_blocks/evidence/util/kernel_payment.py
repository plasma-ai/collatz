"""Exact finite kernel tests with complete source and endpoint checks; no asymptotic inference from samples."""
from kernel_common import require
import itertools
import math
from flint import fmpz

def parameters(q):
    r = 2 * q - 1
    t = r
    periods = []
    n = 16 * r + 1
    while len(periods) < r:
        if math.gcd(n, t) == 1 and fmpz(n).is_prime():
            periods.append(n)
        n += 2
    S = 1 + sum((p - 1 for p in periods))
    require(periods[0] * periods[1] > 2 * S, 'periods[0] * periods[1] > 2 * S')
    ell = max(13, 2 * q + 1)
    while ell % 4 != 1 or math.gcd(ell, t * math.prod(periods)) != 1 or (not fmpz(ell).is_prime()):
        ell += 1
    require(min(ell, *periods) > 2 * q - 2, 'min(ell, *periods) > 2 * q - 2')
    return {'q': q, 'r': r, 't': t, 'periods': periods, 'S': S, 'R': t * S, 'ell': ell, 'pair_lower': periods[0] * periods[1], 'pair_needed': 2 * S}

def source_test(p, q, offset, periods, ell):
    t = len(periods)
    S = 1 + sum((v - 1 for v in periods))
    D = t * S * ell
    M = D - 1
    J = 2 * M
    T = M + J - 1
    nonresidue = next((n for n in range(1, ell) if pow(n, (ell - 1) // 2, ell) == ell - 1))

    def chi(n):
        return 0 if n == 0 else 1 if pow(n, (ell - 1) // 2, ell) == 1 else -1
    aa = [(1 + chi(n) + int(n == 0) + 2 * int(n == nonresidue)) // 2 for n in range(ell)]
    e = [aa[n % ell] * int(n // t % periods[n % t] == 0) for n in range(T)]
    B = 0
    qp = 1
    pp = 1
    for bit in e:
        B = p * B + qp * (offset + bit)
        qp *= q
        pp *= p
    v0 = -B * pow(pp, -1, qp) % qp
    if v0 == 0:
        v0 = qp
    v = v0
    Z = [(p - q) * v + offset]
    for bit in e:
        num = p * v + offset + bit
        require(num % q == 0, 'num % q == 0')
        v = num // q
        Z.append((p - q) * v + offset)
    c = {0: 1}
    for period in periods:
        gap = t * ell * period
        out = {}
        for j, a in c.items():
            out[j] = out.get(j, 0) - a
            out[j + gap] = out.get(j + gap, 0) + a
        c = {j: a for j, a in out.items() if a}
    K = max(c)
    require(K < J, 'K < J')
    for i in range(M):
        require(sum((a * e[i + j] for j, a in c.items())) == 0, 'sum((a * e[i + j] for j, a in c.items())) == 0')
    value = sum((a * Z[j] for j, a in c.items()))
    require(value > 0 and value % q ** M == 0, 'value > 0 and value % q ** M == 0')
    require((Z[0] + 1) * 2 ** t * p ** K > q ** (M + K), '(Z[0] + 1) * 2 ** t * p ** K > q ** (M + K)')
    weighted_integer = sum((abs(a) * p ** j * q ** (K - j) for j, a in c.items()))
    require((Z[0] + 1) * weighted_integer > q ** (M + K), '(Z[0] + 1) * weighted_integer > q ** (M + K)')
    return {'row': [p, q, offset], 'periods': periods, 'ell': ell, 'M': M, 'J': J, 'endpoint': T, 'source_bits': v0.bit_length(), 'state_sum_bits': value.bit_length(), 'relation_degree': K, 'relation_l1': sum((abs(a) for a in c.values())), 'positive_divisible_sum': True, 'paid_smallness_fails': True}

def run():
    out = {'parameters': [], 'admitted_controls': []}
    for q in [8, 128, 2048]:
        row = parameters(q)
        out['parameters'].append(row)
    for periods, ell in [([3], 13), ([7, 11, 13], 17)]:
        for p, q, r in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
            row = source_test(p, q, r, periods, ell)
            out['admitted_controls'].append(row)
    return out
