from .checks import need, emit

"""Exact fixed-original image-normal-form test, retaining every source lift."""
from .kernel_checks import path, twisted, F, lg, v2
from math import log2

def run():
    for seed, orders in ((27, (8, 12, 16)), (703, (8, 12, 20, 24)), (2 ** 61 - 1, (12, 24, 32, 48, 64, 96)), (2 ** 127 - 1, (12, 24, 32, 48, 64, 96))):
        z, k, e = path(seed, limit=256, stop_drop=False)
        Z = seed + 1
        for J in orders:
            need(J < len(k) and len(set(z[:J + 1])) == J + 1, 'J < len(k) and len(set(z[:J + 1])) == J + 1')
            t = J // 3
            row = twisted(z[:J + 1], k[:J], e[:J], t, J - t)
            info = row['normal']
            need(info is not None, 'info is not None')
            d, h = (int(info['d']), int(info['h']))
            geom = F(Z * Z + 1, Z + 1)
            comparisons = []
            ceiling_ratios = []
            for w in row['image_rows']:
                a, b = (int(w['a']), int(w['b']))
                g = int(w['content'])
                primitive_value = (a * Z + b) // g
                precision = 2 ** v2(abs(primitive_value))
                norm = (abs(a) + abs(b)) // g
                need(precision <= abs(primitive_value) <= Z * norm, 'precision <= abs(primitive_value) <= Z * norm')
                ceiling_ratios.append(F(Z * norm, precision))
            if info['first_reduced_source_zero']:
                for w in row['image_rows']:
                    a, b = (int(w['a']), int(w['b']))
                    val = a * Z + b
                    need(abs(val) == d, 'abs(val) == d')
                    if val < 0:
                        a, b, val = (-a, -b, -val)
                    theta = F(a - Z * b, h * (Z * Z + 1))
                    need(abs(theta) <= F(1, 2), 'abs(theta) <= F(1, 2)')
                    need(F(a) == F(d * Z, Z * Z + 1) + theta * h, 'F(a) == F(d * Z, Z * Z + 1) + theta * h')
                    need(F(b) == F(d, Z * Z + 1) - theta * h * Z, 'F(b) == F(d, Z * Z + 1) - theta * h * Z')
                    norm = abs(a) + abs(b)
                    error = abs(F(norm, d) - F(Z + 1, Z * Z + 1))
                    need(error <= F(h * (Z + 1), 2 * d), 'error <= F(h * (Z + 1), 2 * d)')
                    g = int(w['content'])
                    oddg = g >> v2(g)
                    oddd = d >> v2(d)
                    predicted = lg(geom * F(oddg, oddd))
                    comparisons.append(dict(actual_gain=w['actual_gain'], predicted=predicted, theta=str(theta), error=str(error)))
            emit(seed=str(seed), J=J, t=t, min_bits=log2(min(z[:J + 1])), price=log2(Z), log2_d_over_h=log2(d) - log2(h), source_zero_first=info['first_reduced_source_zero'], zero_lift_bits=info['zero_lift_bits'], best_guaranteed=max((w['guaranteed_gain'] for w in row['image_rows'])), best_actual=max((w['actual_gain'] for w in row['image_rows'])), exact_ceiling_ratio=str(min(ceiling_ratios)), ceiling_equality=min(ceiling_ratios) == 1, geometry=comparisons)
