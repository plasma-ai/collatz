"""Exact first tests of the min-plus direction repair and a small synthesis box."""

import itertools
import json
import random


def mm(a, b):
    return [
        [min((a[i][k] + b[k][j] for k in range(len(b)))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def word(w, matrices):
    out = matrices[w[0]]
    for a in w[1:]:
        out = mm(out, matrices[a])
    return out


def path_tests():
    rng = random.Random(5303)
    short = [''.join(p) for k in range(1, 4) for p in itertools.product('ft', repeat=k)]
    words = [''.join(p) for k in range(1, 7) for p in itertools.product('ft', repeat=k)]
    inequalities = normalizations = 0
    for _ in range(50):
        d = 3
        matrices = {
            a: [[rng.randrange(1, 5) for _ in range(d)] for _ in range(d)] for a in 'ft'
        }
        products = {w: word(w, matrices) for w in short}
        for a, b in itertools.product(short, repeat=2):
            x, y = (products[a], products[b])
            z = mm(x, y)
            if not max(map(max, z)) <= max(map(max, x)) + max(map(max, y)):
                raise ValueError(
                    'Exact obligation failed: max(map(max, z)) <= max(map(max, x)) + max(map(max, y))'
                )
            if not min(map(min, z)) >= min(map(min, x)) + min(map(min, y)):
                raise ValueError(
                    'Exact obligation failed: min(map(min, z)) >= min(map(min, x)) + min(map(min, y))'
                )
            inequalities += 2
        h = [rng.randrange(-10, 11) for _ in range(d)]
        signed = {
            a: [[m[i][j] - h[i] + h[j] for j in range(d)] for i in range(d)]
            for a, m in matrices.items()
        }
        for w in words:
            original, changed = (word(w, matrices), word(w, signed))
            before = min(map(min, original))
            after = min(
                (h[i] + changed[i][j] - h[j] for i in range(d) for j in range(d))
            )
            if not (before == after and before >= len(w)):
                raise ValueError(
                    'Exact obligation failed: before == after and before >= len(w)'
                )
            normalizations += 1
    return {
        'entry_bound_checks': inequalities,
        'signed_potential_checks': normalizations,
    }
