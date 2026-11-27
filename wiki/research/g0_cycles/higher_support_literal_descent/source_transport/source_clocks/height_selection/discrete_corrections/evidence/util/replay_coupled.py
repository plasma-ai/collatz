"""Scalar replay of the accepted two-level returns and negative controls."""

import json
from fractions import Fraction

from check_arithmetic import need
from lattice_envelope import actual_word, columns, normalize, primitive_root
from integral_relaxation import weights
from replay_binary import clock_states

from output_paths import OUTPUT_DIR as OUT


def main():
    accepted = []
    four_phase = None
    for rec in json.loads((OUT / 'coupled_levels.json').read_text()):
        if 'rank' not in rec:
            continue
        e, m, b, Q = tuple(rec['source']), rec['m'], rec['b'], rec['Q']
        k, H = len(e), columns(e)
        raw = normalize(tuple(min(H[j][i] for j in rec['support']) for i in range(k)))
        p = [a + 2 for a in raw]
        need(p == rec['base'], 'source-only minimum base')
        t = rec['drop']
        need(all(a in (0, 1, 2) for a in t), 'two exact binary layers')
        h = [p[i] - t[i] for i in range(k)]
        q = [2**a for a in h]
        source = clock_states(e, [1] * k, m, b)
        R = clock_states(e, q, m, b)
        need(
            all(R[i] < max(source) * q[i] for i in range(k)),
            'all phase rank before decoding',
        )
        y = [R[i] / q[i] for i in range(k)]
        v = tuple(e[i] + h[(i + 1) % k] - h[i] for i in range(k))
        short = primitive_root(v)
        need(short == tuple(rec['word']), 'primitive target word')
        need(
            y == list(map(Fraction, rec['values'])) * (k // len(short)), 'target values'
        )
        need(
            all(a > 0 and Q % a.denominator == 0 for a in y), 'positive final admission'
        )
        for i in range(k):
            yy = Q * y[i]
            need(
                yy.denominator == 1 and yy.numerator % 2 == 1,
                'odd numerator at target conductor',
            )
            value = int(m * yy + b * Q)
            ee = (value & -value).bit_length() - 1
            need(
                ee == v[i] and Fraction(value, 2**ee) == Q * y[(i + 1) % k],
                'valuation, edge and seam',
            )
        C = sum(a * z for a, z in zip(weights(e, m), q))
        need(
            4 * rec['base_carry'] - rec['loss_carry'] == 4 * C, 'joint correction carry'
        )
        need(C % rec['modulus'] == 0, 'full admitted determinant')
        accepted.append(
            {
                'name': rec['name'],
                'support': rec['support'],
                'rank': rec['rank'],
                'carry': C,
                'stages': [
                    {
                        key: row[key]
                        for key in ('level', 'carry_residue', 'maximum', 'denominator')
                    }
                    for row in rec['stages']
                ],
            }
        )
        if rec['name'] == 'retainedQ13':
            root = (
                -13561 * source[7]
                + 100198 * source[11]
                - 86610 * source[13]
                - 26 * source[14]
            )
            need(root == Fraction(131, 13) and root in y, 'four original source phases')
            four_phase = {
                'root': str(root),
                'target_phase': y.index(root),
                'coefficients': {7: -13561, 11: 100198, 13: -86610, 14: -26},
                'source_conductor': source[0].denominator,
                'final_conductor': y[0].denominator,
            }
    need(len(accepted) == 4, 'four accepted returns')
    negative = []
    for root in (1, 5, 17):
        e = actual_word(root, 3, -1)
        positive = clock_states(e, [1] * len(e), 3, -1)
        yy = clock_states(e, [1] * len(e), 3, 1)
        need(yy == [-a for a in positive], 'exact sign conjugacy')
        for i in range(len(e)):
            need(
                3 * yy[i] + 1 == 2 ** e[i] * yy[(i + 1) % len(e)],
                'negative literal rows and seam',
            )
        negative.append(
            {
                'root': -root,
                'word': e,
                'values': list(map(str, yy)),
                'positive_inverse_hypothesis': False,
            }
        )
    out = {
        'accepted': accepted,
        'four_original_phase_root': four_phase,
        'negative_controls': negative,
    }
    (OUT / 'replay_coupled.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
