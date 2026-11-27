"""Replay positive quadratic witnesses from local rows, paid heights and class divisors.

The selection is frozen in square_selector.json. Source numerators are used
only to rotate to the actual minimum and check identities afterwards. All
reported divisors use the complete ordinary row class and finite differences.
"""
from fractions import Fraction as F
from math import gcd, isqrt, log2
from pathlib import Path
import json
from square_selector import HERE, labels, vp, norm

def power_bracket(j, J, precision=40):
    if not (J > 0 and J & J - 1 == 0 and (0 <= j <= J)):
        raise AssertionError('J > 0 and J & J - 1 == 0 and (0 <= j <= J)')
    power = 1 << precision * J - j
    low = power
    n = J
    while n > 1:
        low = isqrt(low)
        n //= 2
    hi = low + (low ** J != power)
    if not low ** J <= power <= hi ** J:
        raise AssertionError('low ** J <= power <= hi ** J')
    return (F(low, 1 << precision), F(hi, 1 << precision))

def mass_bins(w, J):
    A, K, B = (sum(w), len(w), 0)
    D = 2 ** A - 3 ** K
    if not D > 0:
        raise AssertionError('D > 0')
    masses = [F(0)] * J
    for t, e in enumerate(w):
        n, r = divmod(A * t, K)
        n -= B
        masses[J * r // K] += F(2) ** (-n)
        B += e
    low = sum((power_bracket(j + 1, J)[0] * mass for j, mass in enumerate(masses)))
    high = sum((power_bracket(j, J)[1] * mass for j, mass in enumerate(masses)))
    return (F(3 ** K, 3 * D) * low, F(2 ** A, 3 * D) * high)

def rows(bits, indices, mu=3, c=1):
    out = {0: (F(1), F(0))}
    N = len(bits)
    for t in range(max([0] + indices)):
        a, b = out[t]
        s = bits[t % N]
        p = mu if s else 1
        out[t + 1] = (p * a / 2, (p * b + c * s) / 2)
    for t in range(-1, min([0] + indices) - 1, -1):
        a, b = out[t + 1]
        s = bits[t % N]
        p = mu if s else 1
        out[t] = (2 * a / p, (2 * b - c * s) / p)
    return out

def root_class(bits, left, right, mu=3, c=1):
    if not left <= 0 <= right:
        raise AssertionError('left <= 0 <= right')
    p, s = (1, 0)
    for j in range(right):
        if bits[j % len(bits)]:
            p, s = (mu * p, mu * s + c * (1 << j))
    u = 1 << right
    r2 = -s * pow(p, -1, u) % u if u > 1 else 0
    s = t = 0
    for j in range(-left):
        if bits[(left + j) % len(bits)]:
            s, t = (mu * s + c * (1 << j), t + 1)
    v = mu ** t
    r3 = s * pow(1 << -left, -1, v) % v if v > 1 else 0
    r = r2 + u * ((r3 - r2) * pow(u, -1, v) % v) if v > 1 else r2
    return (r, u * v)

def qvalue(gs, x):
    return sum(((a * x + b) ** 2 for a, b in gs))

def fixed_divisor(gs, r, Q, mu=3):
    if any(((a * r + b).denominator != 1 or (a * Q).denominator != 1 for a, b in gs)):
        return None
    values = [qvalue(gs, r + j * Q) for j in range(3)]
    if not all((v.denominator == 1 for v in values)):
        raise AssertionError('all((v.denominator == 1 for v in values))')
    d = gcd(*(int(v) for v in values))
    if not d > 0:
        raise AssertionError('d > 0')
    return 2 ** vp(d, 2) * mu ** vp(d, mu)

def main():
    out = []
    for rec in json.loads((HERE / 'square_selector.json').read_text())[:5]:
        w = rec['word']
        D, ns = labels(w)
        cut = min(range(len(w)), key=ns.__getitem__)
        short_cut = sum(w[:cut])
        wr = w[cut:] + w[:cut]
        DD, nn = labels(wr)
        if not D == DD:
            raise AssertionError('D == DD')
        z = F(nn[0], D)
        A = sum(w)
        bits = [b for a in wr for b in [1] + [0] * (a - 1)]
        mapped = []
        for p in rec['selection']:
            inds = [(i - short_cut + A // 2) % A - A // 2 for i in p['phases']]
            mapped.append((inds, p['normalization']))
        indices = [i for inds, _ in mapped for i in inds]
        rr = rows(bits, indices)
        gs = [tuple(((rr[inds[0]][j] - rr[inds[1]][j]) / M for j in (0, 1))) for inds, M in mapped]
        actual = qvalue(gs, z)
        if not actual == F(rec['normalized_quadratic_value']):
            raise AssertionError("actual == F(rec['normalized_quadratic_value'])")
        wanted = 2 ** rec['normalized_two_valuation'] * 3 ** rec['normalized_native_valuation']
        baseL = min([0] + indices)
        baseR = max([0] + indices)
        found = None
        for pad in range(65):
            left, right = (baseL - pad, baseR + pad)
            r, Q = root_class(bits, left, right)
            d = fixed_divisor(gs, r, Q)
            if d is not None and d >= wanted:
                found = (left, right, r, Q, d, pad)
                break
        if not found is not None:
            raise AssertionError('declared local replay precision exhausted')
        left, right, r, Q, d, pad = found
        if not d == wanted:
            raise AssertionError('d == wanted')
        bounds = []
        for J in (16, 32, 64):
            lo, hi = mass_bins(wr, J)
            if not lo < z < hi:
                raise AssertionError('lo < z < hi')
            H = max(qvalue(gs, lo), qvalue(gs, hi))
            bounds.append(dict(bins=J, interval=list(map(str, [lo, hi])), height=str(H), ratio=str(H / d), strict=H < d))
        q = int(rec['q'])
        rclear, Qclear = root_class(bits, left, right, c=q)
        if not (Qclear == Q and rclear == q * r % Q):
            raise AssertionError('Qclear == Q and rclear == q * r % Q')
        cleared_gs = [(a, q * b) for a, b in gs]
        dc = fixed_divisor(cleared_gs, rclear, Qclear)
        if not dc == d:
            raise AssertionError('dc == d')
        if not qvalue(cleared_gs, q * z) == q * q * actual:
            raise AssertionError('qvalue(cleared_gs, q * z) == q * q * actual')
        if not norm((q * q * actual).numerator, (q * q * actual).denominator) >= 1:
            raise AssertionError('norm((q * q * actual).numerator, (q * q * actual).denominator) >= 1')
        lifted = L = int(rec['clearing'])
        raw_cost = 4 * sum(map(int, rec['integer_coefficients']))
        result = dict(name=rec['name'], rotation=cut, shortcut_rotation=short_cut, pairs=[inds for inds, _ in mapped], normalized_affine_rows=[[str(a), str(b)] for a, b in gs], full_window=[left, right], symmetric_padding=pad, root_class=[str(r), str(Q)], modulus_bits=Q.bit_length(), quadratic_fixed_native_divisor=str(d), native_clearing=str(lifted), raw_monomial_l1=str(raw_cost), raw_l1_bits=raw_cost.bit_length(), unnormalized_divisor=str(L * L * d), bounds=bounds, clearing=dict(q=str(q), class_root=str(rclear), unchanged_normalized_native_divisor=str(dc), height_multiplier=str(q * q), native_floor=True))
        out.append(result)
        print(rec['name'], 'window', [left, right], 'Q bits', Q.bit_length(), 'divisor', d, 'bounds', [(b['bins'], float(F(b['ratio']))) for b in bounds], flush=True)
    (HERE / 'paid_squares.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
