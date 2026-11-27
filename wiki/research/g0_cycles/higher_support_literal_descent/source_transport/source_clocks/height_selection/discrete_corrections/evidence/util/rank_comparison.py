"""Compare the excess-exit rank with primitive period and maximum.

An exact native example separates the two rank consumers.
"""

import json
from fractions import Fraction

from check_arithmetic import cycle, need

from output_paths import OUTPUT_DIR as OUT


def prefix(e):
    out, s = [], 0
    for a in e:
        out.append(2**s)
        s += a
    return out


def main():
    e, forcing = (1, 2, 2), 5
    K, A = len(e), sum(e)
    W = prefix(e)
    source = cycle(e, 3, forcing)
    C = [w * x for w, x in zip(W, source)]
    E = 2 ** (A - K) - 1

    def Y(v):
        return v[1:] + [2**A * v[0]]

    powers, current = [], list(W)
    for j in range(K):
        powers.append([Fraction(a, 2 ** (j + 1)) for a in current])
        current = Y(current)
    H = [sum(row[i] for row in powers) for i in range(K)]
    Z = [10 * H[i] - 2 * Y(H)[i] for i in range(K)]
    Q = [4 * E * C[i] - 6 * forcing * H[i] for i in range(K)]
    need(Z == [6, 30, 72] and Q == [216, 678, 2184], 'exact pole-five data')
    need(
        [Y(Q)[i] - 3 * Q[i] for i in range(K)] == [forcing * z for z in Z],
        'paid cofactor',
    )
    need(Y(Z)[0] > 4 * Z[0], 'old-one binary-cone escape')
    terms = []
    Zsum, Qsum = [0] * K, [0] * K
    for coefficient, word in [(2, (1, 1, 3)), (1, (1, 3, 1)), (3, (3, 1, 1))]:
        T = prefix(word)
        values = cycle(word, 3, forcing)
        need(
            all(x.denominator == 1 and x.numerator % 2 for x in values),
            'full native ordinary admission',
        )
        for i in range(K):
            need(
                3 * values[i] + forcing == 2 ** word[i] * values[(i + 1) % K],
                'literal target and seam',
            )
            Zsum[i] += coefficient * T[i]
            Qsum[i] += coefficient * T[i] * values[i]
        terms.append(
            {
                'coefficient': coefficient,
                'word': word,
                'prefix': T,
                'values': list(map(str, values)),
                'maximum': str(max(values)),
                'excess_exit_rank': [A - K, sum(a > 1 for a in word)],
                'period_maximum_rank': [K, str(max(values))],
            }
        )
    need(Zsum == Z and Qsum == Q, 'exact positive literal mixture')
    all_words = []
    for first in range(1, A - 1):
        for second in range(1, A - first):
            third = A - first - second
            word = (first, second, third)
            vals = cycle(word, 3, forcing)
            need(all(x.denominator == 1 for x in vals), 'whole six-word slice admitted')
            all_words.append({'word': word, 'maximum': str(max(vals))})
    need(
        len(all_words) == 6 and {r['maximum'] for r in all_words} == {'37', '49'},
        'complete same-count maxima',
    )
    out = {
        'source': e,
        'source_values': list(map(str, source)),
        'forcing': forcing,
        'source_excess_exit_rank': [2, 2],
        'source_period_maximum_rank': [3, '37'],
        'H': list(map(str, H)),
        'Z': list(map(str, Z)),
        'Q': list(map(str, Q)),
        'mixture': terms,
        'complete_same_count_slice': all_words,
        'conclusion': 'The supplied rank escape does not imply a lower (odd period, maximum).',
    }
    (OUT / 'rank_comparison.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
