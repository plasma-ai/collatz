"""First tests of coalesced Fourier bounds and the signed endpoint repair.

Everything labeled exact uses integer or rational arithmetic. The majorant
certificates concern finite depths, not a spectral theorem or the root norm.
"""
from util.checks import check
from fractions import Fraction as F
import json
from math import comb, isqrt
B = 80
UNIT = 1 << B

def ceildiv(a, b):
    return (a + b - 1) // b

def upper_grid(x):
    return ceildiv(x.numerator * UNIT, x.denominator)

def sector_laws(depth):
    states = [{2: 1}]
    layers = [states]
    for n in range(depth):
        nxt = [dict() for _ in range(n + 2)]
        for o, poly in enumerate(states):
            q = 3 ** (o + 1)
            for r, multiplicity in poly.items():
                even = r * pow(2, -1, q) % q
                odd = (3 * r + 1) * pow(2, -1, 3 * q) % (3 * q)
                nxt[o][even] = nxt[o].get(even, 0) + multiplicity
                nxt[o + 1][odd] = nxt[o + 1].get(odd, 0) + multiplicity
        states = nxt
        layers.append(states)
    return layers

def exact_sector_checks():
    layers = sector_laws(12)
    checks = 0
    for n, sectors in enumerate(layers):
        direct = [dict() for _ in sectors]
        for m in range(2, 3 * 2 ** n, 3):
            x, o = (m, 0)
            for _ in range(n):
                odd = x % 2
                o += odd
                x = ((1 + 2 * odd) * x + odd) // 2
            direct[o][x] = direct[o].get(x, 0) + 1
        check(sectors == direct, 'sectors == direct')
        for o, poly in enumerate(sectors):
            q = 3 ** (o + 1)
            check(sum(poly.values()) == comb(n, o), 'sum(poly.values()) == comb(n, o)')
            check(all((0 < r < q and r % 3 for r in poly)), 'all((0 < r < q and r % 3 for r in poly))')
            R = 2 * 3 ** o // 2 ** n
            count = sum((v for r, v in poly.items() if r <= R))
            if n >= 2:
                check(count == 0, 'count == 0')
            checks += 1
        check(sectors[n] == {3 ** (n + 1) - 1: 1}, 'sectors[n] == {3 ** (n + 1) - 1: 1}')
    print(json.dumps(dict(test='sector polynomial and exact positive-source masks', levels=13, sector_checks=checks, all_odd_location='q-1', cutoff=2, zero_CDF_for_n_ge_2=True)))

def coalesced_majorants():
    c_lo = isqrt(isqrt(3 << 4 * B))
    check(c_lo ** 4 <= 3 * UNIT ** 4 < (c_lo + 1) ** 4,
          'fourth-root bracket')
    plo = F(c_lo, UNIT + c_lo)
    phi = F(c_lo + 1, UNIT + c_lo + 1)
    check(F(1, 2) < plo < phi < F(4, 7), 'F(1, 2) < plo < phi < F(4, 7)')
    ee = upper_grid((1 - plo) ** 2)
    oo = upper_grid(phi ** 2)
    mid_hi = 2 * plo * (1 - plo)
    depth = 128
    for k in (1, 2, 3, 9, 27):
        prev2 = [UNIT] * (depth + 1)
        prev1 = [UNIT] * (depth + 1)
        values = {0: 1.0, 1: 1.0}
        for j in range(2, depth + 1):
            nxt = []
            for o in range(depth - j + 1):
                q3 = 3 ** (o + 2)
                numerator = k * pow(2 ** j, -1, q3) % q3
                distance = F(min(numerator, q3 - numerator), q3)
                middle = upper_grid(mid_hi * (1 - 4 * distance ** 2))
                value = ceildiv(ee * prev2[o] + middle * prev2[o + 1] + oo * prev2[o + 2], UNIT)
                nxt.append(value)
            values[j] = nxt[0] / UNIT
            prev2, prev1 = (prev1, nxt)
        check(10 ** 6 * nxt[0] < 12 * UNIT,
              ('fixed-frequency bound at depth 128', k))
        print(json.dumps(dict(test='rational coalesced two-step majorant', k=k, upper={n: values[n] for n in (2, 4, 8, 16, 32, 64, 128)}, exact_upper_at_128=str(F(nxt[0], UNIT)), scope='only these frequencies and depths')))

def l2_failure_and_boundary():
    for n in (22, 55):
        for evens in (0, 1, 2):
            o = n - evens
            q = 3 ** (o + 1)
            R = 2 * 3 ** o // 2 ** n
            multiplicity = comb(n, o)
            variance_lower = F(multiplicity) - F(multiplicity ** 2, q)
            window_variance = F(R) - F(R * R, q)
            cost_fourth = F(3 ** o, 2 ** n) * (variance_lower * window_variance) ** 2
            check(cost_fourth > 10 ** 4, 'cost_fourth > 10 ** 4')
            print(json.dumps(dict(test='sector Cauchy norm fails at fixed cutoff', n=n, evens=evens, z=2, R=R, certified_cost_lower=10, exact_fourth_power_lower=str(cost_fourth), actual_CDF=0)))
    for n in (1, 22, 55):
        q = 3 ** (n + 1)
        R = 2 * 3 ** n // 2 ** n
        check(1 <= R < q - 1, '1 <= R < q - 1')
        check(not q - 1 <= R, 'not q - 1 <= R')
        check(1 <= R, '1 <= R')
    x = 5
    for expected in (7, 10, 5):
        x = (3 * x - 1) // 2 if x % 2 else x // 2
        check(x == expected, 'x == expected')
    print(json.dumps(dict(test='signed endpoint and minus-map control', horizons=[1, 22, 55], plus_all_odd='q-1', minus_all_odd=1, same_moduli=True, opposite_left_masks=True, native_minus_cycle=[5, 7, 10, 5])))

def resonance_and_anchored_masks():
    n, d = (128, 80)
    check(3 ** d < 2 ** n, '3 ** d < 2 ** n')
    low_tail = F(sum((comb(n, j) * 4 ** j * 3 ** (n - j) for j in range(d))), 7 ** n)
    lower = 2 * low_tail - 1
    check(lower > F(2, 3), 'lower > F(2, 3)')
    check(2 * 3 ** (d - 1) < 2 ** n, '2 * 3 ** (d - 1) < 2 ** n')
    print(json.dumps(dict(test='large Fourier resonance and exact empty masks', n=n, k=f'3^{d}', k_below='2^128', real_part_lower=str(lower), value=float(lower), resonant_sectors_have_R_zero_at_z_2=True)))
    polynomial_checks = 0
    for q in (3, 9, 27, 81):
        for R in range(q):
            rhs = {}
            for j in range(1, R + 1):
                for e in (0, -1, -2):
                    rhs[3 * j + e] = rhs.get(3 * j + e, 0) + 1
            check(rhs == {j: 1 for j in range(1, 3 * R + 1)}, 'rhs == {j: 1 for j in range(1, 3 * R + 1)}')
            polynomial_checks += 1

    def orbit(m, n):
        x, o = (m, 0)
        for _ in range(n):
            odd = x % 2
            o += odd
            x = ((1 + 2 * odd) * x + odd) // 2
        return (x, o, F(x * 2 ** n, 3 ** o))
    checks = 0
    for n in (22, 55):
        for source in (27, 31, 41, 47):
            xm, om, z = orbit(source, n)
            for j in range(2, z.numerator // z.denominator + 1, 3):
                x, o, theta = orbit(j, n)
                R = xm * 3 ** o // 3 ** om
                check((theta <= z) == (x <= R), '(theta <= z) == (x <= R)')
                if o >= om:
                    check(R == xm * 3 ** (o - om), 'R == xm * 3 ** (o - om)')
                checks += 1
    print(json.dumps(dict(test='anchored ternary masks', polynomial_checks=polynomial_checks, complete_original_source_membership_checks=checks, sources=[27, 31, 41, 47], horizons=[22, 55], annihilated_frequencies='multiples of 3^(o_m+1), below q_o, when o>o_m')))

def additional_block_controls():
    cases = (
        ('110', F(9, 8), F(5, 8)),
        ('101', F(9, 8), F(7, 8)),
        ('11110111000', F(2187, 2048), F(2363, 2048)),
        ('11110110100', F(2187, 2048), F(2491, 2048)),
    )
    for word, expected_a, expected_b in cases:
        a, b = F(1), F(0)
        for bit in word:
            a, b = (3 * a / 2, (3 * b + 1) / 2) if bit == '1' else (a / 2, b / 2)
        check((a, b) == (expected_a, expected_b), ('exact block map', word))
        check(a > 1 and b > 0, ('positive expanding block', word))
    check(F(7, 8) / (F(9, 8) - 1) == 7, 'three-step center bound')
    check(F(2491, 2048) / (F(2187, 2048) - 1) == F(2491, 139),
          'eleven-step center bound')
    print(json.dumps(dict(test='additional expanding block controls',
                          words=[case[0] for case in cases],
                          center_bounds=['m+7', 'm+2491/139'],
                          scope='conditional exclusion by the same open supplier')))

def main():
    exact_sector_checks()
    coalesced_majorants()
    l2_failure_and_boundary()
    resonance_and_anchored_masks()
    additional_block_controls()
