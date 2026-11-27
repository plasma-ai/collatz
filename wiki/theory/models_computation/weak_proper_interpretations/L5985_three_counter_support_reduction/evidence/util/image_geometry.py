"""Exact finite geometry of the residual Boolean products; no rate conclusion."""

import json

from runtime import P

rows = json.loads((P / 'face_shapes.json').read_text())['remaining']


def step(Q, b, A):
    return sum(
        (bool(s & A) if b == 0 or i != 0 else s & A == s) << i
        for i, s in enumerate(Q[b])
    )


def relations(I):
    M = I - {0, 7}
    return sum(a != b and a & b == a for a in M for b in M)


counts = {}
out = []
for row in rows:
    Q = row['profile']
    start = frozenset(row['minimum_image'])
    todo = [start]
    words = {start: tuple(row['reset_word'])}
    for I in todo:
        for b in (0, 1):
            J = frozenset(step(Q, b, a) for a in I)
            if len(J) != len(start):
                raise RuntimeError('rank was not minimal')
            if J not in words:
                words[J] = words[I] + (b,)
                todo.append(J)
    best = max(todo, key=relations)
    middle = best - {0, 7}
    key = f'rank{len(best)}_relations{relations(best)}'
    if len(best) == 4 and relations(best) == 0:
        a, b = middle
        key += '_complement' if a ^ b == 7 else '_noncomplement'
    counts[key] = counts.get(key, 0) + 1
    out.append(
        dict(
            profile=Q,
            image=sorted(best),
            word=words[best],
            phase_images=[sorted(a) for a in todo],
            kind=key,
        )
    )

(P / 'image_geometry.json').write_text(
    json.dumps({'counts': counts, 'rows': out}, indent=2) + '\n'
)
print(json.dumps(counts, indent=2))
