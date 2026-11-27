"""Actual finite originals, complete terminal guards and binary splitting."""
from fractions import Fraction as F
from math import ceil
from checks import require
from core import binomial_q, convolution, primitive_pair, v2
q = F(8, 9)

def coefficient_exponents(bits, count):
    c = 0
    result = [(0, 0)]
    for j in range(1, count + 1):
        c += bits[j - 1]
        exponent = j * (j - 1) // 2 + c
        result.append((3 * exponent + 7 * j, 2 * exponent + 5 * j))
    return result


def partial_numerator(exponents):
    value, old_e = (1, 0)
    for d, e in exponents[1:]:
        value = value * 3 ** (e - old_e) + 2 ** d
        old_e = e
    require(value % 3 != 0, 'value % 3 != 0')
    return value


def least_legal_b(bits, terminal_bits=3):
    exponents = coefficient_exponents(bits, len(bits))
    d, e = exponents[-1]
    numerator = partial_numerator(exponents) - 3 ** e
    modulus = 2 ** (d + terminal_bits)
    b = numerator * pow(3, -e, modulus) % modulus
    b += (-1 - b) * pow(modulus, -1, 9) % 9 * modulus
    require(b > 0 and b % 9 == 8 and (v2(b) == 7 + 3 * bits[0]), 'b > 0 and b % 9 == 8 and (v2(b) == 7 + 3 * bits[0])')
    return b


def uniform_constant():
    initial = F(1)
    for j in range(1, 17):
        initial /= 1 - q ** j
    tail_log_upper = q ** 17 / ((1 - q) * (1 - q ** 17))
    require(initial < 2 ** 16, 'initial < 2 ** 16')
    require(tail_log_upper < 2, 'tail_log_upper < 2')
    require((1 - F(128, 243)) ** (-2) < 5, '(1 - F(128, 243)) ** (-2) < 5')
    require(3 ** 41 < 2 ** 65, '3 ** 41 < 2 ** 65')
    margin = F(109, 82 * 32 ** 2) + F(116, 41 * 32) - F(7, 82)
    require(margin == F(365, 83968) and margin > 0, 'margin == F(365, 83968) and margin > 0')
    return {'height_constant_bits': 22, 'quadratic_margin_lower': str(margin)}


def window_rows():
    out = []
    for s in (17, 33, 65, 129, 257):
        n = ceil(s / 32)
        length = 2 * n + 1
        count = s + length
        bits = [int(j > 0 and j & j - 1 == 0) for j in range(count)]
        require(all((bit == 0 for bit in bits[s:])), 'all((bit == 0 for bit in bits[s:]))')
        b0 = least_legal_b(bits)
        b = b0
        local_b = None
        for j in range(count):
            if j == s:
                local_b = b
            m = j + 1 + bits[j]
            require(b > 0 and v2(b) == 3 * m + 4, 'b > 0 and v2(b) == 3 * m + 4')
            u = (4 * b - 5) // 9
            require(9 * u == 4 * b - 5 and u > 0 and (u % 32 == 3), '9 * u == 4 * b - 5 and u > 0 and (u % 32 == 3)')
            after_three = (27 * u - 1) // 16
            require(v2(after_three + 1) == 3 * m + 2, 'v2(after_three + 1) == 3 * m + 2')
            after_twos = 9 ** m * ((after_three + 1) // 8 ** m) - 1
            require(after_twos % 32 == 3, 'after_twos % 32 == 3')
            b = 3 ** (2 * m + 3) * (b // 2 ** (3 * m + 4)) - 1
            require(b == (9 * after_twos + 5) // 4, 'b == (9 * after_twos + 5) // 4')
        require(b > 0 and b % 8 == 0, 'b > 0 and b % 8 == 0')
        z = F(16, 27) * q ** (s + 1)
        Q = [(-1) ** k * binomial_q(n, k, q) * q ** (k * n) for k in range(n + 1)]
        coeff = [q ** (j * (j - 1) // 2) for j in range(2 * n + 2)]
        P = [convolution(Q, coeff, j) for j in range(n + 1)]
        A, B, clear = primitive_pair(P, Q, z)
        V = 3 * n * (3 * n + 1) // 2 + (3 * (s + 1) + 4) * (2 * n + 1)
        require(v2(clear) == 0, 'v2(clear) == 0')
        N = B * (local_b + 1) - A
        require(N != 0 and v2(N) == V, 'N != 0 and v2(N) == V')
        H = max(abs(A), abs(B))
        ds, es = coefficient_exponents(bits, s)[-1]
        require(2 ** (V + ds) <= (b0 + 2) * H * 3 ** es, '2 ** (V + ds) <= (b0 + 2) * H * 3 ** es')
        paid_gain_lower = V + ds - (H * 3 ** es).bit_length()
        out.append({'start': s, 'denominator_degree': n, 'window_length': length, 'actual_original_b_bits': b0.bit_length(), 'local_height_bits': H.bit_length(), 'valuation': V, 'paid_gain_lower_bits': paid_gain_lower})
    return out


def endpoint_regression():
    bits = [int(j > 0 and j & j - 1 == 0) for j in range(20)]
    b0 = least_legal_b(bits, terminal_bits=1)
    b = b0
    for j, bit in enumerate(bits):
        m = j + 1 + bit
        require(v2(b) == 3 * m + 4, 'v2(b) == 3 * m + 4')
        b = 3 ** (2 * m + 3) * (b // 2 ** (3 * m + 4)) - 1
    u = (4 * b - 5) // 9
    require(b % 2 == 0 and u % 32 != 3, 'b % 2 == 0 and u % 32 != 3')
    return {'accelerated_transitions': 20, 'old_source': str(b0), 'terminal_b_valuation': v2(b), 'terminal_u_mod_32': u % 32, 'repair': 'terminal modulus raised from 2^(D+1) to 2^(D+3)'}


def automatic_split():
    count = 0
    for p in (2, 4, 8, 16, 32):
        prefix = [j.bit_count() % 2 for j in range(p)]
        C = [0]
        for bit in prefix:
            C.append(C[-1] + bit)
        for h in range(24):
            letter = h.bit_count() % 2
            for t in range(p):
                j = p * h + t
                actual = sum((i.bit_count() % 2 for i in range(j)))
                predicted = p * h // 2 + (C[t] if not letter else t - C[t])
                require(actual == predicted, 'actual == predicted')
                left = j * (j - 1) // 2 + actual
                right = p * p * h * (h - 1) // 2 + (p * p // 2 + p * t) * h
                right += t * (t - 1) // 2 + (C[t] if not letter else t - C[t])
                require(left == right, 'left == right')
                count += 1
        for t in range(p):
            for u in range(t):
                require(p * (t - u) % (p * p) != 0, 'p * (t - u) % (p * p) != 0')
        require(sum((C[t] != t - C[t] for t in range(p))) == p // 2, 'sum((C[t] != t - C[t] for t in range(p))) == p // 2')
    for j in range(256):
        h, parity = divmod(j, 2)
        sign = (-1) ** j.bit_count()
        require(sign == (-1) ** parity * (-1) ** h.bit_count(), 'sign == (-1) ** parity * (-1) ** h.bit_count()')
        require(j * j == 4 * h * h + parity * (4 * h + 1), 'j * j == 4 * h * h + parity * (4 * h + 1)')
        count += 1
    bits = [j.bit_count() % 2 for j in range(1026)]
    rows = []
    for p in (8, 16, 32, 64, 128, 256, 512, 1024):
        N = p - 1
        exponents = coefficient_exponents(bits, N + 1)
        numerator = partial_numerator(exponents[:N + 1])
        denominator = 3 ** exponents[N][1]
        height = max(numerator, denominator)
        require(numerator % 3 != 0, 'numerator % 3 != 0')
        valuation = exponents[N + 1][0]
        rows.append({'dyadic_split_width': p, 'terms_after_constant': N, 'primitive_height_bits': height.bit_length(), 'exact_valuation': valuation, 'gain_lower_bits': valuation - height.bit_length(), 'distinct_tschakaloff_values': p, 'distinct_weighted_values': p // 2})
    return {'coefficient_checks': count, 'truncation_rows': rows}
