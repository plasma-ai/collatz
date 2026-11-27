"""Exact source phases, carry witnesses, and finite floating sampling diagnostics."""
from .checks import need
import json
import math
from collections import Counter
from fractions import Fraction
import numpy as np

def orbit(m, horizon, offset=1):
    x = m
    odd = 0
    xs, os, coeffs = ([x], [0], [Fraction(1)])
    for u in range(horizon):
        odd += x & 1
        x = (3 * x + offset) // 2 if x & 1 else x // 2
        xs.append(x)
        os.append(odd)
        coeffs.append(Fraction(3 ** odd, 2 ** (u + 1)))
    return (xs, os, coeffs)

def exact_tests():
    checked = 0
    for n in range(1, 11):
        q = 2 ** n
        counts = Counter()
        for m in range(q):
            xs, os, coeffs = orbit(m, n)
            phase = sum((2 ** v * pow(3 ** os[v], -1, q) for v in range(n) if xs[v] % 2 == 0)) % q
            need((-1 - phase) % q == m, (n, m, 'terminal inverse phase'))
            counts[os[-1]] += 1
            if m < q // 2:
                _, other, _ = orbit(m + q // 2, n)
                need(sorted([os[-1], other[-1]]) == [os[-2], os[-2] + 1], (n, m, 'opposite lifted last parity'))
            checked += 1
        need(all((counts[o] == math.comb(n, o) for o in range(n + 1))), (n, 'binomial polynomial'))
    need(Fraction(553, 500) ** 4 < Fraction(3, 2), 'lower fourth root 3/2')
    need(Fraction(21, 25) ** 4 < Fraction(1, 2), 'lower fourth root 1/2')
    need(Fraction(49, 40) ** 2 > Fraction(3, 2), 'upper square root 3/2')
    need(Fraction(177, 250) ** 2 > Fraction(1, 2), 'upper square root 1/2')
    need(Fraction(1107, 1000) ** 4 > Fraction(3, 2), 'upper fourth root 3/2')
    need(Fraction(841, 1000) ** 4 > Fraction(1, 2), 'upper fourth root 1/2')
    need(Fraction(487, 500) ** 4 < Fraction(9, 10), 'fixed kappa excludes nontrivial cycles')
    witnesses = []
    for m, h in [(27, 22), (31, 22), (27, 55), (31, 55), (27, 100), (31, 100), (63728127, 375), (2 ** 22 - 1, 22), (2 ** 55 - 1, 55)]:
        xs, os, cs = orbit(m, h)
        gamma = Fraction(m + 1)
        records, low = ([0], cs[0])
        even_records, even_low = ([], None)
        max_error = Fraction(1)
        for u in range(h + 1):
            need(Fraction(xs[u] + 1) == cs[u] * gamma, (m, u, 'shifted carry'))
            if cs[u] < low:
                records.append(u)
                low = cs[u]
            max_error = max(max_error, Fraction(xs[u], m) / cs[u])
            if u < h and xs[u] % 2 == 0:
                if even_low is None or cs[u] < even_low:
                    even_records.append(u)
                    even_low = cs[u]
                gamma += 1 / cs[u]
        sigma = next((u for u in range(1, h + 1) if cs[u] < 1), None)
        witnesses.append({'m': m, 'H': h, 'sigma': sigma, 'x_H': xs[-1], 'coefficient_minimum_records': records, 'even_injection_minimum_records': even_records, 'max_carry_log': math.log(float(max_error)), 'first_repeat': next((u for u in range(1, h + 1) if xs[u] in xs[:u]), None)})
    selected = []
    for m in range(17, 33):
        xs, os, cs = orbit(m, 56)
        if all((c >= 1 for c in cs[:56])):
            selected.append((m, xs[55], xs[55] & 1, os[55]))
    need([row[:3] for row in selected] == [(27, 122, 0), (31, 46, 0)],
         'original I16 survivors have two even next parities at horizon 55')
    for row in witnesses:
        if row['m'] in (27, 31) and row['H'] == 100:
            expected = (59, 71) if row['m'] == 27 else (56, 68)
            need((row['sigma'], row['first_repeat']) == expected,
                 ('coefficient dip and first repeat', row['m']))
    print(json.dumps({'exact_prefixes': checked, 'fixed_witnesses': witnesses, 'I16_survivors_at55_next_bit': selected}, indent=2))

def arrays(j, offset=1):
    m = np.arange(2 ** j, dtype=np.int64)
    x = m.copy()
    odd = np.zeros_like(x)
    for _ in range(j):
        bit = x & 1
        odd += bit
        x = np.where(bit, (3 * x + offset) // 2, x // 2)
    return (m, x, odd)

def phase_tests():
    s = 0.25
    a, b = (1.5 ** s, 0.5 ** s)
    kap = (a + b) / 2
    out = []
    for j in (8, 10, 12, 14, 16, 18):
        m, x, odd = arrays(j)
        q = 2 ** j
        weights = np.exp(s * (odd * math.log(3) - j * math.log(2)))
        normal = weights.sum()
        need(abs(normal / (q * kap ** j) - 1) < 1e-12, 'complete main term')
        phase = np.dot(weights, np.exp(2j * np.pi * x / q)) / normal
        source_phase = np.dot(weights, np.exp(2j * np.pi * m / q)) / normal
        scaled_phase = np.dot(weights, np.exp(2j * np.pi * x / np.power(3.0, odd))) / normal
        row = {'j': j, 'raw_first_phase_real': float(phase.real), 'raw_first_phase_imag': float(phase.imag), 'raw_first_phase_abs': float(abs(phase)), 'scaled_first_phase_abs': float(abs(scaled_phase)), 'source_first_phase_abs': float(abs(source_phase)), 'scaled_minus_source_abs': float(abs(scaled_phase - source_phase))}
        if j <= 14:
            p = np.bincount(x % q, weights=weights, minlength=q) / normal
            P = np.fft.fft(p)
            _, _, second_odd = arrays(j)
            f = np.exp(s * (second_odd * math.log(3) - j * math.log(2)))
            F = np.fft.fft(f)
            covariance = np.conj(P[1:]) * F[1:] / (q * kap ** j)
            R = float(np.dot(p, f) / kap ** j)
            need(abs(covariance.sum().real - (R - 1)) < 1e-12, 'signed stage covariance')
            row.update({'R_j_2j': R, 'signed_covariance': float(covariance.sum().real), 'absolute_covariance': float(np.abs(covariance).sum()), 'max_nonzero_phase': float(np.abs(P[1:]).max()), 'scaled_L1_distance_from_uniform': float(np.abs(p - 1 / q).sum())})
        out.append(row)
    print(json.dumps({'phase_diagnostics': out}, indent=2))

def run():
    exact_tests()
    phase_tests()
