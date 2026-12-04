"""Paid fast-phase/slow-beat comparison for a near-return actual pair.

For an integer U and alpha=1+delta, the actual two-row moving average
differs from a length-|delta| U average of the complete six-code circular
autocorrelation by at most (3/2)(729-1)|delta|. This is uniform in the
starting offset. The remaining correlation maximum is integrated exactly.
"""
from .checks import need
from fractions import Fraction as F
from pathlib import Path
from .local_carry import CODES, RADIX, need, sweep

def correlation_maximum(width, multiplier=1):
    n = multiplier * RADIX
    need(0 < width < 1, 'correlation width')
    values = [sum((CODES[j % RADIX] == CODES[(j + k) // multiplier % RADIX] for j in range(n))) for k in range(n)]
    if multiplier == 1:
        need(values[0] == n and values[1] == 1, 'correlation endpoints')
    need(max((abs(values[(k + 1) % n] - values[k]) for k in range(n))) <= RADIX - 1, 'correlation Lipschitz constant')
    need(sum(values) == multiplier ** 2 * 5 ** 6, 'complete correlation period mass')
    w = n * width

    def value(x):
        x %= n
        k = x.numerator // x.denominator
        t = x - k
        return values[k] + t * (values[(k + 1) % n] - values[k])

    def slope(x):
        x %= n
        k = x.numerator // x.denominator
        return values[(k + 1) % n] - values[k]

    def primitive(x):
        total = F(0)
        full = x.numerator // x.denominator
        for j in range(full):
            total += F(values[j % n] + values[(j + 1) % n], 2)
        t = x - full
        total += values[full % n] * t + F(slope(F(full)), 2) * t * t
        return total
    initial = current = primitive(w)
    best, arg = (current, F(0))
    last = F(0)
    events = sorted({F(k) for k in range(n + 1)} | {(F(k) - w) % n for k in range(n)})
    for end in events:
        if end == last:
            continue
        derivative = value(last + w) - value(last)
        second = slope(last + w) - slope(last)
        length = end - last
        if second < 0:
            critical = -derivative / second
            if 0 < critical < length:
                candidate = current + derivative * critical + second * critical * critical / 2
                if candidate > best:
                    best, arg = (candidate, last + critical)
        current += derivative * length + second * length * length / 2
        if current > best:
            best, arg = (current, end)
        last = end
    need(last == n and current == initial, 'periodic moving integral did not close')
    check = primitive(arg + w) - primitive(arg)
    need(check == best, 'maximizer endpoint integration')
    return (best / (n * w), arg / n, values)

def run():
    M, a, U = (1054, 665, 1055)
    delta = F(3 ** a, 2 ** M) - 1
    carrier, location, counts = correlation_maximum(delta * U)
    error = F(3 * (RADIX - 1), 2) * delta
    bound = carrier + error
    need(bound < F(1, 3), 'paid all-offset pair comparison did not close')
    need(sum(counts) == 5 ** 6, 'complete correlation period mass')
    direct = []
    for start in (0, 2 ** 1053):
        val, stats = sweep([0, M], [0, a], start, U)
        need(val <= bound, 'actual test exceeds comparison')
        direct.append({'start': '0' if start == 0 else '2^1053', 'mean': str(val)})
    out = {'M': M, 'support': [0, M], 'exponents': [0, a], 'U': U, 'delta': str(delta), 'carrier_width': str(delta * U), 'correlation_maximum': str(carrier), 'attaining_phase': str(location), 'comparison_error': str(error), 'uniform_bound': str(bound), 'bounds_diagnostic': [float(carrier), float(error), float(bound)], 'exact_below_one_third': True, 'correlation_counts': counts, 'actual_checks': direct, 'scope': 'Every offset of this near-return pair in its first actual sector; not all supports.'}
    base = []
    for multiplier, width in ((1, F(1, 27)), (3, F(1, 81))):
        maximum, arg, cc = correlation_maximum(width, multiplier)
        base.append({'multiplier': multiplier, 'width': str(width), 'maximum': str(maximum), 'location': str(arg), 'counts': cc})
    constant = max((F(row['maximum']) for row in base))
    uniform = constant + F(1173, 10000)
    need(uniform < F(1, 3), 'uniform near-return comparison failed')
    inv = 1 / (81 * delta)
    paid_U = 3 * ((inv.numerator + inv.denominator - 1) // inv.denominator)
    sector_rows = []
    for exponent, multiplier, fast_width in ((a, 1, paid_U), (a - 1, 3, paid_U // 3)):
        maximum, arg, cc = correlation_maximum(delta * fast_width, multiplier)
        paid = maximum + error
        need(paid < F(1, 3), 'actual sector bound')
        vals = []
        for start in (0, 2 ** 1053):
            val, stats = sweep([0, M], [0, exponent], start, paid_U)
            need(val <= paid, 'paid sector comparison fails direct check')
            vals.append(str(val))
        sector_rows.append({'exponent': exponent, 'fast_multiplier': multiplier, 'fast_width': fast_width, 'bound': str(paid), 'bound_diagnostic': float(paid), 'direct_means': vals})
    out['uniform_family'] = {'delta_max': '1/10000', 'U': '3 ceil(1/(81 delta))', 'base_correlations': base, 'base_maximum': str(constant), 'uniform_maximum': str(uniform), 'uniform_diagnostic': float(uniform), 'scope': 'Both pair clock sectors for 3^k/2^M=1+delta, 0<delta<=1/10000.'}
    out['both_actual_sectors'] = {'U': paid_U, 'rows': sector_rows}
    return out
