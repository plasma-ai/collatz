"""Exact first tests for native cell phase estimates and signed reflection."""
from util.require import require
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
P = 72

def shortcut(x, c=1):
    return (3 * x + c) // 2 if x & 1 else x // 2

def prefix(x, m, c=1):
    n = x
    k = C = 0
    for i in range(m):
        if n & 1:
            k += 1
            C = 3 * C + c * (1 << i)
        n = shortcut(n, c)
    require((1 << m) * n == 3 ** k * x + C, 'phase_cells.py:19 (1 << m) * n == 3 ** k * x + C')
    return (n, k, C)

def B(x, c=1):
    n = x
    H = x.bit_length() - 1
    t = A = C = 0
    while n != 1 and A <= H:
        z = 3 * n + c
        a = (z & -z).bit_length() - 1
        C = 3 * C + c * (1 << A)
        A += a
        t += 1
        n = z >> a
        require((1 << A) * n == 3 ** t * x + C, 'phase_cells.py:27 (1 << A) * n == 3 ** t * x + C')
    return (n, t, A, C)

def root(p, A):
    return isqrt((p << 2 * P) // (1 << A))

def cell(h, m, r, c):
    N = 1 << h - m
    lo = hi = 0
    survivors = []
    K = None
    for q in range(N, 2 * N):
        x = r + (q << m)
        n, k, C = prefix(x, m, c)
        if K is None:
            K = k
        require(K == k, 'phase_cells.py:38 K == k')
        y, t, A, C = B(x, c)
        z, u, D, E = B(y, c)
        if y >= x and z >= x:
            w = root(3 ** (t + u), A + D)
            lo += w
            hi += w + 1
            survivors.append({'x': str(x), 'y': str(y), 'z': str(z), 't': t + u, 'A': A + D})
    whi = root(3 ** K, m) + 1
    upper = F(3 * N * whi, 4) * F(29, 30) ** (2 * h + 1 - m)
    fails = lo * upper.denominator > 3 * upper.numerator
    return {'h': h, 'm': m, 'r': str(r), 'c': c, 'count': N, 'K': K, 'Q_lo': str(lo), 'Q_hi': str(hi), 'V_upper_num': str(upper.numerator), 'V_upper_den': str(upper.denominator), 'conditional_PH3_refuted': fails, 'Q_over_upper_approx': float(F(lo) / upper), 'survivors': survivors}
require(6 * 20 ** 2 < 49 ** 2 and 2 * 70 ** 2 < 99 ** 2, 'phase_cells.py:55 6 * 20 ** 2 < 49 ** 2 and 2 * 70 ** 2 < 99 ** 2')
require(F(49, 20) / (9 - 4 * F(99, 70)) < F(3, 4), 'phase_cells.py:56 F(49, 20) / (9 - 4 * F(99, 70)) < F(3, 4)')
rows = []
for h, m, r in [(75, 73, 3558041424740990114919), (90, 88, 2174656603859814802187746871 % (1 << 88))]:
    plus = cell(h, m, r, 1)
    minus = cell(h, m, (1 << m) - r, -1)
    require(plus['K'] == minus['K'], "phase_cells.py:61 plus['K'] == minus['K']")
    Uplus = F(int(plus['V_upper_num']), int(plus['V_upper_den']))
    Uminus = F(int(minus['V_upper_num']), int(minus['V_upper_den']))
    pairlo = int(plus['Q_lo']) + int(minus['Q_lo'])
    upper = Uplus + Uminus
    row = {'plus': plus, 'minus': minus, 'paired_PH3_refuted': pairlo > 3 * upper, 'pair_Q_over_upper_approx': float(F(pairlo) / upper)}
    rows.append(row)
    print('CELL', h, 'plus', plus['Q_over_upper_approx'], plus['conditional_PH3_refuted'], 'minus', minus['Q_over_upper_approx'], minus['conditional_PH3_refuted'], 'pair', row['pair_Q_over_upper_approx'], row['paired_PH3_refuted'], flush=True)
reflection = []
for h in range(1, 17):
    population = 1 << h - 1
    same = opposite = 0
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        xp = 3 * (1 << h) - x
        n = x
        np = xp
        k = 0
        for i in range(h):
            require(n % 2 == np % 2, 'phase_cells.py:80 n % 2 == np % 2')
            k += n % 2
            n = shortcut(n, 1)
            np = shortcut(np, -1)
        require(n + np == 3 ** (k + 1), 'phase_cells.py:82 n + np == 3 ** (k + 1)')
        require(n % 2 != np % 2, 'phase_cells.py:83 n % 2 != np % 2')
        opposite += 1
    reflection.append({'h': h, 'count': population, 'opposite_next_bits': opposite})
late = []
for h in range(2, 8):
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        xp = 3 * (1 << h) - x
        n, k, _ = prefix(x, h, 1)
        np, kk, _ = prefix(xp, h, -1)
        n = shortcut(n, 1)
        np = shortcut(np, -1)
        if n % 2 == np % 2:
            late.append({'h': h, 'x': x, 'reflected_x': xp, 'next_states': [n, np], 'common_next_bit': n % 2})
            break
(OUT / 'phase_cells.json').write_text(json.dumps({'cells': rows, 'reflection': reflection, 'second_bit_non_cancellation': late, 'scale_bits': P}, indent=2) + '\n')
print('REFLECTION PASS, second-bit witnesses', late, flush=True)
