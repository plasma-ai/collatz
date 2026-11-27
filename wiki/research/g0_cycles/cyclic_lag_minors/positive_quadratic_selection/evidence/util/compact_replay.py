"""Freeze and replay the two compact positive quadratic certificates, including clearing."""
from fractions import Fraction as F
from math import gcd, lcm
import json
from weighted_squares import source_rows
from paid_squares import root_class
from square_selector import HERE, labels, vp, norm

def main():
    out = []
    for rec in json.loads((HERE / 'square_selector.json').read_text()):
        if rec['name'] not in ('original 306', 'modified 306'):
            continue
        weights = (1, 2) if rec['name'] == 'original 306' else (77, 1)
        window = (-16, 32) if rec['name'] == 'original 306' else (-16, 33)
        bits, gs, indices, ep, I, z = source_rows(rec['word'], 3, 1, rec['selection'][:2])
        r, Q = root_class(bits, *window)

        def evaluate(gs, x):
            return sum((k * (a * x + b) ** 2 for k, (a, b) in zip(weights, gs)))

        def divisor(gs, rr):
            vals = [evaluate(gs, rr + j * Q) for j in range(3)]
            if not all((x.denominator == 1 for x in vals)):
                raise AssertionError('all((x.denominator == 1 for x in vals))')
            d = gcd(*(int(x) for x in vals))
            return 2 ** vp(d, 2) * 3 ** vp(d, 3)
        d = divisor(gs, r)
        H = max((evaluate(gs, x) for x in I))
        value = evaluate(gs, z)
        if not 0 < value <= H < d:
            raise AssertionError('0 < value <= H < d')
        q = int(rec['q'])
        rr, QQ = root_class(bits, *window, c=q)
        if not (QQ == Q and rr == q * r % Q):
            raise AssertionError('QQ == Q and rr == q * r % Q')
        gclear = [(a, q * b) for a, b in gs]
        dc = divisor(gclear, rr)
        if not dc == d:
            raise AssertionError('dc == d')
        Hc = max((evaluate(gclear, q * x) for x in I))
        vc = evaluate(gclear, q * z)
        if not (Hc == q * q * H and vc == q * q * value and (vc.denominator == 1)):
            raise AssertionError('Hc == q * q * H and vc == q * q * value and (vc.denominator == 1)')
        if not norm(vc.numerator, 1) >= 1:
            raise AssertionError('norm(vc.numerator, 1) >= 1')
        L = lcm(*(p['normalization'] for p in rec['selection'][:2]))
        coefs = [k * (L // p['normalization']) ** 2 for k, p in zip(weights, rec['selection'][:2])]
        if not L == 2 ** 16:
            raise AssertionError('L == 2 ** 16')
        out.append(dict(name=rec['name'], phases=[338, 344, 353], weights=list(weights), raw_coefficients=coefs, raw_monomial_l1=4 * sum(coefs), normalizing_denominator=str(L * L), window=window, normalized_affine_rows=[[str(a), str(b)] for a, b in gs], interval=list(map(str, I)), class_root=str(r), class_modulus=str(Q), normalized_native_divisor=str(d), raw_native_divisor=str(L * L * d), height_ratio=str(H / d), actual_native_norm=str(norm(value.numerator, value.denominator)), cleared_forcing=str(q), cleared_class_root=str(rr), cleared_divisor_unchanged=True, cleared_height_multiplier=str(q * q), cleared_native_norm=str(norm(vc.numerator, 1))))
        print(rec['name'], 'raw coefficients', coefs, 'divisor', d, 'bound', float(H / d), 'clearing verified', flush=True)
    (HERE / 'compact_replay.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
