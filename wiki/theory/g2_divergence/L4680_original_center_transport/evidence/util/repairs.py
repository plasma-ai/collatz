"""Conductor-aware center selection and exact finite-bank averaging tests."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
from math import log2
from transport import HERE, EV, one, trace, height, val, v2f, negative_center
from core import seed, T, d, D, Jless
from families import lift

def conductor_repair():
    obj = json.loads((EV / 'assets/circuits.json').read_text())
    n, m = (int(obj['final']['n']), int(obj['final']['source']))
    tr = trace(n, m, 785)
    rows = []
    for t, K in [(36, 32), (99, 32), (158, 48), (253, 64), (460, 112), (665, 80)]:
        s = tr[t]
        cutoff = F(s['ax'], 3 ** s['ox'])
        shift = cutoff.numerator // cutoff.denominator + 1
        center0 = negative_center((n + shift) % 2 ** (t + K), t + K) - shift
        center = (3 ** s['ox'] * center0 + s['ax']) / 2 ** t
        require(center0 < -cutoff and center < 0, 'repairs: obligation 26')
        require(center.denominator % 2 == 1, 'repairs: obligation 27')
        require(v2f(n - center0) >= t + K and v2f(s['q'] - center) >= K, 'repairs: obligation 28')
        require((2 ** t * center - s['ax']) / 3 ** s['ox'] == center0, 'repairs: obligation 29')
        row = dict(clock=t, K=K, original_center=str(center0), local_center=str(center), original_height_bits=log2(height(center0)), original_ternary_conductor=val(center0.denominator, 3), local_height_bits=log2(height(center)), local_ternary_conductor=val(center.denominator, 3), original_contact=v2f(n - center0), local_contact=v2f(s['q'] - center), shift=shift)
        rows.append(row)
        print('cancel_repair', {k: round(v, 3) if isinstance(v, float) else v for k, v in row.items() if k not in ('original_center', 'local_center')})
    return rows

def center_counterexample():
    rows = []
    for K in (4, 16, 64, 256):
        q = 2 ** K + 1
        u, v = (2 ** K - 1, 1)
        require((q * v + u) % 2 ** K == 0, 'repairs: obligation 50')
        require(u + v == 2 ** K, 'repairs: obligation 51')
        rows.append(dict(K=K, q=str(q), minimum_center_height=str(2 ** K), excess=K - log2(q), minimum_height_bits=K))
    for K in range(1, 10):
        N = 2 ** K
        for v in range(1, N, 2):
            u = -v % N
            require(u > 0 and u + v == N, 'repairs: obligation 58')
    return rows

def word_moments():
    rows = []
    for h in range(1, 11):
        total_g = total_E = 0
        for w in product((0, 1), repeat=h):
            g, E = (1, 0)
            for s, e in enumerate(w):
                g *= 3 ** e
                E = 3 ** e * E + (1 - e) * 2 ** s
            total_g += g
            total_E += E
        require(total_g == 4 ** h, 'repairs: obligation 73')
        require(total_E == h * 4 ** (h - 1), 'repairs: obligation 74')
        rows.append(dict(h=h, sum_multiplier_numerators=total_g, sum_deposits=total_E))
    for h in range(1, 9):
        for start, step in ((19, 3), (52, 81), (107, 243)):
            seen = set()
            actual = 0
            for j in range(2 ** h):
                x = start + step * j
                bits = []
                for _ in range(h):
                    bits.append(x % 2)
                    x = T(x)
                seen.add(tuple(bits))
                actual += x + 1
            require(len(seen) == 2 ** h, 'repairs: obligation 88')
            maxz = start + step * (2 ** h - 1) + 1
            require(actual <= 2 ** h * maxz + h * 2 ** h / F(4), 'repairs: obligation 90')
    return rows

def bank_tests():
    P = list(map(int, '11110110111011011110'))
    require(3 ** 135 > 2 ** 212 and 3 ** 8 > 2 ** 9, 'repairs: obligation 96')
    rows = []
    for R in (0, 1, 2, 4, 8):
        w = P + ([1] * 8 + [0]) * R
        H = len(w)
        n = lift(w, 0)
        require(d(n) == 4 and n % 3 == 0 and (D(n) == 12), 'repairs: obligation 103')
        x = n
        floor = True
        for t in range(H + 1):
            floor &= not Jless(x, n)
            if t == 5:
                x5 = x
            if t == H:
                xH = x
            x = T(x)
        require(floor, 'repairs: obligation 110')
        L = 5
        h = H - L
        N = n // 2 ** L
        require(N >= 2 ** h, 'repairs: obligation 112')
        mean_upper = (1 + F(2 ** h, N)) * (x5 + 1 + F(h, 4))
        Ptail = F(3 ** (11 + 8 * R), 2 ** h)
        require(xH + 1 >= Ptail * (x5 + 1), 'repairs: obligation 117')
        sample_L = max(d(n) + 1, n.bit_length() - 9)
        sample_N = n // 2 ** sample_L
        sources = [n - 2 ** sample_L * c for c in range(1, sample_N + 1)]
        require(sources and all((m > 0 and d(m) == d(n) and Jless(m, n) for m in sources)), 'repairs: obligation 122')
        converged = 0
        max_clock = 0
        early_join = 0
        orbit = {}
        xx = n
        for t in range(H + 1):
            orbit.setdefault(xx, t)
            xx = T(xx)
        for m in sources:
            yy = m
            joined = False
            for t in range(10001):
                if yy in orbit:
                    joined = True
                if yy == 1:
                    converged += 1
                    max_clock = max(max_clock, t)
                    break
                yy = T(yy)
            early_join += joined
        expected = {0: (350, 371), 1: (456, 557), 2: (319, 570),
                    4: (321, 926), 8: (270, 1242)}
        require((sample_N, max_clock) == expected[R], 'finite bank size and last stopping clock')
        require(converged == sample_N and early_join == 0,
                'every sampled original reaches one without meeting the prescribed input prefix')
        row = dict(R=R, horizon=H, n=str(n), n_bits=n.bit_length(), Dn=12, original_mod3=n % 3, forward_floor=True, full_bank_size=str(N), full_bank_mean_ratio_upper=str(mean_upper / (xH + 1)), mean_ratio_upper_bits=log2(mean_upper / (xH + 1)), sample_L=sample_L, sample_size=sample_N, sample_converged=converged, maximum_sample_stopping_clock=max_clock, sample_joined_input_prefix=early_join)
        print('bank', {k: round(v, 3) if isinstance(v, float) else v for k, v in row.items() if k not in ('n', 'full_bank_size', 'full_bank_mean_ratio_upper')}, flush=True)
        rows.append(row)
    return rows

def preload_excess():
    obj = json.loads((HERE / 'preload.json').read_text())
    rows = []
    for r in obj['rows']:
        j, K = (r['chosen_j'], r['burst_length'])
        require(j >= 4 * K + 10, 'repairs: obligation 153')
        require(64 * 3 ** 5 > 301, 'repairs: obligation 156')
        require(K < 11 + j + 5, 'negative excess follows already from log2(3)>1')
        upper = K - 11 - (j + 5) * log2(3)
        rows.append(dict(R=r['R'], K=K, j=j, excess_upper=upper))
    return rows
if __name__ == '__main__':
    result = dict(conductor_repair=conductor_repair(), center_counterexample=center_counterexample(), word_moments=word_moments(), bank_tests=bank_tests(), preload_excess=preload_excess())
    (HERE / 'repairs.json').write_text(json.dumps(result, indent=2) + '\n')
