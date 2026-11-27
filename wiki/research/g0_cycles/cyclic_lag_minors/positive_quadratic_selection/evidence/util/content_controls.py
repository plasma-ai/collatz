"""Closing-content check and actual large ordinary local models for the quadratic stencil."""
from fractions import Fraction as F
from math import gcd
import json
from weighted_squares import source_rows, ceil
from paid_squares import root_class, rows
from square_selector import HERE, labels, norm

def main():
    out = []
    for rec in json.loads((HERE / 'square_selector.json').read_text()):
        if rec['name'] not in ('original 306', 'modified 306'):
            continue
        D, ns = labels(rec['word'])
        h = gcd(D, ns[0])
        a, b = [p['normalized_numerator'] for p in rec['selection'][:2]]
        g = gcd(a, b)
        if not (g % h == 0 and 19 * h % g == 0):
            raise AssertionError('g % h == 0 and 19 * h % g == 0')
        bits, gs, inds, ep, I, z = source_rows(rec['word'], 3, 1, rec['selection'][:2])
        det = gs[0][0] * gs[1][1] - gs[1][0] * gs[0][1]
        if not det == F(57, 2 ** 32):
            raise AssertionError('det == F(57, 2 ** 32)')
        left, right = (-16, 33)
        r, Q = root_class(bits, left, right)
        k = max(0, ceil(F(2 ** 71 + 1 - r, Q)))
        n = r + k * Q
        if not (n > 2 ** 71 and (n - r) % Q == 0):
            raise AssertionError('n > 2 ** 71 and (n - r) % Q == 0')
        local = rows(bits, list(range(left, right + 1)))
        states = {i: aa * n + bb for i, (aa, bb) in local.items()}
        if not all((x.denominator == 1 and x > 0 for x in states.values())):
            raise AssertionError('all((x.denominator == 1 and x > 0 for x in states.values()))')
        if not all((int(states[i]) % 2 == bits[i % len(bits)] for i in range(left, right))):
            raise AssertionError('all((int(states[i]) % 2 == bits[i % len(bits)] for i in range(left, right)))')
        values = [aa * n + bb for aa, bb in gs]
        if not all((x.denominator == 1 and x != 0 for x in values)):
            raise AssertionError('all((x.denominator == 1 and x != 0 for x in values))')
        weights = (1, 2) if rec['name'] == 'original 306' else (77, 1)
        P = sum((c * x * x for c, x in zip(weights, values)))
        if not (P.denominator == 1 and norm(P.numerator, 1) >= 1):
            raise AssertionError('P.denominator == 1 and norm(P.numerator, 1) >= 1')
        result = dict(name=rec['name'], closing_content=str(h), gap_content=str(g), relative_content=g // h, determinant=str(det), local_window=[left, right], ordinary_start=str(n), all_local_states_distinct=len(set(states.values())) == len(states), actual_local_minimum_is_root=min(states.values()) == n, local_native_norm=str(norm(P.numerator, 1)), scope='actual positive ordinary local path; no closing seam is asserted')
        out.append(result)
        print(rec['name'], 'g/h', g // h, 'large ordinary n', n, 'local minimum', result['actual_local_minimum_is_root'], 'distinct', result['all_local_states_distinct'], flush=True)
    (HERE / 'content_controls.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
