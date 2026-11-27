'Exact repair of the context-spacing numerical claims; no new cycle census.'

from tools import Checker
if 'CHECKER' not in globals():
    CHECKER = Checker(quiet=True)

def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)

from fractions import Fraction as F
import json
from pathlib import Path

def logs(x, n=700):
    z = F(x - 1, x + 1)
    lo = 2 * sum((z ** (2 * j + 1) / F(2 * j + 1) for j in range(n)), F(0))
    return (lo, lo + 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z)))
l2, h2 = logs(2)
l3, h3 = logs(3)
l15, h15 = (l3 - h2, h3 - l2)

def counts(kind, n=800):
    f = [1]
    for r in range(1, n + 1):
        total = 0
        letters = (13, 14) if kind != 'all' else range(11, max(12, r + 1))
        for t in letters:
            if kind != 'oldbin' and t + 5 >= r:
                total += 1
                break
            total += 1 if t + 8 >= r else f[r - t - 8]
        f.append(total)
    return f

def reciprocal_bound(f, floor):
    result = F(f[1], 8 * floor - 1)
    for r in range(2, len(f)):
        result += F(f[r] - f[r - 1], 8 * max(floor, 2 ** (r - 1) + 1) - 1)
    lam = F(6, 5)
    require(lam ** (-19) / (1 - 1 / lam) < 1, '_certificates.py: exact obligation 37')
    require(all((f[r] <= 16 * lam ** r for r in range(len(f)))), '_certificates.py: exact obligation 38')
    require(16 * lam / (lam - 1) >= 4, '_certificates.py: exact obligation 42')
    r = len(f)
    tail = 4 * (lam / 2) ** r / (1 - lam / 2)
    return (result, result + tail)

def first_length(klo, khi):
    alo, ahi = (8 * l2 / h15, 8 * h2 / l15)
    xl, xh = (alo, ahi)
    p0, q0, p1, q1 = (0, 1, 1, 0)
    previous = None
    for depth in range(500):
        a = xl.numerator // xl.denominator
        require(a == xh.numerator // xh.denominator, '_certificates.py: exact obligation 56')
        for j in range(1, a + 1):
            p, q = (j * p1 + p0, j * q1 + q0)
            gl, gh = (8 * q * l2 - p * h15, 8 * q * h2 - p * l15)
            if gh <= 0:
                continue
            require(gl > 0, '_certificates.py: exact obligation 62')
            if gh < klo:
                return {'m': q, 'T': p, 'gap': float(gh), 'previous_lower': previous}
            require(gl > khi, '_certificates.py: exact obligation 65')
            previous = [q, p, float(gl)]
        p0, q0, p1, q1 = (p1, q1, a * p1 + p0, a * q1 + q0)
        xl, xh = (1 / (xh - a), 1 / (xl - a))
    raise RuntimeError('insufficient CF range')

def valley(f, h, umin=16874602496):
    up = 14 * h3 - 22 * l2 + F(1, 8 * umin - 1)
    down = 21 * h2 - 13 * l3
    for r in range(h, h + 200):
        a = (r - h) * l2 / up
        b = (r - h) * l2 / down
        need = 1 + a.numerator // a.denominator + b.numerator // b.denominator
        if need > f[r]:
            return [r, need, f[r]]
    return None
out = {}
for kind in ['all', 'oldbin', 'bin']:
    f = counts(kind)
    if kind == 'all':
        floor = 16874602496
    else:
        h = next((h for h in range(1, 500) if valley(f, h) is None))
        floor = 2 ** (h - 1) + 1
        out[kind + '_valley'] = {'h': h, 'excluded_previous': valley(f, h - 1), 'floor': floor}
    kl, kh = reciprocal_bound(f, floor)
    out[kind] = {'Klo': float(kl), 'Khi': float(kh), 'first': first_length(kl, kh)}
out['old_binary_wrong_floor'] = float(reciprocal_bound(counts('oldbin'), 2 ** 137)[1])
out['giant_closure_parameters'] = first_length(F(1, 2 ** 515), F(1, 2 ** 515))
gm = out['giant_closure_parameters']['m']
gt = out['giant_closure_parameters']['T']
require(8 * gm * l2 - gt * h15 > F(1, 2 ** 600), '_certificates.py: exact obligation 100')
require(gt - 12 * (gm - 1) > 600, '_certificates.py: exact obligation 101')
aa = F(3 ** 12, 2 ** 20)
require(aa < F(5, 8) and aa * aa < F(1, 2), '_certificates.py: exact obligation 103')
out['cell_spacing_controls'] = []
for d, delta, us, es in [(5, 2, [4, 6, 9], [1, 1, 3]), (13, 3, [16, 24, 36, 54, 81], [1, 1, 1, 1, 4]), (47, 3, [8, 12, 18, 27], [1, 1, 1, 4])]:
    M = 2 ** delta - 1
    for i, (u, e) in enumerate(zip(us, es)):
        require(3 * u + d * ((2 ** (e - 1) - 1) // M) == 2 ** e * us[(i + 1) % len(us)], '_certificates.py: exact obligation 114')
    for i in range(len(us)):
        for j in range(i + 1, len(us)):
            bits = 0
            for k in range(len(us)):
                e, f = (es[(i + k) % len(us)], es[(j + k) % len(us)])
                if e != f:
                    break
                bits += e
            require((us[i] - us[j]) % 2 ** bits == 0, '_certificates.py: exact obligation 123')
            require(abs(us[i] - us[j]) >= 2 ** bits, '_certificates.py: exact obligation 124')
    out['cell_spacing_controls'].append({'d': d, 'phases': us, 'status': 'pass'})
asset = Path('wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/assets/consumer_first_repeats.json')
records = json.loads(asset.read_text())
out['six_residuals'] = []
for row in records[0]['returns']:
    if tuple(row['signature']) not in [(3, 215), (2, 40), (2, 60)]:
        continue
    r, b = (row['residue'], row['bits'])
    paths = []
    for w in row['word']:
        a, c = (F(1), F(r))
        vals = [(a, c)]
        for e in w:
            a, c = (3 * a / 2 ** e, (3 * c + 5 * ((2 ** (e - 1) - 1) // 7)) / 2 ** e)
            vals.append((a, c))
        paths.append(vals)
    old = row['oldstep']
    new = row['step']
    starts = [(F(2 ** b), F(r)), (F(8 ** 6 * 2 ** b), F(8 ** 6 * r - 66280))]
    states = []
    for start, w in zip(starts, row['word']):
        a, c = start
        vals = [(a, c)]
        for e in w:
            a, c = (3 * a / 2 ** e, (3 * c + 5 * ((2 ** (e - 1) - 1) // 7)) / 2 ** e)
            vals.append((a, c))
        states.append(vals)
    phase = min((p[old] for p in states), key=lambda ac: ac[0])
    phase_next = min((p[new] for p in states), key=lambda ac: ac[0])
    slope = F(row['slope'])
    const = F(row['const'])
    require(phase_next == (slope * phase[0], slope * phase[1] + const), '_certificates.py: exact obligation 157')
    out['six_residuals'].append({'signature': row['signature'], 'r': r, 'bits': b, 'oldstep': old, 'step': new, 'slope': str(slope), 'const': str(const), 'phase': list(map(str, phase)), 'phase_next': list(map(str, phase_next)), 'start_below_modulus': r < 2 ** b, 'repeat_difference_mod_input_modulus': str((phase[1] - phase_next[1]) % 2 ** b)})
out['two_sided_barrier_union_bound'] = str(F(130160, 2 ** 24))
require(F(130160, 2 ** 24) < F(1, 128), '_certificates.py: exact obligation 164')
