"""Exact original guards through the prescribed mixed escape, without price resets."""
from .common import require
from fractions import Fraction
from .common import end, affine
from .common import orbit
from .common import normalize
A_TO_C = {159: 19, 239: 35, 103: 59}
A_TO_B = {159: 151, 239: 227, 103: 98}
WORDS = {159: 'OOOOOEOO', 239: 'OOOOEOOO', 103: 'OOOEOOOO'}
D = 'EEEEOOEO'

def val(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def original(a, r, j, branch, source_v3_at_least=0):
    if r < 2 or j < 1:
        raise ValueError('this constructor uses r>=2,j>=1')
    ell = r - 1 if branch == 'EE' else r
    z0 = 183 * pow(3 ** (2 * j + 3), -1, 256) % 256
    mod = 1 << 3 * j + 10
    w2 = ((1 << 3 * j + 2) * z0 - 1) * pow(3 ** ell, -1, mod) % mod
    ternary = 3 ** (5 + source_v3_at_least)
    w3 = (256 + A_TO_C[a]) * pow(256 * (1 << r), -1, ternary) % ternary
    w = w2 + mod * ((w3 - w2) * pow(mod, -1, ternary) % ternary)
    m = (1 << r) * w - 1
    n = (256 * m - A_TO_C[a]) // 243
    require(n % 3 ** source_v3_at_least == 0, 'n % 3 ** source_v3_at_least == 0')
    require(n % 256 == a and (243 * n + A_TO_C[a]) // 256 == m, 'n % 256 == a and (243 * n + A_TO_C[a]) // 256 == m')
    rec = normalize(m)
    u = rec['u']
    require(rec['r'] == r and rec['W'][-2:] == branch, "rec['r'] == r and rec['W'][-2:] == branch")
    require(val(u + 1, 2) == 3 * j and val(u + 1, 3) == 1, 'val(u + 1, 2) == 3 * j and val(u + 1, 3) == 1')
    z = u + 1 >> 3 * j
    helper = (1 << 2 * j + 1) * (z // 3) - 1
    F = WORDS[a] + rec['W'] + 'OEO' * j + D
    G = 'O' * (2 * j + 1) + 'E' + 'O' * 5 + 'EE'
    v = end(n, F)
    require(v == end(helper, G), 'v == end(helper, G)')
    AA, CC, DD = affine(F)
    aa, cc, dd = affine(G)
    alpha = Fraction(AA * dd, aa * DD)
    beta = Fraction(CC * dd - cc * DD, aa * DD)
    xs = [n]
    x = n
    for letter in F:
        x = end(x, letter)
        xs.append(x)
    source = 9 * u + 2

    def sig(v):
        xs = orbit(v)
        t = xs.index(1)
        return 2 * sum((x % 2 for x in xs[:t])) - t
    defect = sig(u) - sig(source) - 4
    return {'a': a, 'r': r, 'j': j, 'branch': branch, 'w': w, 'n': n, 'm': m, 'u': u, 'z': z, 'helper': helper, 'paid': helper < n, 'alpha': str(alpha), 'beta': str(beta), 'F': F, 'G': G, 'terminal': v, 'first_native_min': min(xs[1:]), 'hard': all((x >= n for x in xs[1:n.bit_length()])), 'mixed_signature_defect': defect}

def main():
    rows = []
    for a in A_TO_C:
        for branch in ('EE', 'EO'):
            for j in (1, 2, 3):
                for r in (2, 5, 6, 8, 12, 20):
                    rows.append(original(a, r, j, branch))
    valuation_rows = []
    for a in A_TO_C:
        bins = {}
        for q in range(2048):
            n = 256 * q + a
            m = 243 * q + A_TO_B[a]
            R = normalize(m)
            v = val(R['u'] + 1, 3)
            key = f"r={(0 if R['r'] == 0 else 'positive')},{R['W'][-2:]},v3={v}"
            bins[key] = bins.get(key, 0) + 1
        valuation_rows.append({'a': a, 'bins': bins})
    return {'originals': rows, 'valuation_cases': valuation_rows}
