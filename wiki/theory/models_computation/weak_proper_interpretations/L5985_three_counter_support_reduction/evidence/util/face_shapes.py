"""Count order shapes and find exact reset words in the support census."""

from runtime import OUTPUT
import itertools, json


def image(P, b, A):
    return sum(
        (bool(s & A) if b == 0 or i != 0 else (s & A) == s) << i
        for i, s in enumerate(P[b])
    )


def relevant(P):
    R = 1
    while True:
        S = R
        for b in range(2):
            for i in range(3):
                if R >> i & 1:
                    S |= P[b][i]
        if S == R:
            return R
        R = S


def minimum(T, R):
    full = frozenset(a for a in range(8) if a & ~R == 0)
    todo = [full]
    words = {full: ()}
    best = full
    for F in todo:
        if len(F) < len(best):
            best = F
        if len(best) == 2:
            break
        for b in range(2):
            Y = frozenset(T[b][a] & R for a in F)
            if Y not in words:
                words[Y] = words[F] + (b,)
                todo.append(Y)
    return best, words[best]


counts = {}
examples = {}
remaining = []
for z0 in [1, 3, 5, 7]:
    for o0 in [3, 5, 6, 7]:
        for a in itertools.product(range(1, 8), repeat=4):
            P = ((z0, a[0], a[1]), (o0, a[2], a[3]))
            R = relevant(P)
            T = tuple(tuple(image(P, b, A) & R for A in range(8)) for b in range(2))
            I, w = minimum(T, R)
            if len(I) == 2:
                continue
            if len(I) >= 4:
                remaining.append(
                    {'profile': P, 'minimum_image': sorted(I), 'reset_word': w}
                )
            mid = sorted(I - {0, R})
            rel = [(x, y) for x in mid for y in mid if x != y and x & y == x]
            key = f'rank{len(I)}_middle_comparabilities{len(rel)}'
            counts[key] = counts.get(key, 0) + 1
            if key not in examples:
                examples[key] = {
                    'profile': P,
                    'relevant': R,
                    'minimum_image': sorted(I),
                    'reset_word': w,
                    'middle_relations': rel,
                }
out = {'counts': counts, 'examples': examples, 'remaining': remaining}
(OUTPUT / 'face_shapes.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        {
            'counts': counts,
            'remaining_count': len(remaining),
            'remaining_with_aux_readout_feed': sum(
                any(r['profile'][b][i] & 1 for b in range(2) for i in (1, 2))
                for r in remaining
            ),
        },
        indent=2,
    )
)
