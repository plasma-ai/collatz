"""First-discrepancy Hankel identity and paid fixed-source normal-order gaps.

Exhaust all length-12 binary words for the determinant identity. Test
ordinary repetitions on complete native finite histories, including long
recurrence prefixes followed by a defect and the genuine q=2 controls.
"""

import itertools
import json
import random
from pathlib import Path
from . import bordered_carries as bc
from .checks import require


def solve(H, rhs=None):
    n = len(H)
    if n == 0:
        return []
    rows = [
        sum((int(v) % 2 << j for j, v in enumerate(row)))
        | (rhs[i] % 2 << n if rhs is not None else 0)
        for i, row in enumerate(H)
    ]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i] >> j & 1), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = (rows[pivot], rows[j])
        for i in range(n):
            if i != j and rows[i] >> j & 1:
                rows[i] ^= rows[j]
    return [row >> n & 1 for row in rows]


def hankel(word, d):
    return [[word[i + j] for j in range(d)] for i in range(d)]


def recurrence(word, d):
    return solve(hankel(word, d), word[d : 2 * d])


def failure(word, coeff):
    d = len(coeff)
    return next(
        (
            k
            for k in range(2 * d, len(word))
            if word[k] != sum((coeff[i] * word[k - d + i] for i in range(d))) % 2
        ),
        None,
    )


def gap_check(word, d):
    coeff = recurrence(word, d)
    if coeff is None:
        return None
    k = failure(word, coeff)
    if k is None:
        return None
    D = k - d + 1
    extension = max(0, 2 * D - len(word))
    for fill in [0, 1]:
        full = word + [fill] * extension
        require(
            solve(hankel(full, D)) is not None, 'solve(hankel(full, D)) is not None'
        )
        require(
            all((solve(hankel(full, j)) is None for j in range(d + 1, D))),
            'all((solve(hankel(full, j)) is None for j in range(d + 1, D)))',
        )
    return (coeff, k, D)


def repeat_check(es, ys, p, q, s, d, k, coeff):
    z = es[s + 1 :]
    require(
        all(
            (
                z[j] == sum((coeff[i] * z[j - d + i] for i in range(d))) % 2
                for j in range(d, k)
            )
        ),
        'all((z[j] == sum((coeff[i] * z[j - d + i] for i in range(d))) % 2 for j in range(d, k)))',
    )
    if k < d + 2**d:
        return None
    states = {}
    for b in range(2**d + 1):
        state = tuple(z[b : b + d])
        require(len(state) == d, 'len(state) == d')
        if state in states:
            a = states[state]
            length = k - b
            require(
                z[a : a + length] == z[b : b + length],
                'z[a:a + length] == z[b:b + length]',
            )
            aa, bb = (s + 1 + a, s + 1 + b)
            diff = ys[bb] - ys[aa]
            require(
                diff > 0 and diff % q**length == 0,
                'diff > 0 and diff % q ** length == 0',
            )
            require(q**length <= diff, 'q ** length <= diff')
            require(
                diff * q**bb < (ys[0] + 1) * p**bb,
                'diff * q ** bb < (ys[0] + 1) * p ** bb',
            )
            require(
                q ** (k + s + 1) < (ys[0] + 1) * p ** (s + 1 + b),
                'q ** (k + s + 1) < (ys[0] + 1) * p ** (s + 1 + b)',
            )
            return {'a': a, 'b': b, 'repeat_length': length, 'difference': str(diff)}
        states[state] = b
    raise AssertionError('finite-state repetition missing')


def main():
    counts = {
        'binary_words': 0,
        'first_discrepancy_identities': 0,
        'paid_repetition_checks': 0,
        'source_windows': 0,
    }
    for word in itertools.product(range(2), repeat=12):
        w = list(word)
        counts['binary_words'] += 1
        for d in range(1, 6):
            if gap_check(w, d) is not None:
                counts['first_discrepancy_identities'] += 1
    rng = random.Random(11293)
    L = 81
    families = [
        ('random', [rng.randrange(2) for _ in range(L)]),
        ('thue', [i.bit_count() % 2 for i in range(L)]),
        ('constant_defect', [1] * 35 + [0] + [1] * (L - 36)),
        ('period3_defect', [i % 3 != 2 for i in range(L)]),
    ]
    families[-1][1][37] ^= 1
    records = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for name, word in families:
            es = list(map(int, word))
            ys = bc.lift(es, p, q, c0)
            for s in [0, 3, 7]:
                z = es[s + 1 :]
                for d in range(1, 16):
                    result = gap_check(z, d)
                    if result is None:
                        continue
                    coeff, k, D = result
                    counts['source_windows'] += 1
                    rep = repeat_check(es, ys, p, q, s, d, k, coeff)
                    if rep:
                        counts['paid_repetition_checks'] += 1
                    records.append(
                        {
                            'p': p,
                            'q': q,
                            'family': name,
                            'y0': str(ys[0]),
                            'shift': s,
                            'd': d,
                            'first_discrepancy': k,
                            'next_odd_order': D,
                            'recurrence': coeff,
                            'repeat': rep,
                        }
                    )
    for y0 in [1, 4097]:
        es = []
        ys = [y0]
        for _ in range(201):
            es.append(ys[-1] % 2)
            ys.append((3 * ys[-1] + es[-1]) // 2)
        for s in [0, 3, 7]:
            z = es[s + 1 :]
            for d in range(1, 30):
                result = gap_check(z, d)
                if result is None:
                    continue
                coeff, k, D = result
                counts['source_windows'] += 1
                rep = repeat_check(es, ys, 3, 2, s, d, k, coeff)
                if rep:
                    counts['paid_repetition_checks'] += 1
                records.append(
                    {
                        'p': 3,
                        'q': 2,
                        'family': 'infinite_q2',
                        'y0': str(y0),
                        'shift': s,
                        'd': d,
                        'first_discrepancy': k,
                        'next_odd_order': D,
                        'recurrence': coeff,
                        'repeat': rep,
                    }
                )
    for record in records:
        B = int(record['y0']).bit_length()
        bound = 2 ** (record['d'] + 1) + B + record['shift'] + 2
        require(
            record['next_odd_order'] <= bound,
            'explicit unchanged-source next-order bound',
        )
    (Path(__file__).resolve().parents[1] / 'output/normal_gaps.json').write_text(
        json.dumps({'counts': counts, 'records': records}, indent=2) + '\n'
    )
    print(counts, flush=True)
    require(
        counts
        == {
            'binary_words': 4096,
            'first_discrepancy_identities': 9558,
            'paid_repetition_checks': 27,
            'source_windows': 254,
        },
        'complete normal-gap finite domains',
    )


if __name__ == '__main__':
    main()
