"""Exact support witnesses, finite covering lemma, native calibrations and controls."""
from util.require import require
from fractions import Fraction as F
from pathlib import Path
from random import Random
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def shortcut(n, m=3, c=1):
    return (m * n + c) // 2 if n & 1 else n // 2

def B(x, m=3, c=1):
    y = x
    H = x.bit_length() - 1
    A = C = t = 0
    word = []
    while y != 1 and A <= H:
        z = m * y + c
        a = (z & -z).bit_length() - 1
        C = m * C + c * (1 << A)
        A += a
        t += 1
        y = z >> a
        word.append(a)
        require((1 << A) * y == m ** t * x + C, 'support_checks.py:19 (1 << A) * y == m ** t * x + C')
    return (y, t, A, C, word)
h1 = []
for name in ('two_slack_40.json', 'two_slack_102.json'):
    d = json.loads((ASSETS / name).read_text())['witness']
    H, m, Z, r = (d['H'], d['m'], d['Z'], int(d['residue']))
    require(3 ** (H - Z) < 1 << H + 1 < 3 ** (H + 1 - Z), 'support_checks.py:27 3 ** (H - Z) < 1 << H + 1 < 3 ** (H + 1 - Z)')
    rows = []
    for q in range(8, 16):
        x = r + (q << m)
        require(x.bit_length() - 1 == H and H - m == 3, 'support_checks.py:31 x.bit_length() - 1 == H and H - m == 3')
        y = x
        bits = []
        for _ in range(m):
            bits.append(y & 1)
            y = shortcut(y)
        require(bits == d['prefix'] and bits.count(0) == Z - 2, "support_checks.py:34 bits == d['prefix'] and bits.count(0) == Z - 2")
        z, t, A, C, w = B(x)
        require(z == int(d['endpoints'][q - 8]) and z < x, "support_checks.py:36 z == int(d['endpoints'][q - 8]) and z < x")
        require(w == d['words'][q - 8], "support_checks.py:37 w == d['words'][q - 8]")
        rows.append({'q': q, 'x': str(x), 'B': str(z), 't': t, 'A': A, 'carry': str(C)})
    h1.append({'H': H, 'm': m, 'Z': Z, 'r': str(r), 'rows': rows})
g = []
for b in range(256):
    n = b
    u = 0
    for _ in range(4):
        u += n & 1
        n = shortcut(n)
    if n:
        A = 4 + (n & -n).bit_length() - 1
        g.append(F(3 ** u, 1 << A) if A < 8 else F(0))
    else:
        g.append(F(0))
require(pow(3, 64, 256) == 1, 'support_checks.py:51 pow(3, 64, 256) == 1')
minimum = F(1)
witness = None
for k in range(64):
    d = pow(3, k, 256)
    for b in range(256):
        best = max((g[(b + d * q) % 256] for q in range(8)))
        require(best >= F(27, 64), 'support_checks.py:57 best >= F(27, 64)')
        if best < minimum:
            minimum = best
            witness = (k, b)
require(minimum == F(27, 64), 'support_checks.py:59 minimum == F(27, 64)')
require(F(16, 3) * minimum == F(9, 4) > 1, 'support_checks.py:60 F(16, 3) * minimum == F(9, 4) > 1')
x = 275
y = x
ys = []
for _ in range(5):
    y = B(y)[0]
    ys.append(y)
require(ys == [395, 283, 911, 325, 53], 'support_checks.py:65 ys == [395, 283, 911, 325, 53]')
require(all((v >= x for v in ys[:4])) and ys[4] < x, 'support_checks.py:66 all((v >= x for v in ys[:4])) and ys[4] < x')
require(B(511)[0] >= 511, 'support_checks.py:67 B(511)[0] >= 511')
for a in range(257, 512, 2):
    y = a
    live = True
    for _ in range(4):
        y = B(y)[0]
        if y < a:
            live = False
            break
    if live:
        require((a, y) == (275, 325), 'support_checks.py:73 (a, y) == (275, 325)')
rng = Random(87449)

def count(lo, hi, r, M):
    a = (lo - r) / M
    b = (hi - r) / M
    return max(0, -(-b.numerator // b.denominator) - -(-a.numerator // a.denominator))
for _ in range(2000):
    M = 1 << rng.randrange(0, 20)
    r = rng.randrange(M)
    lo = F(rng.randrange(-10000, 10000), rng.randrange(1, 20))
    hi = lo + F(rng.randrange(1, 20000), rng.randrange(1, 20))
    N = count(lo, hi, r, M)
    N0 = count(lo, hi, r, 2 * M)
    N1 = count(lo, hi, r + M, 2 * M)
    v = (hi - lo) / M
    e = F(N) - v
    e0 = F(N0) - v / 2
    e1 = F(N1) - v / 2
    require(e0 + e1 == e and abs(e1 - e0) <= 1, 'support_checks.py:90 e0 + e1 == e and abs(e1 - e0) <= 1')
    require((e - (e1 - e0)) / 2 == e0 and (e + (e1 - e0)) / 2 == e1, 'support_checks.py:91 (e - (e1 - e0)) / 2 == e0 and (e + (e1 - e0)) / 2 == e1')
require(2 * 12 ** 2 < 17 ** 2, 'support_checks.py:95 2 * 12 ** 2 < 17 ** 2')
require(3 * 450 ** 2 < 782 ** 2, 'support_checks.py:97 3 * 450 ** 2 < 782 ** 2')
require(486 * ((1 << 44) + 1) < 490 * (1 << 44), 'support_checks.py:99 486 * ((1 << 44) + 1) < 490 * (1 << 44)')
require((1 << 70) * 7 ** 32 * 29 ** 2272 < 3 ** 32 * 30 ** 2272, 'support_checks.py:101 (1 << 70) * 7 ** 32 * 29 ** 2272 < 3 ** 32 * 30 ** 2272')
require(2 * 29 ** 32 < 30 ** 32, 'support_checks.py:102 2 * 29 ** 32 < 30 ** 32')
originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657, 493122600554790303, 60226439219176732679271, 2174656603859814802187746871]
calibration = []
for x in originals:
    y = x
    T = A = C = 0
    first = None
    for j in range(1, 33):
        if y == 1:
            break
        z, t, a, c, w = B(y)
        C = 3 ** t * C + (1 << A) * c
        T += t
        A += a
        require((1 << A) * z == 3 ** T * x + C, 'support_checks.py:116 (1 << A) * z == 3 ** T * x + C')
        mod = 1 << A + 1
        r = ((1 << A) - C) * pow(3 ** T, -1, mod) % mod
        require(r == x % mod, 'support_checks.py:119 r == x % mod')
        if z < x and first is None:
            first = j
        y = z
    calibration.append({'source': str(x), 'first_boundary_descent': first})
require([row['first_boundary_descent'] for row in calibration[:8]] == [7, 8, 12, 3, 3, 4, 14, 16], "support_checks.py:123 [row['first_boundary_descent'] for row in calibration[:8]] == [7, 8, 12, 3, 3, 4, 14, 16]")
controls = []
for m, c, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]:
    y = x
    T = A = C = 0
    ys = []
    for j in range(32):
        z, t, a, cc, w = B(y, m, c)
        C = m ** t * C + (1 << A) * cc
        T += t
        A += a
        require((1 << A) * z == m ** T * x + C and z >= x, 'support_checks.py:130 (1 << A) * z == m ** T * x + C and z >= x')
        mod = 1 << A + 1
        r = ((1 << A) - C) * pow(m ** T, -1, mod) % mod
        require(r == x % mod, 'support_checks.py:133 r == x % mod')
        y = z
        ys.append(z)
    controls.append({'m': m, 'c': c, 'x': x, 'boundaries': ys})
phase = json.loads((OUT / 'exact_intervals.json').read_text())
require([r['h'] for r in phase] == list(range(3, 9)), "support_checks.py:137 [r['h'] for r in phase] == list(range(3, 9))")
for r in phase:
    require(r['complete'] and r['factor_three_certified'], "support_checks.py:139 r['complete'] and r['factor_three_certified']")
    require(int(r['homogeneous_native_hi_scaled']) < 3 * int(r['homogeneous_volume_lo_scaled']), "support_checks.py:140 int(r['homogeneous_native_hi_scaled']) < 3 * int(r['homogeneous_volume_lo_scaled'])")
require(phase[1]['weighted_triangle_bound_fails'], "support_checks.py:141 phase[1]['weighted_triangle_bound_fails']")
require(phase[1]['native_count'] == 2 and int(phase[1]['count_volume_hi_scaled']) < 1 << 48, "support_checks.py:142 phase[1]['native_count'] == 2 and int(phase[1]['count_volume_hi_scaled']) < 1 << 48")
result = {'h1_counterexamples': h1, 'cover_minimum': str(minimum), 'cover_minimum_at': witness, 'cover_cases': 64 * 256, 'scope_example': [395, 283, 911, 325, 53], 'calibration': calibration, 'controls': controls, 'phase_test_complete_heights': [r['h'] for r in phase]}
(OUT / 'support_checks.json').write_text(json.dumps(result, indent=2) + '\n')
print('PASS: exact H1 failures at H=40,102; 16384-case slack-three cover; 2000 lattice identities; seven originals, D15 witness and all five controls; six complete CRT trees.')
