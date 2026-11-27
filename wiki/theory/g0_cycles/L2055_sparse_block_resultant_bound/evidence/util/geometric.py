"""Direct exact test of actual numerators on the geometric gain boundary."""
from fractions import Fraction as F
from math import gcd
import json
from balanced import log_bounds
l2, u2 = log_bounds(F(1, 3))
l3, u3 = log_bounds(F(1, 2))
rlo = l3 / u2
rhi = u3 / l2

def exact_floor(lo, hi):
    value = lo.numerator // lo.denominator
    if not value == hi.numerator // hi.denominator:
        raise ValueError('Required exact check failed: value == hi.numerator // hi.denominator')
    return value

def case(H, k, n0, placement):
    ns = [n0]
    for _ in range(k - 1):
        ns.append(exact_floor(ns[-1] * rlo - H + F(1, 2), ns[-1] * rhi - H + F(1, 2)))
    t = sum(ns)
    a = exact_floor(t * rlo, t * rhi) + 1
    expected = {(7, 64): (1402, 2223), (7, 128): (4043, 6409),
                (9, 64): (3286, 5209), (9, 128): (10084, 15983),
                (15, 64): (48219, 76426), (15, 128): (157588, 249772)}
    if (t, a) != expected[k, n0]:
        raise ValueError('Geometric word parameters changed')
    As = [n + H for n in ns]
    As[0] += a - sum(As)
    if not (As[0] >= ns[0] + H and t + k * H <= a < 2 * t):
        raise ValueError('Required exact check failed: As[0] >= ns[0] + H and t + k * H <= a < 2 * t')
    Rs = [3 ** n - 2 ** n for n in ns]
    if placement == 'first':
        n = ns[0]
        extra = As[0] - H - n
        Rs[0] = 3 ** (n - 1) + 2 ** (extra + 1) * (3 ** (n - 1) - 2 ** (n - 1))
    B = 2 ** H
    D = 2 ** a - 3 ** t
    M = 2 ** a + 3 ** t
    Delta = D * M
    g = gcd(D, B + 1)
    p = gcd(M, B - 1)
    G = g * p
    L = (B * B - 1) // G
    cx = cy = 0
    E = 0
    for n, A, R in zip(ns, As, Rs):
        cx, cy = (3 ** n * cy + B * R * 2 ** E, 3 ** n * cx + R * 2 ** E)
        E += A
    X = F(2 ** a * cx + 3 ** t * cy, Delta)
    Y = F(3 ** t * cx + 2 ** a * cy, B * Delta)
    X0, Y0 = (X, Y)
    zs = []
    ys = []
    qs = []
    allones_count = 0
    for i, (n, A, R) in enumerate(zip(ns, As, Rs)):
        z = (X - Y) / F(L * 2 ** (A - H))
        if not z > 0:
            raise ValueError('Required exact check failed: z > 0')
        if not z.denominator == X.denominator == Y.denominator:
            raise ValueError('Required exact check failed: z.denominator == X.denominator == Y.denominator')
        zs.append(z)
        ys.append(Y)
        Xn = (3 ** n * Y + R) / 2 ** (A - H)
        Yn = (3 ** n * X + R) / 2 ** (A + H)
        if i > 0 or placement == 'last':
            q = (Y + 1) / 2 ** n
            if not 3 ** n * q == 2 ** (A - H - n) * Xn + 1:
                raise ValueError('Required exact check failed: 3 ** n * q == 2 ** (A - H - n) * Xn + 1')
            qs.append(q)
            allones_count += 1
        X, Y = (Xn, Yn)
    if not (X, Y) == (X0, Y0):
        raise ValueError('Required exact check failed: (X, Y) == (X0, Y0)')
    for i in range(k):
        prev = (i - 1) % k
        nxt = (i + 1) % k
        if not 2 ** (As[i] + As[nxt]) * zs[nxt] == 3 ** (ns[prev] + ns[i]) * zs[prev] + G * Rs[i]:
            raise ValueError('Required exact check failed: 2 ** (As[i] + As[nxt]) * zs[nxt] == 3 ** (ns[prev] + ns[i]) * zs[prev] + G * Rs[i]')
    if not min(zs) < 1:
        raise ValueError('Required exact check failed: min(zs) < 1')
    if not min(qs) < 1:
        raise ValueError('Digital quotient exclusion failed')
    print(json.dumps({'H': H, 'k': k, 'ns': ns, 't': t, 'a': a, 'placement': placement, 'g': g, 'p': p, 'source_denominator_bits': Y0.denominator.bit_length(), 'some_zeta_below_one': True, 'digital_blocks_checked': allones_count, 'some_digital_quotient_below_one': min(qs) < 1}), flush=True)
    return allones_count
if __name__ == '__main__':
    checked_blocks = 0
    for k in [7, 9, 15]:
        for n0 in [64, 128]:
            for placement in ['last', 'first']:
                checked_blocks += case(21, k, n0, placement)
    if checked_blocks != 118:
        raise ValueError('Incomplete digital-prefix domain')
