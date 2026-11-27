"""Exact-function radial diagnostics on stated finite periods and fixed sources."""
from .checks import need
import cmath
import json
import math
S = 0.25
A = 1.5 ** S
B = 0.5 ** S
KAPPA = (A + B) / 2

def odd_counts(depth, sign=1):
    out = []
    for source in range(2 ** depth):
        state = source
        count = 0
        for _ in range(depth):
            if state & 1:
                state = (3 * state + sign) // 2
                count += 1
            else:
                state //= 2
        out.append(count)
    return out

def generator(counts, depth, z):
    numerator = 0j
    for count in reversed(counts):
        numerator = numerator * z + 3 ** (S * count) * B ** depth
    return numerator / (1 - z ** len(counts))

def residue_two(counts, depth, r):
    period = len(counts)
    numerator = 0.0
    for source, count in enumerate(counts):
        lift = (2 - source) * pow(period, -1, 3) % 3
        numerator += 3 ** (S * count) * B ** depth * r ** (source + lift * period)
    return numerator / (1 - r ** (3 * period))

def run():
    radii = [0.2, 0.5, 0.8, 0.9, 0.95, 0.99, 0.999]
    omega = cmath.exp(2j * math.pi / 3)
    previous = odd_counts(0)
    failures = []
    rows = []
    max_error = 0.0
    for depth in range(13):
        counts = odd_counts(depth)
        for r in radii:
            value = generator(counts, depth, r).real
            selected = residue_two(counts, depth, r)
            fair_selected = r * r / (1 + r + r * r) * value
            if selected > fair_selected * (1 + 1e-10):
                failures.append({'depth': depth, 'r': r, 'relative_mod3_excess': selected / fair_selected - 1})
            rows.append({'depth': depth, 'r': r, 'Abel_ratio': (1 - r) * value / KAPPA ** depth, 'selected_over_fair': selected / fair_selected})
            if depth:
                z = complex(r, 0.03)
                lhs = generator(counts, depth, z ** 3)
                rhs = B * generator(previous, depth - 1, z ** 6)
                rhs += A / (3 * z) * sum((omega ** k * generator(previous, depth - 1, omega ** k * z * z) for k in range(3)))
                max_error = max(max_error, abs(lhs - rhs))
                need(abs(lhs - rhs) < 1e-10, 'exact or declared numerical check: abs(lhs - rhs) < 1e-10')
        previous = counts
    ordered_rows = sorted(rows, key=lambda row: row['Abel_ratio'], reverse=True)
    print(json.dumps({'operator_max_float_error': max_error, 'first_mod3_failures': failures[:12], 'largest_Abel_ratios': ordered_rows[:12], 'r_half': [row for row in rows if row['r'] == 0.5]}, indent=2))
    source_cut = 4096
    states = list(range(source_cut))
    counts = [0] * source_cut
    radii_long = [0.05, 0.2, 0.5, 0.8, 0.9, 0.95, 0.98]
    powers = {r: ([r ** m for m in range(source_cut)], [r ** (2 * m / 3) for m in range(source_cut)]) for r in radii_long}
    extrema = {'max_K': (-math.inf, None), 'max_E': (-math.inf, None), 'max_E_alpha': (-math.inf, None), 'max_positive_fair_excess': (-math.inf, None)}
    long_rows = []
    for depth in range(193):
        coefficients = [3 ** (S * count) * B ** depth for count in counts]
        for r in radii_long:
            rp, sp = powers[r]
            q = r ** (2 / 3)
            g_r = math.fsum((w * p for w, p in zip(coefficients, rp)))
            g_q = math.fsum((w * p for w, p in zip(coefficients, sp)))
            selected = math.fsum((coefficients[m] * sp[m] for m in range(2, source_cut, 3)))
            delta = selected - q * q / (1 + q + q * q) * g_q
            error = A * (1 - r) * r ** (-1 / 3) * delta
            error_alpha = (1 - r) ** S * error
            positive_reference = q / (1 + q + q * q) * (g_q - B ** depth)
            positive_excess = selected - positive_reference
            k_value = (1 - r) * g_r
            for key, value in (('max_K', k_value), ('max_E', error), ('max_E_alpha', error_alpha), ('max_positive_fair_excess', positive_excess)):
                if value > extrema[key][0]:
                    extrema[key] = (value, {'depth': depth, 'r': r})
            if depth in (22, 55, 96, 192) and r in (0.5, 0.9, 0.98):
                long_rows.append({'depth': depth, 'r': r, 'K': k_value, 'E': error, 'E_alpha': error_alpha, 'tail_G_q_bound': A ** depth * q ** source_cut / (1 - q)})
        for m, state in enumerate(states):
            if state & 1:
                states[m] = (3 * state + 1) // 2
                counts[m] += 1
            else:
                states[m] //= 2
    print(json.dumps({'fixed_source_cut': source_cut, 'long_test_extrema': extrema, 'long_rows': long_rows}, indent=2))
