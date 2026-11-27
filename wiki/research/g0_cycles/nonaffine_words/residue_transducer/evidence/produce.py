"""Deterministic source-only residue search and optional normalization census.

Run from the repository root with uv run --no-sync python <this path>.
--mode residue reproduces the six retained search inputs, without their targets.
--mode normalization checks all stated small cells. Writes proposals to output/.
The separate main.py checks retained certificates; this program is discovery.
"""

import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

from util.model import (
    canonical,
    cmax,
    compositions,
    gauge,
    normalize,
    require,
    verify,
)


def search(word, m, d, p, q, bound):
    X, P, clock, Z = gauge(word, m, d)
    k, maximum = len(word), max(X)
    choices = []
    for z in Z:
        x = p * z
        residue = x.numerator * pow(x.denominator, -1, q) % q
        choices.append(range(-bound + (residue + bound) % q, bound + 1, q))
    allowed, layers = list(map(set, choices)), []
    for j in range(k):
        n, row = (j + 1) % k, []
        limit = (abs(p * d * P[j]) + m * bound + clock[j] * bound) // (q * abs(d))
        for r in choices[j]:
            pp = 1
            while pp <= limit:
                numerator = p * d * P[j] + m * r - q * d * pp
                if numerator % clock[j] == 0:
                    rn = numerator // clock[j]
                    if rn in allowed[n] and 0 < (p * Z[j] - r) / (q * pp) < maximum:
                        row.append((r, rn, pp))
                pp *= 2
        layers.append(row)
    if not all(layers):
        return None
    shift = min(range(k), key=lambda j: len(layers[j]))
    layers = layers[shift:] + layers[:shift]
    aa = clock[shift:] + clock[:shift]
    by_start = []
    for row in layers:
        index = {}
        for edge in row:
            index.setdefault(edge[0], []).append(edge)
        by_start.append(index)
    for first in layers[0]:
        states = {(first[1], first[2]): (first,)}
        for j in range(1, k):
            following = {}
            for (r, prev), path in states.items():
                for edge in by_start[j].get(r, ()):
                    if aa[j - 1] * edge[2] >= 2 * prev:
                        following.setdefault((edge[1], edge[2]), path + (edge,))
            states = following
        for (last, prev), path in states.items():
            if last != first[0] or aa[-1] * first[2] < 2 * prev:
                continue
            if shift:
                path = path[-shift:] + path[:-shift]
            r, pp = tuple(e[0] for e in path), tuple(e[2] for e in path)
            target = tuple(
                clock[j].bit_length()
                - 1
                + pp[(j + 1) % k].bit_length()
                - pp[j].bit_length()
                for j in range(k)
            )
            Y = tuple((p * Z[j] - r[j]) / (q * pp[j]) for j in range(k))
            record = dict(
                source=word,
                target=target,
                m=m,
                d=d,
                p=p,
                q=q,
                B=bound,
                P=P,
                a=clock,
                P_target=pp,
                defect=r,
                X=tuple(map(str, X)),
                Y=tuple(map(str, Y)),
            )
            verify(record)
            return record
    return None


def residue_cases():
    high = (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2)
    prime = (1,) * 12 + (2, 3, 7)
    cases = (
        ('five13', (1, 1, 5), 5, 1, 1, 2, 3),
        ('binary8_p7', (1, 1, 2, 2, 1, 2, 2, 2), 3, 1, 7, 8, 63),
        ('p186793', prime, 3, 1, 1, 2, 127),
        ('forcing5_high', high, 3, 1, 1, 2, 483),
        ('p186793_cancel', prime, 3, 1, 186793, 131072, 67108864),
    )
    require(search(high, 3, 1, 1, 2, 482) is None, 'period-17 box at 482 is empty')
    result = {}
    for name, *args in cases:
        record = search(*args)
        require(record is not None, 'retained source-only input must yield a walk')
        result[name] = record
        print(name, record['target'], flush=True)
    record = search(tuple(result['p186793_cancel']['target']), 3, 1, 1, 2, 31)
    require(record is not None, 'second cancellation-chain step')
    result['p_chain_1'] = record
    return result


def normalization_census():
    count = pairs = 0
    for k in range(2, 9):
        for a in range(k + 1, 2 * k):
            D = 2**a - 3**k
            if D <= 0:
                continue
            rows = []
            for w in compositions(a, k):
                X, P, _, _ = gauge(w)
                require(
                    max(P) <= 2 ** (a - k) and max(X) <= Q(cmax(k, a), D),
                    'finite clock and numerator bounds',
                )
                count += 1
                if canonical(w) == w:
                    rows.append((w, X[0].denominator))
            for w, b in rows:
                for f, bt in rows:
                    if b % bt == 0:
                        verify(normalize(w, f), rank=False, normalized=True)
                        pairs += 1
    require((count, pairs) == (7835, 249891), 'complete normalization census scope')
    return dict(rooted_words=count, eligible_necklace_pairs=pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--mode', choices=('residue', 'normalization'), default='residue'
    )
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    result = residue_cases() if args.mode == 'residue' else normalization_census()
    args.outdir.mkdir(parents=True, exist_ok=True)
    path = args.outdir / (args.mode + '.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(path)


if __name__ == '__main__':
    main()
