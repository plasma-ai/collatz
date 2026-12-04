"""First test of primitive-determinant denominator repair on supplied sources.
Enumerates the complete graph below the strict whole maximum. This tests a
changed permitted class; it is not offered as an increased census for a theorem.
"""

from paths import output_path
from repair_graph import orbit, graph
from nb import P
import json


def below(q, M):
    done = set()
    cycles = []
    for x0 in range(1, M):
        if x0 in done:
            continue
        seen = {}
        path = []
        x = x0
        while 0 < x < M and x not in seen and (x not in done):
            seen[x] = len(path)
            path.append(x)
            x = (3 * x + q) // 2 if x % 2 else x // 2
        if x in seen:
            Y = path[seen[x] :]
            j = Y.index(min(Y))
            Y = Y[j:] + Y[:j]
            cycles.append(Y)
        done.update(path)
    return sorted(cycles, key=lambda Y: (max(Y), min(Y)))


reports = []
for q, x0 in [(71, 3985), (1753, 6431)]:
    X = orbit(3, q, x0)
    Ys = below(q, max(X))
    successes = []
    print('source', q, x0, 'candidate cycles', len(Ys), flush=True)
    for Y in Ys:
        if set(Y) == {q, 2 * q}:
            continue
        if len(X) * sum((y % 2 for y in Y)) == len(Y) * sum((x % 2 for x in X)):
            print('equal-ratio candidate not tested', q, min(Y), flush=True)
            continue
        r = graph(3, q, X, Y, [q * a for a in P], 'bidivisor')
        r['output_start'] = min(Y)
        r['output_max'] = max(Y)
        print(
            ' output',
            min(Y),
            max(Y),
            'states',
            r['states'],
            'walk',
            r['walk'],
            flush=True,
        )
        if r['walk']:
            successes.append(r)
    reports.append(dict(q=q, start=x0, cycles=len(Ys), successes=successes))
with open(output_path(__file__), 'w') as f:
    json.dump(reports, f, indent=2)
