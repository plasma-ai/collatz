"""Exact carry pins, recurrence invariants and prime-place controls.

Finite scans are implementation checks, never an asymptotic claim.
"""
from exact_checks import require
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parents[1] / 'output'

def word(kind):
    """Exact fixed test words; seed cases have 160 actual letters only."""
    from math import isqrt
    if kind == 'tm':
        return ramp_word('tm', 120)
    if kind == 'burst':
        result = []
        for i in range(120):
            d = 16 + i
            b = (3 * (d + 1) - (isqrt(d - 1) + 1) - 2) // 4
            result += [1] * d + [0] + [1, 0] * b
        return result
    if kind.startswith('seed'):
        result = orbit(int(kind[4:]), 160) + [0]
        for d in range(16, 80):
            result += [1] * d + [0]
        return result
    raise ValueError(kind)

def affine(w):
    a, b = (1, 0)
    for t, bit in enumerate(w):
        if bit:
            a *= 3
            b = 3 * b + (1 << t)
    return (a, b)

def source(w):
    a, b = affine(w)
    Q = 1 << len(w)
    return -b * pow(a, -1, Q) % Q

def coefficients(w, N):
    previous, evens, result = (0, 0, [])
    for bit in w:
        if bit:
            result.append((1 << evens) - (1 << previous))
            previous = evens
            if len(result) == N:
                return result
        else:
            evens += 1
    raise ValueError('word too short')

def height(rho, Q, alpha, beta):
    middle = -(alpha + beta) / 2
    q = (middle - rho) // Q
    return min((max(abs(rho + j * Q + alpha), abs(rho + j * Q + beta)) for j in (q, q + 1)))

def rational_pins():
    result = []
    for periods in (4, 8, 16, 32):
        w = [1, 1, 1, 0] * periods
        H, Q, N = (len(w), 1 << len(w), 3 * periods)
        rho = source(w)
        p, q = (-19, 11)
        require((q * rho - p) % Q == 0, '(q * rho - p) % Q == 0')
        f = coefficients(w, N)
        alpha = F(1) + f[0]
        beta = 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in enumerate(f)))
        eta = height(rho, Q, alpha, beta)
        rational_cap = q * max(abs(F(p, q) + alpha), abs(F(p, q) + beta))
        require(rational_cap == 8, 'rational_cap == 8')
        forms = []
        for a in (3, 9):
            b = Q - a * rho
            require(gcd(a, b) == 1 and a % 6 == 3 and b % 3, 'gcd(a, b) == 1 and a % 6 == 3 and b % 3')
            cost = (abs(b - alpha * a) + abs(beta * a - b)) / (beta - alpha)
            value_numerator = a * p + b * q
            require(value_numerator and value_numerator % Q == 0, 'value_numerator and value_numerator % Q == 0')
            require(F(Q, cost) <= rational_cap, 'F(Q, cost) <= rational_cap')
            forms.append(dict(a=a, b=str(b), cost=str(cost)))
        result.append(dict(periods=periods, H=H, rho=str(rho), signed_integer_height=str(eta), rational_cap=str(rational_cap), forms=forms))
    for H in (6, 12, 24):
        Q = 1 << H
        rho = (Q - 1) // 3
        require((3 * rho + 1) % Q == 0, '(3 * rho + 1) % Q == 0')
        alpha, beta = (F(1), F(2))
        require(F(3) * max(abs(F(-1, 3) + alpha), abs(F(-1, 3) + beta)) == 5, 'F(3) * max(abs(F(-1, 3) + alpha), abs(F(-1, 3) + beta)) == 5')
        require(3 * rho + 1 == Q and gcd(3, 1) == 1, '3 * rho + 1 == Q and gcd(3, 1) == 1')
    return result

def contact_dependence():
    rows = []
    for w, expected_c, expected_cost in [([1, 1, 0, 1, 1, 1], [0, 0, 1, 0], F(9, 2)), ([1, 1, 0, 1, 0, 1, 1], [0, 0, 1, 2], F(6))]:
        c = coefficients(w, 4)
        require(c == expected_c, 'c == expected_c')
        b = [F(cj * 2 ** j, 3 ** j) for j, cj in enumerate(c)]
        beta = [F(1), F(1), F(13, 9)]
        ratio = b[3] / b[2]
        u2 = F(9, 4)
        u1 = -ratio * u2
        u0 = -u1 - u2
        u = [u0, u1, u2]
        require(sum(u) == 0 and sum((x * y for x, y in zip(u, beta))) == 1, 'sum(u) == 0 and sum((x * y for x, y in zip(u, beta))) == 1')
        require(sum((u[k] * b[k + 1] for k in range(3))) == 0, 'sum((u[k] * b[k + 1] for k in range(3))) == 0')
        cost = sum(map(abs, u))
        require(cost == expected_cost, 'cost == expected_cost')
        rows.append(dict(word=''.join(map(str, w)), coefficients=c, rho=source(w), alpha='1', beta='13/9', image=[0, 1], lift=list(map(str, u)), quotient_cost=str(cost)))
    return rows

def recurrence_tests():
    ds = list(range(4, 19))
    m = [F(1)]
    for d, e in zip(ds, ds[1:]):
        m.append((3 ** d * m[-1] + 1) / 2 ** (e + 1))
    for i in range(len(m) - 2):
        require(2 ** (ds[i + 2] + 1) * m[i + 2] == (2 ** (ds[i + 1] + 1) + 3 ** ds[i + 1]) * m[i + 1] - 3 ** ds[i] * m[i], '2 ** (ds[i + 2] + 1) * m[i + 2] == (2 ** (ds[i + 1] + 1) + 3 ** ds[i + 1]) * m[i + 1] - 3 ** ds[i] * m[i]')
    p, q = (81, 32)
    ms = [1] * 8
    require(all((q * ms[i + 2] == (q + p) * ms[i + 1] - p * ms[i] for i in range(6))), 'all((q * ms[i + 2] == (q + p) * ms[i + 1] - p * ms[i] for i in range(6)))')
    require(all((q * ms[i + 1] - p * ms[i] == -49 for i in range(7))), 'all((q * ms[i + 1] - p * ms[i] == -49 for i in range(7)))')
    S = T = 0
    pi = F(1)
    normalized = []
    for i in range(len(m)):
        if i:
            S += ds[i - 1]
            T += ds[i] + 1
            pi *= F(3 ** ds[i - 1], 2 ** (ds[i] + 1))
        require(pi == F(3 ** S, 2 ** T), 'pi == F(3 ** S, 2 ** T)')
        normalized.append(m[i] / pi)
    require(all((x < y for x, y in zip(normalized, normalized[1:]))), 'all((x < y for x, y in zip(normalized, normalized[1:])))')
    return dict(ramp_initial_values=list(map(str, m[:5])), homogeneous_lattice_witness=ms, toll=-49, required_toll=1, normalized_limit_positive=True)

def measure_tests():
    counts = []
    for n in range(1, 9):
        Q = 1 << n
        pushed = Counter((((3 * x + 1) // 2 if x % 2 else x // 2) % Q for x in range(2 * Q)))
        require(set(pushed) == set(range(Q)) and set(pushed.values()) == {2}, 'set(pushed) == set(range(Q)) and set(pushed.values()) == {2}')
        require((3 * (2 * Q - 1) + 1) // 2 % Q == Q - 1, '(3 * (2 * Q - 1) + 1) // 2 % Q == Q - 1')
        counts.append(n)
    deep = F(7, 518)
    require(deep < F(2, 5), 'deep < F(2, 5)')
    require(F(2, 5) + F(3, 5) * F(1, 2) == F(7, 10), 'F(2, 5) + F(3, 5) * F(1, 2) == F(7, 10)')
    require(3 ** 7 > 2 ** 10, '3 ** 7 > 2 ** 10')
    require(3 ** 5 < 2 ** 8, '3 ** 5 < 2 ** 8')
    return dict(haar_invariance_levels=counts, formal_all_time_density_counterexample=str(deep), mixture_atom='2/5', mixture_odd_mass='7/10', positive_drift_integer_comparison=[3 ** 7, 2 ** 10], safe_actual_atom_lower_bound='1/25')

def ramp_word(kind, blocks):
    d = 4
    result = []
    for i in range(blocks):
        result += [1] * d + [0]
        d += 1 + (i.bit_count() % 2 if kind == 'tm' else 0)
    return result

def orbit(M, length):
    result = []
    x = M
    for _ in range(length):
        bit = x % 2
        result.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return result

def backward_test(w, label, M=None):
    rho = source(w)
    a, b = (1, 0)
    wrong = []
    negative_reps = 0
    different_reps = 0
    match_suffix_start = 0
    for t, bit in enumerate(w):
        mod = 1 << t
        r = b * pow(mod, -1, a) % a if a > 1 else 0
        num = mod * r - b
        require(num % a == 0, 'num % a == 0')
        s = num // a
        require(s % mod == rho % mod, 's % mod == rho % mod')
        require(-F(b, a) <= s < F(mod) - F(b, a), '-F(b, a) <= s < F(mod) - F(b, a)')
        parity_match = r % 2 == bit
        lift_match = (s - rho) % (2 * mod) == 0
        require(parity_match == lift_match, 'parity_match == lift_match')
        if not parity_match:
            wrong.append(t)
            match_suffix_start = t + 1
        if s < 0:
            negative_reps += 1
        if s != rho % mod:
            different_reps += 1
        if M is not None and s == M:
            require(parity_match, 'parity_match')
        if bit:
            a *= 3
            b = 3 * b + mod
    return dict(label=label, length=len(w), wrong_count=len(wrong), first_wrong=wrong[:20], last_wrong=wrong[-10:], canonical_representative_differences=different_reps, negative_representatives=negative_reps, matching_final_suffix_begins=match_suffix_start, parity_digit_identity=True)

def cycle_tests():
    result = []
    for a, eta, M, d, g in ((3, 1, 1, 1, 1), (3, -1, 5, 2, 1), (5, 1, 1, 2, 3)):
        x = M
        xs = []
        while x not in xs:
            xs.append(x)
            y = (a - 2) * x + eta
            z = (a * x + eta) // 2 if x % 2 else x // 2
            yz = (a - 2) * z + eta
            require(yz == (a * y // 2 if x % 2 else (y + eta) // 2), 'yz == (a * y // 2 if x % 2 else (y + eta) // 2)')
            if a == 5:
                require(y % 3 == 1, 'y % 3 == 1')
            x = z
        require(x == M, 'x == M')
        y = (a - 2) * M + eta
        bank = F(y, 2 ** d)
        require(bank == 1, 'bank == 1')
        require(2 ** (g + d) * bank == a ** d * bank + eta * (2 ** g - 1), '2 ** (g + d) * bank == a ** d * bank + eta * (2 ** g - 1)')
        result.append(dict(a=a, eta=eta, cycle=xs, d=d, g=g, bank=str(bank)))
    return result
