"""Complete vector beat carriers for four actual near-return rows.

S={0,1,M,M+1}, 3^k/2^M=1+delta, 0<delta<=1/20000.
Four exact cross-correlations cover all four actual clock sectors. No
independent affine offsets or unspecified Haar comparison are assumed.
"""
from .checks import need
from fractions import Fraction as F
from pathlib import Path
from .local_carry import CODES, RADIX, need, sweep
GRID = 6 * RADIX

def code_vector(multipliers):
    out = []
    for j in range(GRID):
        code = 0
        for m in multipliers:
            code ^= CODES[m * j // 6 % RADIX]
        out.append(code)
    return out

def cross_counts(left, right):
    n = len(left)
    lm = [0] * 64
    rm = [0] * 64
    for j, (a, b) in enumerate(zip(left, right)):
        lm[a] |= 1 << j
        rm[b] |= 1 << j
    doubled = [b | b << n for b in rm]
    out = [sum(((a & b >> k).bit_count() for a, b in zip(lm, doubled))) for k in range(n)]
    need(sum(out) == sum((a.bit_count() * b.bit_count() for a, b in zip(lm, rm))), 'complete cross-correlation mass')
    for k in (0, 1, 17, 729, n // 2, n - 1):
        need(out[k] == sum((left[j] == right[(j + k) % n] for j in range(n))), 'independent direct cross-correlation')
    return out

def maximum(values, width):
    n = len(values)
    w = n * width

    def at(x):
        x %= n
        j = x.numerator // x.denominator
        return values[j] + (x - j) * (values[(j + 1) % n] - values[j])

    def slope(x):
        x %= n
        j = x.numerator // x.denominator
        return values[(j + 1) % n] - values[j]

    def primitive(x):
        j = x.numerator // x.denominator
        out = sum((F(values[i % n] + values[(i + 1) % n], 2) for i in range(j)), F(0))
        t = x - j
        return out + values[j % n] * t + F(slope(F(j)), 2) * t * t
    initial = current = primitive(w)
    best, where = (current, F(0))
    last = F(0)
    for end in sorted({F(i) for i in range(n + 1)} | {(F(i) - w) % n for i in range(n)}):
        if end == last:
            continue
        der = at(last + w) - at(last)
        sec = slope(last + w) - slope(last)
        length = end - last
        if sec < 0 and 0 < -der / sec < length:
            t = -der / sec
            candidate = current + der * t + sec * t * t / 2
            if candidate > best:
                best, where = (candidate, last + t)
        current += der * length + sec * length * length / 2
        if current > best:
            best, where = (current, end)
        last = end
    need(last == n and current == initial, 'moving integral closure')
    need(primitive(where + w) - primitive(where) == best, 'independent endpoint integral')
    return (best / (n * w), where / n)

def run():
    patterns = {key: code_vector(vals) for key, vals in {'23': (2, 3), '21': (2, 1), '63': (6, 3)}.items()}
    specs = [('23', '23', F(1, 27), 2), ('23', '21', F(1, 27), 2), ('21', '21', F(1, 27), 2), ('63', '23', F(1, 81), 6)]
    rows = []
    for left, right, width, time_scale in specs:
        a, b = (patterns[left], patterns[right])
        J = sum((b[j] != b[(j - 1) % GRID] for j in range(GRID)))
        counts = cross_counts(a, b)
        need(max((abs(counts[(j + 1) % GRID] - counts[j]) for j in range(GRID))) <= J, 'cross-correlation Lipschitz bound')
        mass, arg = maximum(counts, width)
        coefficient = F(3 * J, 2) + 81
        bound = mass + coefficient / F(20000)
        need(bound < F(1, 3), 'uniform four-row actual-clock carrier failed')
        rows.append({'left': left, 'right': right, 'base_width': str(width), 'time_scale': time_scale, 'jumps': J, 'correlation_max': str(mass), 'maximizer': str(arg), 'error_coefficient': str(coefficient), 'uniform_bound': str(bound), 'bound_diagnostic': float(bound), 'cross_counts': counts})
    worst = max((F(row['uniform_bound']) for row in rows))
    strong = max((F(row['correlation_max']) + F(row['error_coefficient']) / 100000 for row in rows))
    need(strong < F(1, 4), 'stronger small-delta bound')
    need(worst + F(1, 10) < F(2, 5), 'uniform phase consumer at H>=40U')
    fixtures = []
    for M, k in ((1054, 665), (50508, 31867)):
        delta = F(3 ** k, 2 ** M) - 1
        need(0 < delta < F(1, 20000), 'actual near-return fixture')
        v = 1 / (81 * delta)
        U = 6 * ((v.numerator + v.denominator - 1) // v.denominator)
        H, h = (1, 0)
        while H < 40 * U:
            H *= 3
            h += 1
        phase = worst + F(4 * U, H)
        need(phase < F(2, 5), 'fully charged phase test')
        record = {'M': M, 'span': M + 1, 'k': k, 'delta_diagnostic': float(delta), 'U': U, 'H': H, 'h': h, 'phase_bound': str(phase), 'phase_diagnostic': float(phase)}
        if M == 1054:
            support = [0, 1, M, M + 1]
            exps = [(0, 1, k, k + 1), (0, 1, k, k), (0, 0, k, k), (0, 0, k - 1, k)]
            direct = []
            for row, ee in zip(rows, exps):
                paid = F(row['correlation_max']) + F(row['error_coefficient']) * delta
                for start in (0, 2 ** M):
                    val, stats = sweep(support, ee, start, U)
                    need(val <= paid, 'actual four-row carry test exceeds paid comparison')
                    direct.append({'exponents': ee, 'start': '0' if start == 0 else '2^1054', 'mean': str(val), 'mean_diagnostic': float(val), 'paid_bound': str(paid), **stats})
            record['direct_tests'] = direct
        fixtures.append(record)
    result = {'rows': rows, 'uniform_delta_max': '1/20000', 'uniform_U': '6 ceil(1/(81 delta))', 'uniform_bound': str(worst), 'strong_delta_max': '1/100000', 'strong_bound': str(strong), 'uniform_phase_price': 'H>=40U', 'fixtures': fixtures, 'scope': 'Every offset and all four actual sectors of S={0,1,M,M+1}; no all-support theorem.'}
    return result
