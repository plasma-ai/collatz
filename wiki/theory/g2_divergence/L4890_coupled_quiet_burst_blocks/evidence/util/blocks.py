"""Replay the strengthened formal witness and check its exact limitations.

Run through the evidence entry point. This is author evidence, not an
independent review. No finite trajectory is called divergent or H1.
"""

from fractions import Fraction as F
from math import comb, cos, gcd, log2, pi
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
stages = json.loads((HERE.parent / 'assets/accepted_blocks.json').read_text())['stages']
K, W = (3, 12)
if not [r['ell'] for r in stages] == list(range(6, 30)):
    raise AssertionError("failed: [r['ell'] for r in stages] == list(range(6, 30))")


def T(x, m=3, sign=1):
    return (m * x + sign) // 2 if x & 1 else x // 2


def step(a, c, e):
    f = e ^ c & 1
    aa = a + f - e
    k = f + min(a, 0) - min(aa, 0)
    num = 3**k * c + 3 ** max(-aa, 0) * (1 - f) - 3 ** max(aa, 0) * (1 - e)
    if not num % 2 == 0:
        raise AssertionError('failed: num % 2 == 0')
    return (aa, num // 2, f)


def residue(word):
    A, B = (1, 0)
    for t, e in enumerate(word):
        if e:
            A *= 3
            B = 3 * B + 2**t
    return -B * pow(A, -1, 2 ** len(word)) % 2 ** len(word)


def envelope(values):
    ds, D = ([0] * len(values), 3)
    for t in range(len(values) - 1, -1, -1):
        z = values[t] + 1
        d = (z & -z).bit_length() - 1
        D = max(3 * d, D - 2)
        ds[t] = D
    return ds


def orbit(x):
    values, seen = ([], set())
    while x != 1:
        if not (x > 0 and x not in seen and (len(values) < 200000)):
            raise AssertionError(
                'failed: x > 0 and x not in seen and (len(values) < 200000)'
            )
        seen.add(x)
        values.append(x)
        x = T(x)
    return values + [1, 2]


E, Xbits, boundaries = ([], [], [])
a, c = (1, 0)
previous_h, previous_t = (None, None)
lift_rows, forced = ([], [])
for row in stages:
    if not (a, c) == (row['a_start'], row['c_start']):
        raise AssertionError("failed: (a, c) == (row['a_start'], row['c_start'])")
    es, fs = (list(map(int, row['e'])), list(map(int, row['f'])))
    boundaries.append(len(E))
    if not len(es) == len(fs) == row['p'] + row['ell']:
        raise AssertionError("failed: len(es) == len(fs) == row['p'] + row['ell']")
    if not (fs[0] == 0 and es[-row['ell'] :] == [1] * row['ell']):
        raise AssertionError(
            "failed: fs[0] == 0 and es[-row['ell']:] == [1] * row['ell']"
        )
    if not row['p'] <= 5 * row['ell'] // 4:
        raise AssertionError("failed: row['p'] <= 5 * row['ell'] // 4")
    run, start, score = (0, 0, 0)
    c0 = c
    for t, (e, f) in enumerate(zip(es, fs)):
        if t == row['p']:
            if not a == K:
                raise AssertionError('failed: a == K')
        if abs(a) == K and c & 1:
            forced.append((len(E) + t, a, c, e, f))
        aa, cc, ff = step(a, c, e)
        if not (ff == f and abs(aa) <= K and (cc < 0)):
            raise AssertionError('failed: ff == f and abs(aa) <= K and (cc < 0)')
        a, c = (aa, cc)
        if f:
            if run == 0:
                start = t
            run += 1
            score = max(score, 3 * run - 2 * start)
        else:
            run = 0
    if not (score <= W and score == row['quiet_score']):
        raise AssertionError("failed: score <= W and score == row['quiet_score']")
    if not (a, c) == (row['a_end'], row['c_end']):
        raise AssertionError("failed: (a, c) == (row['a_end'], row['c_end'])")
    if not abs(c) >= max(1, abs(c0)) * 2 ** (row['ell'] // 10):
        raise AssertionError(
            "failed: abs(c) >= max(1, abs(c0)) * 2 ** (row['ell'] // 10)"
        )
    if not not (a == -K and c & 1):
        raise AssertionError('failed: not (a == -K and c & 1)')
    E += es
    Xbits += fs
    h = residue(E)
    lift = None if previous_h is None else (h - previous_h) // 2**previous_t
    if lift is not None:
        if not (h >= previous_h and h - previous_h == lift * 2**previous_t):
            raise AssertionError(
                'failed: h >= previous_h and h - previous_h == lift * 2 ** previous_t'
            )
    lift_rows.append(
        {'ell': row['ell'], 'h_bits': h.bit_length(), 'new_original_lift': lift}
    )
    previous_h, previous_t = (h, len(E))
padding = 6
while True:
    input_word = [1] + [1] * padding + Xbits
    A, good = (1, True)
    for t, bit in enumerate(input_word, 1):
        A *= 3 if bit else 1
        good = good and A >= 2**t
    if good:
        break
    padding += 1
word = [1] * padding + E
h0 = residue(word)
modulus = 2 ** len(word)
k = next((k for k in range(3) if (2 * (h0 + modulus * k) + 1) % 3 == 1))
h, n = (h0 + modulus * k, 2 * (h0 + modulus * k) + 1)
x, y, a, c = (T(n), h, 1, 0)
pair_rows = []
for t, e in enumerate(word):
    if not (y & 1 == e and x >= n):
        raise AssertionError('failed: y & 1 == e and x >= n')
    expected_f = 1 if t < padding else Xbits[t - padding]
    if not x & 1 == expected_f:
        raise AssertionError('failed: x & 1 == expected_f')
    actual_c = 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)
    if not actual_c == c:
        raise AssertionError('failed: actual_c == c')
    if a == K and c & 1 and (e == 1) and (expected_f == 0):
        pair_rows.append({'t': t, 'a': a, 'c': c, 'x': x, 'y': y})
    a, c, f = step(a, c, e)
    x, y = (T(x), T(y))
if not x >= n:
    raise AssertionError('failed: x >= n')
nx, hy = (orbit(n), orbit(h))
DX, DY = (envelope(nx), envelope(hy))
bits = ''.join((str(x & 1) for x in nx))
guard_hits, paid_hits = ([], [])
for u in range(len(word) + 1):
    x = nx[u]
    if bits[u : u + 12] == '111110111000':
        v = u + 12
        while bits[v : v + 1] == '1':
            v += 1
        if v > u + 12 and bits[v : v + 2] == '00':
            if not (6561 * x + 2817) % 8192 == 0:
                raise AssertionError('failed: (6561 * x + 2817) % 8192 == 0')
            m = (6561 * x + 2817) // 8192
            hit = {'u': u, 'guard': 'L4858', 'paid': 0 < m < n}
            guard_hits.append(hit)
            if hit['paid']:
                paid_hits.append(hit)
    if x >= 26379591 and (x - 26379591) % 1377495072 == 0:
        m = 20562591 + 1073741824 * ((x - 26379591) // 1377495072)
        hit = {'u': u, 'guard': 'L4883', 'paid': 0 < m < n}
        guard_hits.append(hit)
        if hit['paid']:
            paid_hits.append(hit)
quiet_rows = [
    {
        'ell': row['ell'],
        'q': q + padding,
        'full_D_X': DX[q + padding + 1],
        'full_D_Y': DY[q + padding],
    }
    for q, row in zip(boundaries, stages)
]
if not all((row['full_D_X'] <= W for row in quiet_rows)):
    raise AssertionError("failed: all((row['full_D_X'] <= W for row in quiet_rows))")
if not (pair_rows and (not guard_hits)):
    raise AssertionError('failed: pair_rows and (not guard_hits)')
if not (n % 4 == 3 and n % 3 == 1):
    raise AssertionError('failed: n % 4 == 3 and n % 3 == 1')
if not ''.join(map(str, input_word[:12])) != '111110111000':
    raise AssertionError("failed: ''.join(map(str, input_word[:12])) != '111110111000'")
entropy = []
for band in (2, 3):
    m = 2 * band + 1
    for ell in (256, 512, 1024):
        v = [0] * m
        v[-1] = 1
        total = 0
        for p in range(ell + 1):
            total += v[-1] * 2 ** (ell - p)
            v = [
                2 * v[j] + (v[j - 1] if j else 0) + (v[j + 1] if j + 1 < m else 0)
                for j in range(m)
            ]
        G = sum((comb(ell, j) for j in range(2 * band + 1)))
        num, den = (total * G, 2 ** (2 * ell))
        entropy.append(
            {
                'K': band,
                'ell': ell,
                'mean_bound_lt_one': num < den,
                'log2_mean_bound': log2(num) - 2 * ell,
            }
        )
    if not entropy[-1]['mean_bound_lt_one']:
        raise AssertionError("failed: entropy[-1]['mean_bound_lt_one']")
state = (1, 0)
for e in (0, 1):
    a, c, _ = step(*state, e)
    state = (a, c)
if not state == (0, 0):
    raise AssertionError('failed: state == (0, 0)')
for e in (0, 1):
    if not step(0, 0, e) == (0, 0, e):
        raise AssertionError('failed: step(0, 0, e) == (0, 0, e)')
if not [T(x, sign=-1) for x in (5, 7, 10)] == [7, 10, 5]:
    raise AssertionError('failed: [T(x, sign=-1) for x in (5, 7, 10)] == [7, 10, 5]')
plus_inverse, minus_inverse = (F(5), F(5))
for _ in range(5):
    plus_inverse = (2 * plus_inverse - 1) / 3
    minus_inverse = (2 * minus_inverse + 1) / 3
if not (plus_inverse == F(-17, 81) and minus_inverse == F(371, 243)):
    raise AssertionError(
        'failed: plus_inverse == F(-17, 81) and minus_inverse == F(371, 243)'
    )
h5 = 3
x5 = T(2 * h5 + 1, m=5)
if not 3 * x5 + 1 - 5 * (3 * h5 + 1) == 5:
    raise AssertionError('failed: 3 * x5 + 1 - 5 * (3 * h5 + 1) == 5')


def prefix(x, length):
    odd, B = (0, 0)
    for t in range(length):
        if x & 1:
            odd += 1
            B = 3 * B + 2**t
        x = T(x)
    return (odd, B, x)


def primitive_price(h, t, L):
    odd, B, y = prefix(h, t)
    r, C, _ = prefix(y, L)
    D = 2**L - 3**r
    A, BB = (D * 3**odd, D * B - 2**t * C)
    g = gcd(A, BB)
    A, BB = (A // g, BB // g)
    return {'t': t, 'L': L, 'A': A, 'B': BB, 'M': A * h + BB}


def v2(x):
    if not x != 0:
        raise AssertionError('failed: x != 0')
    return (abs(x) & -abs(x)).bit_length() - 1


residuals = []
for original, windows in [(27, ((0, 7), (1, 4))), (17023, ((0, 7), (1, 6)))]:
    hsmall = (original - 1) // 2
    one, two = [primitive_price(hsmall, *w) for w in windows]
    g = gcd(one['A'], two['A'])
    R = two['A'] // g * one['B'] - one['A'] // g * two['B']
    if not v2(one['M']) == v2(two['M']) < v2(R):
        raise AssertionError("failed: v2(one['M']) == v2(two['M']) < v2(R)")
    residuals.append(
        {
            'n': original,
            'one': one,
            'two': two,
            'residual': R,
            'input_valuation': v2(one['M']),
            'residual_valuation': v2(R),
        }
    )
return_case = json.loads((HERE.parent / 'assets/return_residual.json').read_text())
rn, rh = (return_case['n'], (return_case['n'] - 1) // 2)
for key in ('first', 'second'):
    row = return_case[key]
    price = primitive_price(rh, row['t'], row['L'])
    if not all((price[k] == row[k] for k in price)):
        raise AssertionError('failed: all((price[k] == row[k] for k in price))')
    for t in (row['t'], row['t'] + row['L']):
        sx, _, x = prefix(rn, t + 1)
        sy, _, y = prefix(rh, t)
        aa = sx - sy
        cc = 3 ** max(-aa, 0) * (x + 1) - 3 ** max(aa, 0) * (y + 1)
        if not (aa, cc) == (row['a'], row['c']):
            raise AssertionError("failed: (aa, cc) == (row['a'], row['c'])")
one, two = (return_case['first'], return_case['second'])
g = gcd(one['A'], two['A'])
R = two['A'] // g * one['B'] - one['A'] // g * two['B']
if not R == return_case['residual']:
    raise AssertionError("failed: R == return_case['residual']")
if not (v2(one['M']) == v2(two['M']) == 73 and v2(R) == 74):
    raise AssertionError("failed: v2(one['M']) == v2(two['M']) == 73 and v2(R) == 74")
out = {
    'stages': len(stages),
    'word_length': len(E),
    'padding': padding,
    'original_n': n,
    'half_source': h,
    'original_n_bits': n.bit_length(),
    'lift_rows': lift_rows,
    'positive_original_lifts': sum((r['new_original_lift'] > 0 for r in lift_rows[1:])),
    'all_steps_replayed': len(word),
    'forward_floor_through': len(word),
    'forced_upper_steering_events': len(pair_rows),
    'first_forced_upper': pair_rows[0],
    'known_guard_hits': guard_hits,
    'paid_known_guard_hits': paid_hits,
    'complete_original_steps_to_one': len(nx) - 2,
    'complete_half_source_steps_to_one': len(hy) - 2,
    'quiet_rows': quiet_rows,
    'max_full_D_X_at_cuts': max((r['full_D_X'] for r in quiet_rows)),
    'entropy': entropy,
    'equal_valuation_residual_counterexamples': residuals,
    'return_window_residual_valuations': [73, 73, 74],
    'ratio_floors': {str(b): 1 / log2(1 + cos(pi / (2 * b + 2))) for b in (2, 3)},
    'controls': {
        'signed_cycle': True,
        'positive_odd_inverse': str(plus_inverse),
        'negative_odd_inverse': str(minus_inverse),
        'quinary_initial_carry': 5,
    },
}
print(
    json.dumps(
        {
            k: v
            for k, v in out.items()
            if k
            not in (
                'original_n',
                'half_source',
                'lift_rows',
                'quiet_rows',
                'first_forced_upper',
                'entropy',
            )
        },
        indent=2,
    )
)
