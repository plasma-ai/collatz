"""Full finite source closures and the native two-burst fold.

Every trajectory below ends at an observed repeat. No horizon is accepted as
a completion, and no infinite source-coverage assertion is tested here.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent / "output"


def need(p, msg):
    if not p:
        raise RuntimeError(msg)


def v2(n):
    return (n & -n).bit_length() - 1


def T(n, c=1, a=3):
    return (a * n + c) // 2 if n & 1 else n // 2


def J(n):
    d = v2(n + 1)
    return (1 << d) * ((n + 1) >> d) ** 9


def word(n, bits, c=1, a=3):
    for b in bits:
        need(n % 2 == int(b), 'word was not literal')
        n = T(n, c, a)
    return n


def pool(B):
    out = []
    for d in range(B.bit_length()):
        q = 1
        while (1 << d) * q**9 <= B:
            n = (1 << d) * q - 1
            if n > 0:
                out.append(n)
            q += 2
    return sorted(out)


def trace(y):
    seen = set()
    states = []
    while y not in seen:
        need(len(states) < 50000, 'finite source trace unresolved')
        seen.add(y)
        states.append(y)
        y = T(y)
    need(y in (1, 2), 'nonterminal cycle needs separate report')
    return states


# First source-conditioned fold: an even run of length >=2 pays J/2.
folds = []
for n in range(3, 16384, 2):
    d = v2(n + 1)
    q = (n + 1) >> d
    e = v2(3**d * q - 1)
    if e < 2:
        continue
    m = (n - 1) // 2
    u = '1' * d + '0' * e
    v = '1' * (d - 1) + '01' + '0' * (e - 2)
    need(word(n, u) == word(m, v), 'fold endpoints differ')
    need(2 * J(m) == J(n), 'original fold rank was not halved')
    if len(folds) < 12:
        folds.append(dict(n=n, m=m, d=d, e=e, endpoint=word(n, u), u=u, v=v))


# These are complete R-sublevel closures, unlike a fixed endpoint-window census.
closures = []
for B in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 4096, 65536):
    sources = pool(B)
    vertices = set()
    edges = {}
    for y in sources:
        states = trace(y)
        records = [y]
        high = y
        for x in states[1:]:
            if x > high:
                records.append(x)
                high = x
        for n, z in zip(records, records[1:]):
            if n in edges:
                need(edges[n] == z, 'record successor not deterministic')
            edges[n] = z
        need(records[-1] not in edges or edges[records[-1]] == 0,
             'cemetery disagrees with another source')
        edges[records[-1]] = 0
        vertices.update(records)
    need(all(edges[n] == 0 or edges[n] in vertices for n in vertices),
         'source record closure has an escaping boundary')
    N = max(vertices)
    need(all(y <= N for y in sources), 'unrepresented low-rank birth')
    need(all(z <= (3 * n + 1) // 2 for n, z in edges.items()),
         'native record exit bound')
    closures.append(dict(B=B, sources=sources, record_vertices=sorted(vertices),
                         edges=sorted(edges.items()), exact_largest_record=N,
                         no_escaping_boundary=True))


# Rank properness alone cannot eliminate cycles: the minus control is explicit.
minus = [5]
for _ in range(3):
    minus.append(T(minus[-1], c=-1))
need(minus == [5, 7, 10, 5], 'minus control')
# Five-map first record exceeds the native 3/2 envelope.
need(T(7, a=5) == 18 and 18 > (3 * 7 + 1) // 2, 'five exit control')

report = dict(fold_domain='all odd n with 3 <= n < 16384 and e >= 2',
              fold_examples=folds, complete_closures=closures,
              controls=dict(minus_cycle=minus, five_first_record=[7, 18]))
(ROOT / 'finite_cuts.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(dict(fold_examples=folds,
                     complete_closures=[{k: r[k] for k in
                                         ('B', 'exact_largest_record', 'no_escaping_boundary')}
                                        | {'sources': len(r['sources']),
                                           'record_vertices': len(r['record_vertices'])}
                                        for r in closures],
                     controls=report['controls']), indent=2))
