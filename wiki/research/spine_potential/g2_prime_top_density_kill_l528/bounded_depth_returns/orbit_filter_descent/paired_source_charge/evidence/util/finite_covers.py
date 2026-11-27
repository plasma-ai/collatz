"""First test: finite normalized affine covers over forbidden-word languages.

This is a bounded search, not a classification. The all-height claim concerns no-00-rich tapes, not every avoiding tape.
"""

from collections import deque
from fractions import Fraction as F


def next_pair(a, b, e, q=3, c=1):
    delta = e ^ b.numerator & 1
    aa = a * F(q) ** (delta - e)
    bb = (q**delta * b + c * delta - c * e * aa) / 2
    if not (aa.numerator & 1 and aa.denominator & 1):
        raise ValueError('exact evidence obligation failed')
    if not bb.denominator & 1:
        raise ValueError('exact evidence obligation failed')
    return (aa, bb)


def closed_core(q, c, lang):
    if lang in ('no00', 'no000'):
        zmax = 1 if lang == 'no00' else 2
        edges = {
            z: [(1, 0)] + ([(0, z + 1)] if z < zmax else []) for z in range(zmax + 1)
        }
    elif lang == 'D23':
        edges = {0: [(1, 1)], 1: [(1, 2)], 2: [(0, 0), (1, 3)], 3: [(0, 0)]}
    else:
        raise ValueError(lang)
    slopes = sorted({F(g) * F(q) ** k for g in (1, 13, 17) for k in range(-4, 3)})
    offsets = sorted({F(b, q**j) for j in range(5) for b in range(-100, 101)})
    states = [
        (a, b, z) for a in slopes for b in offsets for z in edges if (a, b) != (1, 0)
    ]
    index = {s: i for i, s in enumerate(states)}
    parents = [[] for _ in states]
    dead = set()
    for i, (a, b, z) in enumerate(states):
        for e, zz in edges[z]:
            aa, bb = next_pair(a, b, e, q, c)
            j = index.get((aa, bb, zz))
            if j is None:
                dead.add(i)
            else:
                parents[j].append(i)
    queue = deque(dead)
    while queue:
        j = queue.popleft()
        for i in parents[j]:
            if i not in dead:
                dead.add(i)
                queue.append(i)
    core = [s for i, s in enumerate(states) if i not in dead]
    if lang != 'D23':
        if not not core:
            raise ValueError('exact evidence obligation failed')
    elif q == 3 and c == 1:
        if not any((a.numerator % 13 == 0 for a, b, z in core)):
            raise ValueError('exact evidence obligation failed')
    maximum_odd_run = None
    if lang == 'D23':
        visiting, lengths = (set(), {})

        def longest(s):
            if s in lengths:
                return lengths[s]
            if not s not in visiting:
                raise ValueError('All-output-odd cycle in the D23 core.')
            visiting.add(s)
            a, b, z = s
            options = []
            for e, zz in edges[z]:
                delta = e ^ b.numerator & 1
                if delta:
                    aa, bb = next_pair(a, b, e, q, c)
                    options.append(1 + longest((aa, bb, zz)))
            visiting.remove(s)
            lengths[s] = max(options, default=0)
            return lengths[s]

        maximum_odd_run = max(map(longest, core), default=0)
    return dict(
        q=q,
        c=c,
        language=lang,
        candidates=len(states),
        core=len(core),
        maximum_output_odd_run=maximum_odd_run,
        examples=[[str(a), str(b), z] for a, b, z in core[:12]],
    )
