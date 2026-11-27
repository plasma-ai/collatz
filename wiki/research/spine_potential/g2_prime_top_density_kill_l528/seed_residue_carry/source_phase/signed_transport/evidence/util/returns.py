"""Realize the signed carry return in fixed positive finite histories."""
from .checks import require
from fractions import Fraction as F
from .histories import pair, v2
A = (4, 1, 1, 2, 5)
E = (1, 2, 8, 1, 1)

def affine(word):
    B = 0
    L = 0
    for a in word:
        B = 3 * B + 2 ** L
        L += a
    return (3 ** len(word), B, L)

def source(aa, ee):
    residues = []
    B = D = L = Et = 0
    for i, (a, e) in enumerate(zip(aa, ee), 1):
        B = 3 * B + 2 ** L
        D = 3 * D + 2 ** Et
        L += a
        Et += e
        mod = 2 ** (L + 1)
        residues.append(((2 ** L - B) * pow(3 ** i, -1, mod) % mod, mod))
        rhs = 2 ** Et - 3 ** i - D
        require(rhs % 2 == 0, 'rhs % 2 == 0')
        mod = 2 ** Et
        residues.append((rhs // 2 * pow(3 ** i, -1, mod) % mod, mod))
    r, M = max(residues, key=lambda t: t[1])
    require(all(((r - u) % m == 0 for u, m in residues)), 'all(((r - u) % m == 0 for u, m in residues))')
    return r or M

def complete(n):
    seen = set()
    steps = 0
    maximum = n
    while n not in seen and steps < 20000:
        seen.add(n)
        n = 3 * n + 1 >> v2(3 * n + 1)
        maximum = max(maximum, n)
        steps += 1
    return {'first_repeat': n, 'steps': steps, 'max_bits': maximum.bit_length(), 'complete': n in seen}

def run():
    records = []
    for hs in [(0,), (10,), (16,), (32,), (10, 16), (16, 32)]:
        aa = sum(((1,) * h + A for h in hs), ())
        ee = sum(((1,) * h + E for h in hs), ())
        n = source(aa, ee)
        hist = pair(n, 2 * n + 1, 1, cap=len(aa))
        require(len(hist) == len(aa), 'len(hist) == len(aa)')
        require(tuple((r[4] for r in hist)) == aa, 'tuple((r[4] for r in hist)) == aa')
        require(tuple((r[5] for r in hist)) == ee, 'tuple((r[5] for r in hist)) == ee')
        require(all((-4 <= r[2] <= 4 and abs(r[3]) <= 3 for r in hist)), 'all((-4 <= r[2] <= 4 and abs(r[3]) <= 3 for r in hist))')
        last = hist[-1]
        require(last[7] == 1 and last[6] == F(1, 2), 'last[7] == 1 and last[6] == F(1, 2)')
        M, B, L = affine(aa)
        xn = (M * n + B) // 2 ** L
        require((M * n + B) % 2 ** L == 0, '(M * n + B) % 2 ** L == 0')
        require(all((r[0] != r[1] for r in hist)), 'all((r[0] != r[1] for r in hist))')
        records.append({'hs': hs, 'source': n, 'companion': 2 * n + 1, 'endpoint': xn, 'multiplier': F(M, 2 ** L), 'initial_depth': v2(n + 1), 'source_complete': complete(n), 'companion_complete': complete(2 * n + 1)})
    M, B, L = affine(A)
    paid = []
    for h in [10, 16, 32]:
        aa = (1,) * h + A
        ee = (1,) * h + E
        r = source(aa, ee)
        _, _, Lh = affine(aa)
        modulus = 2 ** (Lh + 1)
        n = r + modulus * ((60 - r) * pow(modulus, -1, 81) % 81)
        m = (64 * n - 33) // 81
        require(81 * m == 64 * n - 33 and 0 < m < n, '81 * m == 64 * n - 33 and 0 < m < n')
        z = m
        for a in (1, 1, 1, 2):
            require(v2(3 * z + 1) == a, 'v2(3 * z + 1) == a')
            z = 3 * z + 1 >> a
        require(z == 2 * n + 1, 'z == 2 * n + 1')
        hist = pair(n, z, 1, cap=len(aa))
        require(tuple((row[4] for row in hist)) == aa, 'tuple((row[4] for row in hist)) == aa')
        require(tuple((row[5] for row in hist)) == ee, 'tuple((row[5] for row in hist)) == ee')
        require(max((abs(row[3]) for row in hist)) <= 3, 'max((abs(row[3]) for row in hist)) <= 3')
        whole = pair(n, z, 1, cap=20000)
        paid.append({'h': h, 'n': n, 'y': z, 'm': m, 'Q': F(81, 32), 'normalized_gain': F(81, 64), 'return_steps': len(hist), 'complete_steps': len(whole), 'complete_max_abs_q': max((abs(row[3]) for row in whole)), 'complete_min_s': min((row[2] for row in whole)), 'complete_max_s': max((row[2] for row in whole)), 'first_normalized_merge': next(({'j': j, 'x': row[0], 's': row[2], 'q': row[3]} for j, row in enumerate(whole) if row[0] == row[1] and row[2] == 0), None), 'source_complete': complete(n), 'companion_complete': complete(z)})
    data = {'connector_original': {'M': M, 'B': B, 'L': L}, 'connector_companion': affine(E), 'records': records, 'paid': paid}
    return data
