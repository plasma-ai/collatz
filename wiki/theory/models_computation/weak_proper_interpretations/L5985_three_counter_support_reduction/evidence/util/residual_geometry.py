"""First test of a two-lane representation of the surviving diamond images."""

from collections import Counter
from itertools import permutations
import json

from runtime import P

rows = json.loads((P / 'fixed_chain_checks.json').read_text())['remaining']


def boolean(Q, b, T):
    return sum(
        (bool(s & T) if b == 0 or i != 0 else s & T == s) << i
        for i, s in enumerate(Q[b])
    )


def zero(Q, w, x):
    for b in w:
        x = [
            (min if (b, i) == (1, 0) else max)(
                x[j] for j in range(3) if Q[b][i] >> j & 1
            )
            for i in range(3)
        ]
    return x


def embedding(A, B, x, y):
    out = []
    for i in range(3):
        a, b = bool(A >> i & 1), bool(B >> i & 1)
        out.append(max(x, y) if a and b else x if a else y if b else min(x, y))
    return out


counts = Counter()
examples = {}
records = []
for row in rows:
    Q = row['profile']
    if len(row['image']) == 4:
        A, B = [t for t in row['image'] if t not in (0, 7)]
        if A & B in (A, B):
            raise RuntimeError('chain survived')
        i = next(i for i in range(3) if A >> i & 1 and not B >> i & 1)
        j = next(j for j in range(3) if B >> j & 1 and not A >> j & 1)
        for x in permutations((0, 10, 20)):
            y = zero(Q, row['word'], list(x))
            if y != embedding(A, B, y[i], y[j]):
                raise RuntimeError('diamond embedding failure')
            counts['exact_diamond_embeddings'] += 1
        pairs = [(A, B)]
        seen = {(A, B)}
        for a, b in pairs:
            for digit in (0, 1):
                nxt = (boolean(Q, digit, a), boolean(Q, digit, b))
                if nxt[0] & nxt[1] in nxt or 0 in nxt or 7 in nxt:
                    raise RuntimeError('diamond cuts collapsed or became ordered')
                if nxt not in seen:
                    pairs.append(nxt)
                    seen.add(nxt)
        reversed_reachable = (B, A) in seen
        counts[
            'diamond_orientation_reversal'
            if reversed_reachable
            else 'diamond_no_orientation_reversal'
        ] += 1
        records.append(
            dict(
                profile=Q,
                image=row['image'],
                word=row['word'],
                ordered_pair_states=pairs,
                reversed_pair_reachable=reversed_reachable,
            )
        )
        examples.setdefault(
            row['kind'], dict(profile=Q, image=row['image'], word=row['word'])
        )
    else:
        candidates = [
            (x, zero(Q, row['word'], list(x))) for x in permutations((0, 10, 20))
        ]
        witness = next(((x, y) for x, y in candidates if len(set(y)) == 3), None)
        if witness is not None:
            counts['rank_five_three_level_witnesses'] += 1
            examples.setdefault(
                'rank_five_three_levels',
                dict(
                    profile=Q,
                    image=row['image'],
                    word=row['word'],
                    input=witness[0],
                    output=witness[1],
                ),
            )
out = dict(
    counts=dict(counts),
    examples=examples,
    records=records,
    scope='Exact zero-weight image geometry; no weighted two-lane rate law or Collatz certificate is asserted.',
)
(P / 'residual_geometry.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({k: v for k, v in out.items() if k != 'records'}, indent=2))
