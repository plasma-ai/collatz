"""Optional logarithmic discovery; every reported candidate is rechecked exactly.

Run with --source binary (default), prime, or pair; --biased uses the
source-biased rays. Prints compact carry data to stdout and writes no files.
Floating candidate generation is not an exhaustive feasibility certificate.
"""

import argparse
from math import exp, floor, gcd, log, log1p

from main import BALANCED, BINARY, HIGH, LOW
from util.convolution import Cone, guards, prefixes


def search(word, target, biased=False):
    cone, K = Cone(word), len(word)
    A, H = sum(word), prefixes(target)
    logrho = A * log(2) - K * log(3)
    if logrho <= 0:
        raise ValueError('discovery requires a positive unit-forcing cycle')
    phases = [(H(i) * log(2) - i * log(3)) / logrho for i in range(K)]
    target_order = sorted(range(K), key=lambda i: phases[i] % 1)
    epsilons = (0, 1 / 32, 1 / 8, 1 / 2, 2, 8) if biased else (None,)
    seen, counts, best = set(), {}, None
    for epsilon in epsilons:
        if epsilon is None:
            anchors = [j / K for j in range(K)]
        else:
            anchors = [
                (
                    cone.S(j) * log(2)
                    - j * log(3)
                    + log1p(epsilon * exp(j * A * log(2) / K - cone.S(j) * log(2)))
                )
                / logrho
                for j in range(K)
            ]
        source_order = sorted(range(K), key=lambda j: anchors[j] % 1)
        for rotation in range(K):
            order = target_order[rotation:] + target_order[:rotation]
            perm = [0] * K
            for j, i in zip(source_order, order):
                perm[j] = i
            diffs = [phases[i] - anchors[j] for j, i in enumerate(perm)]
            cuts = sorted({0.0, 1.0} | {(d + 0.5) % 1 for d in diffs})
            for left, right in zip(cuts, cuts[1:]):
                center = (left + right) / 2
                laps = [floor(d - center + 0.5) for d in diffs]
                carries = tuple(
                    j - i + K * n for j, (i, n) in enumerate(zip(perm, laps))
                )
                key = (carries[0] % K, tuple(c - carries[0] for c in carries))
                if key in seen:
                    continue
                seen.add(key)
                shift = -(min(carries) // K) * K
                carries = tuple(c + shift for c in carries)
                beta = cone.solve(target, carries)
                if min(beta) < 0:
                    state = 'negative coefficient'
                elif any(gcd(b.denominator, cone.D) != 1 for b in beta):
                    state = 'nonunit denominator'
                else:
                    cone.admit(target, carries, beta)
                    gap, ordered, _ = guards(word, target, carries, beta)
                    state = (
                        'sorted guard'
                        if gap < 2
                        else 'ordered guard'
                        if ordered < 2
                        else 'unguarded'
                    )
                    if best is None or gap < best[0]:
                        best = (gap, ordered, carries)
                    if gap < 2:
                        print('EXACT ACCEPTED CARRIES', carries)
                        print('EXACT GUARDS', str(gap), str(ordered))
                        return
                counts[state] = counts.get(state, 0) + 1
    print('FINITE DISCOVERY COUNTS', counts)
    if best:
        gap, ordered, carries = best
        print('BEST EXACT CARRIES', carries)
        print('PASSES SORTED / ORDERED GUARD', gap < 2, ordered < 2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--source', choices=('binary', 'prime', 'pair'), default='binary'
    )
    parser.add_argument('--biased', action='store_true')
    args = parser.parse_args()
    word, target = {
        'binary': (BINARY, BALANCED),
        'prime': ((1,) * 12 + (2, 3, 7), (1, 2, 1, 2, 2) * 3),
        'pair': (HIGH, LOW),
    }[args.source]
    search(word, target, args.biased)
