"""Exact sparse-polynomial separation, stable quotient bounds and fixed-source full-alphabet controls."""
from kernel_common import require
from fractions import Fraction
import hashlib
import itertools
import math
import random
from array import array

def constants(p, q, L):
    A = 2
    while p ** (A - 1) < q ** A:
        A += 1
    B = 1
    while p ** B < 2 * L * q ** B:
        B += 1
    G = B * (A ** (L - 1) - 1) // (A - 1)
    return (A, B, G)

def isolation_certificate(p, q, coeff):
    terms = sorted(((n, a) for n, a in coeff.items() if a), reverse=True)
    L = sum((abs(a) for n, a in terms))
    if not L:
        return None
    rho = Fraction(p, q)
    value = sum((a * rho ** n for n, a in terms), Fraction(0))
    A, B, G = constants(p, q, L)
    if not value:
        return {'zero': True, 'L': L}
    i = 0
    while i < len(terms):
        lead = terms[i][0]
        partial = Fraction(terms[i][1])
        D = 0
        i += 1
        while True:
            if not partial:
                break
            require(partial.denominator <= p ** D, 'partial.denominator <= p ** D')
            require(abs(partial) * p ** D >= 1, 'abs(partial) * p ** D >= 1')
            if i == len(terms) or lead - terms[i][0] >= A * D + B:
                require(D <= G, 'D <= G')
                require(2 * abs(value) * p ** D >= 1, '2 * abs(value) * p ** D >= 1')
                return {'zero': False, 'L': L, 'certificate_span': D, 'G': str(G)}
            exponent, coefficient = terms[i]
            i += 1
            D = lead - exponent
            partial += coefficient * rho ** (-D)
    raise AssertionError('nonzero polynomial had no surviving cluster')

def multiply_linear(p, q, coeff):
    out = {}
    for n, a in coeff.items():
        out[n] = out.get(n, 0) - p * a
        out[n + 1] = out.get(n + 1, 0) + q * a
    return {n: a for n, a in out.items() if a}

def full_alphabet_control(p, q, r, v0, L=2):
    E = q - 1
    Z0 = (p - q) * v0 + r
    A, B, G = constants(p, q, L)
    M = max(1, math.ceil((math.log(2 * E * L) + G * math.log(p) - math.log(Z0)) / math.log(p / q)) + 2)
    while True:
        J = 2 * M
        cond1 = (Z0 + E) * L * p ** (J - 1) <= q ** (M + J - 1)
        cond2 = 2 * E * L * p ** G * q ** M < Z0 * p ** M
        if cond1 and cond2:
            break
        M += 1
    N = M + J - 1
    v = v0
    digits = []
    for i in range(N):
        e = (-p * v - r) % q
        require(0 <= e <= E, '0 <= e <= E')
        numerator = p * v + r + e
        require(numerator % q == 0, 'numerator % q == 0')
        v = numerator // q
        digits.append(e)
    raw = array('H', digits).tobytes()
    stride = array('H').itemsize
    hashes = set()
    for j in range(J):
        col = raw[stride * j:stride * (j + M)]
        require(any(col), 'any(col)')
        hashes.add(hashlib.sha256(col).digest())
    require(len(hashes) == J, 'len(hashes) == J')
    return {'row': [p, q, r], 'v0': v0, 'Z0': Z0, 'E': E, 'L': L, 'A': A, 'B': B, 'G': G, 'M': M, 'J': J, 'endpoint': N, 'endpoint_bits': v.bit_length(), 'paid_conditions': True, 'no_l1_le_2': True}

def run():
    random.seed(0)
    rows = [(9, 8), (243, 128), (2187, 2048), (3, 2), (25, 8)]
    checks = 0
    zero_cases = 0
    max_span = 0
    for p, q in rows:
        for values in itertools.product((-1, 0, 1), repeat=6):
            if not any(values):
                continue
            cert = isolation_certificate(p, q, dict(enumerate(values)))
            checks += 1
            zero_cases += int(cert['zero'])
            max_span = max(max_span, cert.get('certificate_span', 0))
        for trial in range(80):
            positions = random.sample(range(2001), random.randint(1, 8))
            coeff = {n: random.choice((-3, -2, -1, 1, 2, 3)) for n in positions}
            if trial % 3 == 0:
                coeff = multiply_linear(p, q, coeff)
            cert = isolation_certificate(p, q, coeff)
            checks += 1
            zero_cases += int(cert['zero'])
            max_span = max(max_span, cert.get('certificate_span', 0))
        for trial in range(40):
            rpoly = {n: random.randint(-5, 5) for n in random.sample(range(100), 10)}
            cpoly = multiply_linear(p, q, rpoly)
            require((p - q) * sum((abs(a) for a in rpoly.values())) <= sum((abs(a) for a in cpoly.values())), '(p - q) * sum((abs(a) for a in rpoly.values())) <= sum((abs(a) for a in cpoly.values()))')
    out = {'sparse_checks': checks, 'zero_cases': zero_cases, 'largest_certified_span': max_span, 'A_values': [{'p': p, 'q': q, 'A': constants(p, q, 1)[0], 'critical_log': math.log(q ** 3 / p ** 2)} for p, q in rows], 'full_alphabet_controls': []}
    for row in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        entry = full_alphabet_control(*row, v0=1)
        out['full_alphabet_controls'].append(entry)
    return out
