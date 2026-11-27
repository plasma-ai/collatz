"""Exact separate replay of the new closed returns and binary rank interface.

The search programs regenerate the files read here. This program verifies
their literal outputs, not the counts or completeness of those searches.
"""

import json
from fractions import Fraction

from sympy import Matrix

from check_arithmetic import need

from output_paths import OUTPUT_DIR as OUT


def rotation_heights(w):
    k, a = len(w), sum(w)
    s = [0]
    for e in w * 2:
        s.append(s[-1] + e)
    return [[s[i + j] - s[i] - (j * a // k) for j in range(k)] for i in range(k)]


def literal(w, m, b, vals):
    vals = list(map(Fraction, vals))
    need(len(w) == len(vals), 'phase count')
    for i, a in enumerate(w):
        x = vals[i]
        need(x.numerator % 2 and x.denominator % 2, 'odd rational state')
        need((m * x + b) == 2**a * vals[(i + 1) % len(w)], 'literal row including seam')
    return vals


def clock_inverse(w, m):
    k = len(w)
    L = Matrix.zeros(k, k)
    for i, e in enumerate(w):
        L[i, i] -= m
        L[i, (i + 1) % k] += 2**e
    return L, L.inv()


def main():
    data = json.loads((OUT / 'window_repair.json').read_text())
    n = 0
    binary = []
    for rec in data:
        e = tuple(rec['source'])
        k, a = len(e), sum(e)
        m, b, Q = rec['m'], rec['b'], rec['q']
        D = 2**a - m**k
        L, Linv = clock_inverse(e, m)
        x = b * Linv * Matrix.ones(k, 1)
        M = max(x)
        H = rotation_heights(e)
        distances = [
            [max(H[i][j] - H[t][j] for j in range(k)) for t in range(k)]
            for i in range(k)
        ]
        for test in rec['tests']:
            for hit in test['hits']:
                v = tuple(hit['word'])
                yy = literal(v, m, b, hit['values'])
                y = Matrix(yy * (k // len(yy)))
                need(all(Q % t.denominator == 0 for t in yy), 'final conductor')
                need((len(yy), max(yy)) < (k, M), 'strict original rank')
                h = hit['height']
                q = Matrix([2**t for t in h])
                r = Matrix([2 ** h[i] * y[i] for i in range(k)])
                need(L * r == b * q, 'closed source clock')
                need(
                    L * (r - x) == b * (q - Matrix.ones(k, 1)),
                    'actual-source forcing difference',
                )
                # Verify exact valuations by ordinary numerator after clearing Q.
                ints = [int(Q * t) for t in yy]
                need(
                    all(Q * t == z for t, z in zip(yy, ints)), 'integral scaled target'
                )
                for i, z in enumerate(ints):
                    t = m * z + b * Q
                    ab = abs(t)
                    val = (ab & -ab).bit_length() - 1
                    need(
                        val == v[i] and t // 2**val == ints[(i + 1) % len(ints)],
                        'actual valuations',
                    )
                n += 1
                if rec['name'] != 'native347':
                    continue
                # Canonical least min-max majorant p of h, then h=p-z.
                p = [max(h[i] - distances[i][j] for i in range(k)) for j in range(k)]
                z = Matrix([p[i] - h[i] for i in range(k)])
                need(set(z) <= {0, 1}, 'one-window repair is binary')
                need(
                    all(
                        p[i] - p[j] <= distances[i][j]
                        for i in range(k)
                        for j in range(k)
                    ),
                    'base in complete min-max class',
                )
                # Shift p and h together if necessary; then q_p/2 integral.
                shift = max(0, 1 - min(p))
                p = [t + shift for t in p]
                hh = [t + shift for t in h]
                qp = Matrix([2**t for t in p])
                B = b * Linv * Matrix.diag(*[t / 2 for t in qp])
                u = b * Linv * qp
                repaired = u - B * z
                need(
                    repaired == Matrix([2 ** hh[i] * y[i] for i in range(k)]),
                    'binary reconstruction',
                )
                margins = [
                    (B * z)[i] - M * qp[i] * z[i] / 2 - u[i] + M * qp[i]
                    for i in range(k)
                ]
                need(all(t > 0 for t in margins), 'strict linear rank inequalities')
                s = 0
                weights = []
                for i, ee in enumerate(e):
                    weights.append(m ** (k - 1 - i) * 2**s)
                    s += ee
                cp = sum(weights[i] * qp[i] for i in range(k))
                defect = sum(weights[i] * qp[i] * z[i] for i in range(k))
                need(
                    (b * Q * (2 * cp - defect)) % abs(D) == 0,
                    'full-D binary congruence',
                )
                need(
                    all(
                        e[i] + p[(i + 1) % k] - p[i] + z[i] - z[(i + 1) % k] >= 1
                        for i in range(k)
                    ),
                    'binary adjacent inequalities',
                )
                binary.append(
                    {
                        'source': e,
                        'source_values': list(map(str, x)),
                        'base_height': p,
                        'target_height': hh,
                        'binary_drop': list(map(int, z)),
                        'base_carry': int(cp),
                        'defect_sum': int(defect),
                        'rank_margins': list(map(str, margins)),
                        'clock_difference': list(map(str, repaired - x)),
                    }
                )
    # Recheck the complete smaller-maximum same-count native census, directly
    # from ordinary starts. No target list is supplied to this enumeration.
    admitted = set()
    for start in range(1, 3397, 2):
        n0 = start
        w = []
        xs = []
        for _ in range(17):
            xs.append(n0)
            t = 3 * n0 + 5
            ee = (t & -t).bit_length() - 1
            n0 = t >> ee
            w.append(ee)
            if n0 == start:
                if len(w) == 17 and sum(w) == 27 and max(xs) < 3397:
                    admitted.add(min(tuple(w[j:] + w[:j]) for j in range(17)))
                break
    need(len(admitted) == 1, 'unique lower native class')
    # The negative 3x+1 controls are checked explicitly by sign conjugation.
    for xs, w in [
        ([-1], (1,)),
        ([-5, -7], (1, 2)),
        ([-17, -25, -37, -55, -41, -61, -91], (1, 1, 1, 2, 1, 1, 4)),
    ]:
        literal(w, 3, 1, xs)
    out = {
        'literal_target_records_replayed': n,
        'unique_lower_native_words': [list(v) for v in admitted],
        'binary_certificates': binary,
        'negative_controls': 'all rows and seams passed',
    }
    (OUT / 'replay_repairs.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        'literal records',
        n,
        'binary rank and full-D certificates',
        len(binary),
        'native census',
        len(admitted),
        flush=True,
    )
    if binary:
        print(
            'binary base',
            binary[0]['base_height'],
            'drop',
            binary[0]['binary_drop'],
            flush=True,
        )
        print(
            'least exact rank margin',
            min(Fraction(t) for t in binary[0]['rank_margins']),
            flush=True,
        )


if __name__ == '__main__':
    main()
