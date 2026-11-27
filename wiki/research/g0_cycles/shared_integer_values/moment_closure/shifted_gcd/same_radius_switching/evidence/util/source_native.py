"""Native compatibility controls and a complete positive ordinary physical finite source."""
from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json

def v2(z):
    require(z > 0, 'z > 0')
    return (z & -z).bit_length() - 1

def context(word, i, j, p, d, base_r=1, shift=0):
    future = [word[k % len(word)] for k in range(i, i + j + 1)]
    past = [word[k % len(word)] for k in range(i - j, i)]
    r2, e2 = (1 << future[-1], future[-1] + 1)
    for s in future[-2::-1]:
        r2 = (r2 - d) * pow(p, -(s - shift) if shift else -base_r, 1 << e2) % (1 << e2) << s
        e2 += s
    e3, r3 = (base_r, d % p ** base_r)
    for s in past:
        r = s - shift if shift else base_r
        e3 += r
        m3 = p ** e3
        r3 = (p ** r * r3 * pow(2, -s, m3) + d) % m3
    m2, m3 = (1 << e2, p ** e3)
    return (r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3)

def edge(word, i, j, p, d):
    z, m = context(word, i, j, p, d)
    zn, mn = context(word, i + 1, j, p, d)
    b = 1 << word[(i + j + 1) % len(word)]
    c, rem = divmod(b * (p * (z >> word[i % len(word)]) + d - zn), mn)
    require(rem == 0, 'rem == 0')
    return (p, b, c)

def check_all():
    rows = []
    for p, d, zs in [(3, -1, (14, 20)), (5, 1, (66, 166, 416)), (5, 1, (86, 216, 136))]:
        word = tuple(map(v2, zs))
        for i, z in enumerate(zs):
            require(p * (z >> word[i]) + d == zs[(i + 1) % len(zs)], 'p * (z >> word[i]) + d == zs[(i + 1) % len(zs)]')
        checks = zeros = 0
        for j in range(7):
            for i, z in enumerate(zs):
                rho, m = context(word, i, j, p, d)
                fine, mf = context(word, i, j + 1, p, d)
                nr, nm = context(word, i + 1, j, p, d)
                nf, nmf = context(word, i + 1, j + 1, p, d)
                t = (fine - rho) // m
                tn = (nf - nr) // nm
                require((fine - rho) % m == (nf - nr) % nm == 0, '(fine - rho) % m == (nf - nr) % nm == 0')
                a, b, c = edge(word, i, j, p, d)
                _, _, cf = edge(word, i, j + 1, p, d)
                require(a * b * cf == c + a * t - b * tn, 'a * b * cf == c + a * t - b * tn')
                require((z - rho) % m == 0, '(z - rho) % m == 0')
                require((z - fine) % mf == 0, '(z - fine) % mf == 0')
                if m > max(zs) and nm > max(zs):
                    require(rho == z and nr == zs[(i + 1) % len(zs)] and (c == cf == t == tn == 0), 'rho == z and nr == zs[(i + 1) % len(zs)] and (c == cf == t == tn == 0)')
                    zeros += 1
                checks += 1
        rows.append({'p': p, 'offset': d, 'cycle': zs, 'checks': checks, 'zero_plaquettes': zeros})
    K = 1551848006402113504948370330097145984603738386486617026684794267558205
    C = K // 5
    N = 11839660693375499763094865902530833059878748532867040171455559530
    word = (422, 422, 423)
    rho, mod = context(word, 0, 3, 3, C, base_r=266, shift=156)
    z = rho + mod
    source = z
    physical = []
    for i in range(4):
        s = word[i % len(word)]
        require(v2(z) == s, 'v2(z) == s')
        Z = 5 * z
        u, rem = divmod((Z >> 17) - N, 3 ** 82)
        require(Z % 2 ** 17 == rem == 0 and u > 0 and (u % 243 == 2), 'Z % 2 ** 17 == rem == 0 and u > 0 and (u % 243 == 2)')
        physical.append({'valuation': s, 'u_mod_243': u % 243, 'z_bits': z.bit_length()})
        z = 3 ** (s - 156) * (z >> s) + C
    require(source > F(2 ** 3375, 5), 'source > F(2 ** 3375, 5)')
    require(C * 2 ** (6000 + 422) > 3 ** 266 * source, 'C * 2 ** (6000 + 422) > 3 ** 266 * source')
    require(C * 2 ** (3142 + 422) < 3 ** 266 * source, 'C * 2 ** (3142 + 422) < 3 ** 266 * source')
    out = {'native_controls': rows, 'actual_C_physical_source': physical, 'floor_does_not_supply_2_pow_minus_6000': True}
    require(sum((r['checks'] for r in rows)) == 56, 'native square coverage')
    require(sum((r['zero_plaquettes'] for r in rows)) == 46, 'native zero squares')
    require(source.bit_length() == 3379, 'physical finite source witness')
    return out
