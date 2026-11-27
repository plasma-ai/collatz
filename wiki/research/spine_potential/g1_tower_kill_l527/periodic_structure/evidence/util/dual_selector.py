"""Exact clock-directed first test of the dual selector, not an orbit census.

Decimal logarithms propose continued-fraction clocks; integer inequalities
accept them. The finite candidate set contains convergents and intermediate
convergents with denominator <= 2048, h=1, d=1..12, in all three controls.
All least-coefficient tests, caps, and full-return checks are exact.
"""
from checks import check
import json
import sys
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
from pathlib import Path
from parity_repunit import wcap, vp
from repunit_factors import decode

def candidates(Q, A, limit):
    with localcontext() as ctx:
        ctx.prec = 120
        r = (Decimal(Q) / A).ln() / Decimal(2).ln()
        p0, p1, q0, q1 = (0, 1, 1, 0)
        rows = set()
        for _ in range(60):
            a = int(r)
            top = a if q1 == 0 else min(a, (limit - q0) // q1)
            for j in range(1, top + 1):
                E, u = (j * p1 + p0, j * q1 + q0)
                if E >= 2 and u >= 1:
                    rows.add((E, u))
            p0, p1, q0, q1 = (p1, a * p1 + p0, q1, a * q1 + q0)
            if q1 > limit:
                break
            r = 1 / (r - a)
        return sorted(rows)
out = {'domain': {'d': [1, 12], 'h': 1, 'denominator_max': 2048, 'candidates': 'convergents and intermediate convergents of log2(q^d/2)'}, 'systems': {}}
for name, q, s in [('native', 3, 1), ('negative', 3, -1), ('five', 5, 1)]:
    counts = Counter()
    by_depth = {}
    admissions = []
    best = None
    for d in range(1, 13):
        Q, A = (q ** d, 2)
        B = Q - A
        dc = Counter()
        for E, u in candidates(Q, A, 2048):
            e, eta = divmod(E, 2)
            x = 1 << e
            H, Y = (1 << E, Q ** u)
            X = A ** u * H
            dc['proposals'] += 1
            clock = Y < X <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= X < Y
            if not clock:
                continue
            dc['clock'] += 1
            for eps in (-1, 1):
                T = x + eps
                k = vp(T, q)
                if d * u <= k:
                    continue
                M = q ** (d * u - k)
                g = s * (eps - x) * pow(M, -1, x * x) % (x * x)
                w = (s * (x - eps) + M * g) // (x * x)
                check(w * x * x - M * g == s * (x - eps), 'w * x * x - M * g == s * (x - eps)')
                if w <= 0:
                    w += M
                    g += x * x
                check(w > 0 and g > 0, 'w > 0 and g > 0')
                check(w == s * (x - eps) * pow(x * x, -1, M) % M or w == M, 'w == s * (x - eps) * pow(x * x, -1, M) % M or w == M')
                W = wcap(Q, A, e, eta, s, eps, u)
                delta = Fraction(abs(X - Y), Y)
                check(W < 9 * x / delta + 1, 'W < 9 * x / delta + 1')
                ceiling = W.numerator // W.denominator
                dc['core'] += 1
                ratio = Fraction(w, 1) / W if W > 0 else None
                if ratio is not None and (best is None or ratio < best[0]):
                    best = (ratio, {'d': d, 'e': e, 'u': u, 'eta': eta, 'eps': eps, 'w_bits': w.bit_length(), 'g_bits': g.bit_length()})
                if w > ceiling:
                    dc['least_fails_size'] += 1
                    continue
                count = (ceiling - w) // M + 1
                check(count <= 10000, 'count <= 10000 (context: (name, d, e, u, count))')
                for w1 in range(w, ceiling + 1, M):
                    g1 = g + (w1 - w) // M * x * x
                    check(w1 * x * x - M * g1 == s * (x - eps), 'w1 * x * x - M * g1 == s * (x - eps)')
                    dc['size'] += 1
                    value = w1 * T - s
                    bit = value > 0 and vp(value, 2) == eta
                    bank = value % B == 0
                    dc['bit'] += bit
                    dc['bank'] += bank
                    if not bit or not bank:
                        continue
                    dc['arithmetic'] += 1
                    z = T // q ** k * g1
                    n = value // ((1 << eta) * B)
                    m = (A ** u * z - s) // B
                    check(Y * z == s + x * x * value, 'Y * z == s + x * x * value')
                    alpha = B * n + s
                    first = alpha != 0 and vp(alpha, 2) <= u
                    verdict, cycle = decode(Q, s, 1, u, E, z)
                    dc['decoder_' + verdict] += 1
                    item = {'d': d, 'e': e, 'u': u, 'eta': eta, 'eps': eps, 'k': k, 'w': w1, 'g': g1, 'z': z, 'n': n, 'm': m, 'first_drop': first, 'decoder': verdict}
                    if cycle:
                        item['cycle'] = cycle
                    admissions.append(item)
        counts.update(dc)
        by_depth[str(d)] = dict(dc)
    check(best is not None, 'best is not None')
    ratio, params = best
    params.update(ratio_num_bits=ratio.numerator.bit_length(), ratio_den_bits=ratio.denominator.bit_length())
    if max(ratio.numerator.bit_length(), ratio.denominator.bit_length()) < 1000:
        params['ratio'] = str(ratio)
    out['systems'][name] = {'counts': dict(counts), 'by_depth': by_depth, 'best_ratio': params, 'admissions': admissions}
    print(name, json.dumps({'counts': dict(counts), 'best_ratio': params, 'admissions': len(admissions)}), flush=True)
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
