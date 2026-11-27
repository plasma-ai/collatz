"""Exact finite support classification, including relevant-coordinate reduction."""

from runtime import OUTPUT
import itertools, json


def image(profile, b, A):
    return sum(
        (bool(s & A) if b == 0 or i != 0 else (s & A) == s) << i
        for i, s in enumerate(profile[b])
    )


def reachable(profile):
    R = 1
    while True:
        S = R
        for b in range(2):
            for i in range(3):
                if (R >> i) & 1:
                    S |= profile[b][i]
        if S == R:
            return R
        R = S


def survivors(T, R):
    C = {a for a in range(8) if a and a != R and a & ~R == 0}
    while True:
        D = {a for a in C if T[0][a] & R in C and T[1][a] & R in C}
        if C == D:
            return C
        C = D


def minimum_image(T, R):
    full = frozenset(a for a in range(8) if a & ~R == 0)
    todo = [full]
    seen = {full}
    best = full
    for F in todo:
        if len(F) < len(best):
            best = F
        for b in range(2):
            Y = frozenset(T[b][a] & R for a in F)
            if Y not in seen:
                seen.add(Y)
                todo.append(Y)
    return tuple(sorted(best)), len(seen)


counts = {
    'total': 0,
    'relevant_collapsing': 0,
    'relevant_persistent': 0,
    'minimal_rank': {},
    'examples': {},
}
for z0 in [1, 3, 5, 7]:
    for o0 in [3, 5, 6, 7]:
        for a in itertools.product(range(1, 8), repeat=4):
            P = ((z0, a[0], a[1]), (o0, a[2], a[3]))
            T = tuple(tuple(image(P, b, A) for A in range(8)) for b in range(2))
            R = reachable(P)
            C = survivors(T, R)
            counts['total'] += 1
            if not C:
                counts['relevant_collapsing'] += 1
                continue
            counts['relevant_persistent'] += 1
            I, size = minimum_image(T, R)
            key = f'd{R.bit_count()}_rank{len(I)}'
            counts['minimal_rank'][key] = counts['minimal_rank'].get(key, 0) + 1
            if key not in counts['examples']:
                counts['examples'][key] = {
                    'profile': P,
                    'readout_relevant_mask': R,
                    'surviving_cuts': sorted(C),
                    'minimum_image': I,
                    'image_automaton_size': size,
                }
(OUTPUT / 'support_faces.json').write_text(json.dumps(counts, indent=2) + '\n')
print(json.dumps(counts, indent=2))
