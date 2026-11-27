"""Exact first tests of odd-denominator rounding, without a cycle claim."""
from checking import need
from fractions import Fraction
from pathlib import Path
import json

def numerator(word):
    n = a = 0
    for e in word:
        n = 3 * n + 2 ** a
        a += e
    return (n, 2 ** a - 3 ** len(word))

def edges(d, r):
    b = 1 - r % 2
    n = 3 * r + 1 - d * b
    for e in (1, 2):
        if n % 2 ** e:
            continue
        t = n // 2 ** e
        if not 0 <= t < d:
            continue
        if e == 1 and t % 2 != r % 2:
            continue
        yield (t, e)

def test_cycle(d, vertices, word):
    bits = tuple((1 - r % 2 for r in vertices))
    n, delta = numerator(word)
    if len(set(bits)) == 1 or delta <= 0:
        return None
    x = Fraction(n, delta)
    first = x
    xs = []
    for i, (r, e, b) in enumerate(zip(vertices, word, bits)):
        xs.append(x)
        v = (x - r) / d
        need(v > 0, 'v > 0')
        need(2 ** e * vertices[(i + 1) % len(word)] == 3 * r + 1 - d * b, '2 ** e * vertices[(i + 1) % len(word)] == 3 * r + 1 - d * b')
        x = (3 * x + 1) / 2 ** e
    need(x == first, 'x == first')
    f = tuple((e + bits[(i + 1) % len(word)] - bits[i] for i, e in enumerate(word)))
    need(min(f) >= 1, 'min(f) >= 1')
    need(all((f[i] == 1 for i, e in enumerate(word) if e == 1)), 'all((f[i] == 1 for i, e in enumerate(word) if e == 1))')
    nt, dt = numerator(f)
    need(dt == delta, 'dt == delta')
    return dict(d=d, residues=vertices, word=word, bits=bits, N=n, Delta=delta, x0=str(first), minimum=str(min(xs)), target_word=f, target_numerator=nt, v0=str((first - vertices[0]) / d))

def search(limit=101):
    counts = dict(cycles=0, mixed=0, positive_mixed=0)
    witnesses = []
    mixed_examples = []
    for d in range(3, limit + 1, 2):
        graph = [tuple(edges(d, r)) for r in range(d)]
        for root in range(d):
            path = [root]
            used = {root}
            word = []

            def visit(r):
                for t, e in graph[r]:
                    if t == root:
                        counts['cycles'] += 1
                        bits = {1 - u % 2 for u in path}
                        counts['mixed'] += len(bits) == 2
                        if len(bits) == 2 and len(mixed_examples) < 20:
                            n, delta = numerator(tuple(word + [e]))
                            mixed_examples.append(dict(d=d, residues=tuple(path), word=tuple(word + [e]), N=n, Delta=delta))
                        record = test_cycle(d, tuple(path), tuple(word + [e]))
                        if record:
                            counts['positive_mixed'] += 1
                            if len(witnesses) < 12:
                                witnesses.append(record)
                    elif t > root and t not in used:
                        used.add(t)
                        path.append(t)
                        word.append(e)
                        visit(t)
                        word.pop()
                        path.pop()
                        used.remove(t)
            visit(root)
    return dict(limit=limit, counts=counts, witnesses=witnesses, mixed_examples=mixed_examples)

def backward_rotation():
    tested = 0
    for z in range(1, 10001, 2):
        n = 3 * z + 1
        e = (n & -n).bit_length() - 1
        if e not in (1, 2):
            continue
        x = n // 2 ** e
        r = x % 3
        need(r == 3 - e, 'r == 3 - e')
        v = (x - r) // 3
        b = r - 1
        y = Fraction(x + v, 2 ** b)
        need(y == z, 'y == z')
        tested += 1
    return tested
