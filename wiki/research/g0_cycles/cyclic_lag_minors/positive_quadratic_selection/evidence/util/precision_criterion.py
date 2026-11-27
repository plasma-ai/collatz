"""Exact unbounded-precision criterion for a fixed positive two-square cone.

The criterion uses the actual rational gap content; it is a pointwise theorem,
not a proof of the ordinary-source content inequality required uniformly.
"""
from fractions import Fraction as F
from math import gcd, lcm, log2
import json
from weighted_squares import source_rows
from paid_squares import root_class
from square_selector import HERE, normalized_pairs, controls, labels

def minimax(A, B, endpoints):
    lines = [(aa / F(A) - bb / F(B), bb / F(B)) for aa, bb in endpoints]
    choices = [F(0), F(1)]
    if lines[0][0] != lines[1][0]:
        s = (lines[1][1] - lines[0][1]) / (lines[0][0] - lines[1][0])
        if 0 <= s <= 1:
            choices.append(s)
    value = lambda s: max((a * s + b for a, b in lines))
    s = min(choices, key=value)
    return (value(s), s, value)

def eventual(A, B, endpoints, prime=3):
    rho, sstar, value = minimax(A, B, endpoints)
    if rho >= 1:
        return dict(feasible=False, rho=str(rho))
    s = F(1, 2)
    while value(s) >= 1:
        s = (s + sstar) / 2
    if not 0 < s < 1:
        raise AssertionError('0 < s < 1')
    rho0 = value(s)
    x = s / A
    y = (1 - s) / B
    T = max(F(B, 2) / x, F(A, 2) / y, *(F(aa * B + bb * A, 2) / (1 - rho0) for aa, bb in endpoints))
    t = 0
    m = 1
    while m <= T:
        t += 1
        m *= prime
    residue = m * pow(A, -1, B) % B if B > 1 else 0
    rounded = (m * x - residue) / B + F(1, 2)
    k = rounded.numerator // rounded.denominator
    u = residue + k * B
    v = (m - A * u) // B
    if not (u > 0 and v > 0 and (A * u + B * v == m)):
        raise AssertionError('u > 0 and v > 0 and (A * u + B * v == m)')
    if not abs(F(u) - m * x) <= F(B, 2):
        raise AssertionError('abs(F(u) - m * x) <= F(B, 2)')
    if not abs(F(v) - m * y) <= F(A, 2):
        raise AssertionError('abs(F(v) - m * y) <= F(A, 2)')
    H = max((aa * u + bb * v for aa, bb in endpoints))
    if not H < m:
        raise AssertionError('H < m')
    return dict(feasible=True, rho=str(rho), interior_s=str(s), interior_rho=str(rho0), threshold=str(T), t=t, modulus=str(m), weights=[str(u), str(v)], weight_bits=[u.bit_length(), v.bit_length()], paid_ratio=str(H / m))

def linear_original(rec):
    bits, gs, inds, ep, I, z = source_rows(rec['word'], 3, 1, rec['selection'][:2])
    left, right = (-16, 32)
    r, Q = root_class(bits, left, right)
    a, b = [alpha * r + beta for alpha, beta in gs]
    if not a.denominator == b.denominator == 1:
        raise AssertionError('a.denominator == b.denominator == 1')
    epsilon = next((e for e in (-1, 1) if (int(a) + e * 5 * int(b)) % 27 == 0))
    ff = [tuple(((-5 * gs[0][j] + 2 * epsilon * gs[1][j]) / 27 for j in (0, 1))), tuple(((-epsilon * gs[0][j] - 5 * gs[1][j]) / 27 for j in (0, 1)))]
    for alpha, beta in ff:
        if not (alpha * r + beta).denominator == (alpha * Q).denominator == 1:
            raise AssertionError('(alpha * r + beta).denominator == (alpha * Q).denominator == 1')
    heights = [max((abs(alpha * x + beta) for x in I)) for alpha, beta in ff]
    if not all((H < 1 for H in heights)):
        raise AssertionError('all((H < 1 for H in heights))')
    for x in [*I, z, F(r), F(r + Q)]:
        old = [alpha * x + beta for alpha, beta in gs]
        new = [alpha * x + beta for alpha, beta in ff]
        if not old[0] ** 2 + 2 * old[1] ** 2 == 27 * (new[0] ** 2 + 2 * new[1] ** 2):
            raise AssertionError('old[0] ** 2 + 2 * old[1] ** 2 == 27 * (new[0] ** 2 + 2 * new[1] ** 2)')
    return dict(epsilon=epsilon, rows=[[str(a), str(b)] for a, b in ff], paid_heights=list(map(str, heights)), window=[left, right], native_linear_clearing=27 * 65536, coefficients_in_two_gaps=[[-5, 64 * epsilon], [-epsilon, -160]])

def main():
    sources = []
    data = json.loads((HERE / 'square_selector.json').read_text())
    for rec in data:
        if rec['name'] not in ('original 306', 'modified 306'):
            continue
        bits, gs, inds, ep, I, z = source_rows(rec['word'], 3, 1, rec['selection'][:2])
        a, b = [p['normalized_numerator'] for p in rec['selection'][:2]]
        g = gcd(a, b)
        A = (a // g) ** 2
        B = (b // g) ** 2
        D = abs(int(rec['D']))
        result = eventual(A, B, ep)
        if not result['feasible']:
            raise AssertionError("result['feasible']")
        m = int(result['modulus'])
        u, v = map(int, result['weights'])
        baseL, baseR = (-16, 33)
        left = baseL
        odd = 0
        while odd < result['t']:
            left -= 1
            odd += bits[left % len(bits)]
        r, Q = root_class(bits, left, baseR)
        for aa, bb in gs:
            if not (aa * r + bb).denominator == (aa * Q).denominator == 1:
                raise AssertionError('(aa * r + bb).denominator == (aa * Q).denominator == 1')
            if not int(aa * Q) % m == 0:
                raise AssertionError('int(aa * Q) % m == 0')
        for j in range(3):
            P = sum((k * (aa * (r + j * Q) + bb) ** 2 for k, (aa, bb) in zip((u, v), gs)))
            if not (P.denominator == 1 and P.numerator % m == 0):
                raise AssertionError('P.denominator == 1 and P.numerator % m == 0')
        L = lcm(*(p['normalization'] for p in rec['selection'][:2]))
        raw = [k * (L // p['normalization']) ** 2 for k, p in zip((u, v), rec['selection'][:2])]
        cost = 4 * sum(raw)
        result.update(name=rec['name'], primitive_gap_content=str(F(g, D)), g=str(g), A=str(A), B=str(B), full_window=[left, baseR], Q_bits=Q.bit_length(), class_root=str(r), class_modulus=str(Q), native_clearing=str(L), raw_coefficients=list(map(str, raw)), raw_monomial_l1=str(cost), raw_monomial_l1_bits=cost.bit_length(), raw_native_divisor=str(L * L * m))
        sources.append(result)
        rho = F(result['rho'])
        print(rec['name'], 'rho log2', log2(rho.numerator) - log2(rho.denominator), 'eventual t', result['t'], 'weight bits', result['weight_bits'], 'window', [left, baseR], flush=True)
    native = []
    for name, w, mu, c in controls():
        D, pairs, ns = normalized_pairs(w, mu, c)
        if not pairs:
            continue
        pair = pairs[:2] if len(pairs) > 1 else [pairs[0], pairs[0]]
        bits, gs, inds, ep, I, z = source_rows(w, mu, c, pair, ordinary=True)
        a, b = [p['normalized_numerator'] for p in pair]
        g = gcd(a, b)
        rho, s, value = minimax((a // g) ** 2, (b // g) ** 2, ep)
        if not (g % abs(D) == 0 and rho >= F(g * g, D * D) >= 1):
            raise AssertionError('g % abs(D) == 0 and rho >= F(g * g, D * D) >= 1')
        native.append(dict(name=name, mu=mu, rho=str(rho), native_gap_content=str(F(g, abs(D))), all_precisions_rejected=True))
    linear = linear_original(next((r for r in data if r['name'] == 'original 306')))
    print('original linear repair signs', linear['epsilon'], 'paid heights', list(map(lambda s: float(F(s)), linear['paid_heights'])), flush=True)
    rho, _, _ = minimax(1, 1, [(F(0), F(1, 36)), (F(36), F(49, 36))])
    if not rho == F(49, 36) > 1:
        raise AssertionError('rho == F(49, 36) > 1')
    out = dict(sources=sources, controls=native, linear_repair=linear, wide_interval=dict(root='1/5', forms=['X', '(X+1)/6'], interval=[0, 6], rho=str(rho)))
    (HERE / 'precision_criterion.json').write_text(json.dumps(out, indent=2) + '\n')
    print('31 controls reject every precision; wide-interval countermodel checked', flush=True)
if __name__ == '__main__':
    main()
