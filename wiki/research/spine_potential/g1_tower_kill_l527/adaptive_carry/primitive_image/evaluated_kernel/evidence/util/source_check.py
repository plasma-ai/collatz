"""Check values directly from the complete shortcut word."""
from fractions import Fraction as F
from math import gcd, isqrt
from exact import require


def depths(kind, D):
    if kind == 'p2':
        d0 = 4 + (D - 4) % 3
        return ([d0 + i + i // 2 for i in range(4000)], 2 * ((D - d0) // 3))
    if kind.startswith('tm'):
        ds = [4]
        for i in range(4000):
            ds.append(ds[-1] + 1 + sum(map(int, bin(i)[2:])) % 2)
        return (ds, int(kind[2:]))
    if kind.startswith('burst'):
        block = int(kind[5:])
        ds = []
        anchor = 0
        for i in range(500):
            d = 16 + i
            c = isqrt(d) + (isqrt(d) ** 2 != d)
            if i == block:
                anchor = len(ds)
            ds.extend([d] + [1] * ((3 * d + 1 - c) // 4))
        return (ds, anchor)
    raise ValueError(kind)

def source(ds, H):
    """Build original affine T numerator, then solve its exact dyadic cell."""
    C = 0
    odds = 0
    t = 0
    for d in ds:
        for _ in range(d):
            C = 3 * C + (1 << t)
            odds += 1
            t += 1
            if t == H:
                return -C * pow(3 ** odds, -1, 1 << H) % (1 << H)
        t += 1
        if t == H:
            return -C * pow(3 ** odds, -1, 1 << H) % (1 << H)
    raise ArithmeticError('insufficient word')

def valuation(n):
    require(n != 0, 'zero modular value')
    return (abs(n) & -abs(n)).bit_length() - 1

def verify_forms(row):
    D = row['D']
    kind = row.get('family', 'p2')
    ds, anchor = depths(kind, D)
    require(ds[anchor] == D, 'anchor mismatch')
    t = sum((d + 1 for d in ds[:anchor]))
    O = t - anchor
    A0 = 3 ** O
    B0 = 0
    s = 0
    for d in ds[:anchor]:
        for _ in range(d):
            B0 = 3 * B0 + (1 << s)
            s += 1
        s += 1
    require(s == t, 'prefix clock')
    for f in row['forms']:
        U, V = (int(f['U']), int(f['V']))
        require(gcd(U, V) == 1, 'local content')
        original = f['original']
        A, B = (int(original['A']), int(original['B']))
        aa = -U * 3 ** D * A0
        bb = -U * 3 ** D * (B0 + (1 << t)) + V * (1 << t + D)
        g = gcd(aa, bb)
        require(g == int(original['full_content']), 'pullback content')
        require([aa // g, bb // g] == [A, B], 'original pullback')
        require(gcd(A, B) == 1, 'original primitivity')
        local_root = F(V, 3 ** D * U) if U else None
        original_root = F(-B, A) if A else None
        require((str(local_root) if local_root is not None else None) == f['local_bank_root'],
                'local rational root')
        require(bool(local_root is not None and local_root > 0 and local_root.denominator == 1)
                == f['local_root_admissible'], 'local integer-root flag')
        require(bool(original_root is not None and original_root > 0 and original_root.denominator == 1)
                == original['root_is_positive_integer'], 'original integer-root flag')
        nu = original['valuation']
        H = nu + 1
        rho = source(ds, H)
        require(valuation((A * rho + B) % (1 << H)) == nu, 'exact original valuation')
        require(nu == t + D + f['exact_valuation'] - valuation(g), 'valuation transport')
        require((abs(A) + abs(B)).bit_length() == original['height_bits'], 'height')
        if A:
            require(str(F(-B, A)) == original['root'], 'root retained')
            require(abs(A) > 1, 'a separate integer-root check is needed')
    if len(row['forms']) == 2:
        a, b = row['forms']
        require(int(a['U']) * int(b['V']) - int(a['V']) * int(b['U']) != 0, 'independent pair')
