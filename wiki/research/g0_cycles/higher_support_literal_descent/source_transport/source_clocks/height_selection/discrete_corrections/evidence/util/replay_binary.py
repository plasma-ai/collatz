"""Recompute binary-constructor certificates using scalar cyclic composition.

This does not use a matrix inverse and does not validate finite nonexistence
counts. It checks every accepted literal target and every before-decoding rank
inequality, including full conductor, source-only base formula, and the seam.
"""

import json
from fractions import Fraction

from check_arithmetic import need

from output_paths import OUTPUT_DIR as OUT


def clock_states(e, f, m, b):
    k = len(e)
    D = 2 ** sum(e) - m**k
    out = []
    for i in range(k):
        s, c = 0, 0
        for j in range(k):
            c += m ** (k - 1 - j) * 2**s * f[(i + j) % k]
            s += e[(i + j) % k]
        out.append(Fraction(b * c, D))
    return out


def main():
    records = json.loads((OUT / 'binary_constructor.json').read_text())
    n = 0
    root_certificate = None
    for r in records:
        if 'rank' not in r:
            continue
        e, m, b, Q = r['source'], r['m'], r['b'], r['Q']
        k, a = len(e), sum(e)
        source = clock_states(e, [1] * k, m, b)
        need(source == list(map(Fraction, r['source_values'])), 'source phases')
        # Rebuild each source rotation height, then its indicated order statistic.
        s = [0]
        for ee in e * 2:
            s.append(s[-1] + ee)
        raw = []
        for i in range(k):
            vals = sorted(s[i + j] - s[i] - (j * a // k) for j in r['support'])
            raw.append(vals[r['order_rank_zero_based']])
        p = [v - min(raw) + 1 for v in raw]
        need(p == r['base_height'], 'source-only base formula')
        z = r['binary_drop']
        need(set(z) <= {0, 1}, 'binary drop')
        h = [p[i] - z[i] for i in range(k)]
        need(h == r['target_height'], 'target heights')
        v = [e[i] + h[(i + 1) % k] - h[i] for i in range(k)]
        need(min(v) >= 1, 'all positive exponents')
        q = [2**hh for hh in h]
        R = clock_states(e, q, m, b)
        need(
            all(R[i] < max(source) * q[i] for i in range(k)),
            'exact all-phase rank before decoding',
        )
        yy = [R[i] / q[i] for i in range(k)]
        short = r['target_word']
        recorded = list(map(Fraction, r['target_values']))
        need(yy == recorded * (k // len(recorded)), 'primitive target presentation')
        need(v == short * (k // len(short)), 'primitive word presentation')
        need(all(y > 0 and Q % y.denominator == 0 for y in yy), 'full target admission')
        for i, y in enumerate(yy):
            t = m * Q * y + b * Q
            need(t.denominator == 1, 'integer numerator')
            t = int(t)
            ee = (t & -t).bit_length() - 1
            need(
                ee == v[i] and Fraction(t, 2**ee) == Q * yy[(i + 1) % k],
                'exact valuation, edge and seam',
            )
        need(
            2 * r['base_carry'] - r['defect_sum']
            == 2 * sum(m ** (k - 1 - i) * 2 ** s[i] * q[i] for i in range(k)),
            'binary carry identity',
        )
        n += 1
        if r['name'] == 'retainedQ13':
            coefficients = {7: -1098441, 11: 8116038, 13: -7015605, 14: -1586}
            root = sum(c * source[j] for j, c in coefficients.items()) / 64
            need(
                root == recorded[0] == Fraction(179, 13), 'four original source phases'
            )
            root_certificate = {
                'coefficients_numerator': coefficients,
                'common_denominator': 64,
                'root': str(root),
                'source_denominator': source[0].denominator,
                'target_denominator': root.denominator,
            }
    need(n == 4, 'four accepted construction records')
    out = {'replayed_literal_returns': n, 'retained_four_phase_root': root_certificate}
    (OUT / 'replay_binary.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
