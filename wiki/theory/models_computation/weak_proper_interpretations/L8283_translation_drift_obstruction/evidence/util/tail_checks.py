"""Exact interfaces for the translation-tail exclusion and singular repairs."""
from pathlib import Path
import sys
from fractions import Fraction as Q
import json
import random

def require(test, label):
    if not test:
        raise AssertionError(label)
HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
rng = random.Random(8286)

def step(n, a=3, e=1):
    return n // 2 if n % 2 == 0 else (a * n + e) // 2

def mv(F, x):
    return [sum((a * b for a, b in zip(row, x))) for row in F]

def add(x, y):
    return [a + b for a, b in zip(x, y)]

def sub(x, y):
    return [a - b for a, b in zip(x, y)]

def sq(x):
    return sum((t * t for t in x))

def power_vec(F, j, v):
    for _ in range(j):
        v = mv(F, v)
    return v

def scalar_cycle(limit=128, a=3, e=1):
    edges = []
    for m in range(1, limit // 2 + 1):
        if 2 * m <= limit:
            edges.append((m, 2 * m, 0, 'even digit'))
        if 2 * m + 1 <= limit:
            edges.extend([(m, 2 * m + 1, 1, 'odd digit'), (2 * m + 1, m, -1, 'odd digit reverse')])
    for n in range(2, limit + 1):
        t = step(n, a, e)
        if 1 <= t <= limit:
            edges.append((t, n, 0, 'literal weakness'))
    dist = [0] * (limit + 1)
    pred = [None] * (limit + 1)
    last = None
    for _ in range(limit):
        last = None
        for edge in edges:
            u, v, w, _ = edge
            if dist[v] < dist[u] + w:
                dist[v] = dist[u] + w
                pred[v] = edge
                last = v
        if last is None:
            return None
    x = last
    for _ in range(limit):
        x = pred[x][0]
    cycle = []
    start = x
    while True:
        edge = pred[x]
        cycle.append(edge)
        x = edge[0]
        if x == start:
            break
    cycle.reverse()
    require(all((cycle[j][1] == cycle[(j + 1) % len(cycle)][0] for j in range(len(cycle)))), 'all((cycle[j][1] == cycle[(j + 1) % len(cycle)][0] for j in range(len(cycle))))')
    require(sum((z[2] for z in cycle)) > 0, 'sum((z[2] for z in cycle)) > 0')
    return cycle
cycle = scalar_cycle()
require(cycle is not None, 'cycle is not None')
count = 0
for d in (1, 2, 3, 4):
    for trial in range(8):
        F = [[Q(rng.randrange(-3, 4), rng.randrange(1, 4)) for _ in range(d)] for _ in range(d)]
        c = [Q(rng.randrange(-3, 4), 2) for _ in range(d)]
        v = [Q(rng.randrange(-3, 4), 2) for _ in range(d)]
        s = [Q(rng.randrange(-3, 4), 2) for _ in range(d)]

        def state(n):
            z = s[:]
            for b in bin(n)[3:]:
                z = add(z, v) if b == '1' else add(mv(F, z), c)
            return z
        for h in (0, 1, 3, 5, 11, 23, 31, 127):
            N = (6 * h + 8).bit_length() + 5
            n = lambda k: (1 << k) - (2 * h + 1)
            m = lambda k: (1 << k) - (h + 1)
            av = power_vec(F, h.bit_count(), v)
            bv = power_vec(F, (3 * h).bit_count(), v)
            require(sub(state(n(N + 1)), state(n(N))) == av, 'sub(state(n(N + 1)), state(n(N))) == av')
            require(sub(state(step(n(N + 1))), state(step(n(N)))) == bv, 'sub(state(step(n(N + 1))), state(step(n(N)))) == bv')
            require(sub(state(m(N + 1)), state(m(N))) == av, 'sub(state(m(N + 1)), state(m(N))) == av')
            require(sub(state(3 * m(N + 1) + 2), state(3 * m(N) + 2)) == bv, 'sub(state(3 * m(N + 1) + 2), state(3 * m(N) + 2)) == bv')

            def slack(k):
                nn = n(k)
                tt = step(nn)
                return nn.bit_length() - tt.bit_length() + sq(state(nn)) - sq(state(tt))
            require(slack(N + 2) - 2 * slack(N + 1) + slack(N) == 2 * (sq(av) - sq(bv)), 'slack(N + 2) - 2 * slack(N + 1) + slack(N) == 2 * (sq(av) - sq(bv))')
            count += 5
pop_pairs = []
for h in (5, 23, 11):
    pop_pairs.append([h, h.bit_count(), (3 * h).bit_count()])
require([x[1:] for x in pop_pairs] == [[2, 4], [4, 3], [3, 2]], '[x[1:] for x in pop_pairs] == [[2, 4], [4, 3], [3, 2]]')
for j in range(2, 65):
    low = (1 << j) - 1
    require(low.bit_count() == (3 * low).bit_count() == j, 'low.bit_count() == (3 * low).bit_count() == j')
    for h in (5, 23, 11):
        lifted = (h << j + 3) + low
        require(lifted.bit_count() == h.bit_count() + j, 'lifted.bit_count() == h.bit_count() + j')
        require((3 * lifted).bit_count() == (3 * h).bit_count() + j, '(3 * lifted).bit_count() == (3 * h).bit_count() + j')
reset_segments = []
for d in range(1, 9):
    k = max(8, 1 << max(0, d - 2))
    while (3 ** k - 1) % (1 << d) or (3 ** k - 1).bit_length() <= ((1 << d) * ((1 << k) - 1)).bit_length():
        k *= 2
    x = (1 << d) * ((1 << k) - 1)
    y = 3 ** k - 1
    z = x
    for _ in range(d + k):
        z = step(z)
    require(z == y and x % (1 << d) == y % (1 << d) == 0, 'z == y and x % (1 << d) == y % (1 << d) == 0')
    reset_segments.append(dict(reset_index=d, k=k, source=str(x), target=str(y), length_gain=y.bit_length() - x.bit_length()))
controls = []
for a, e, cy in [(3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2]), (5, 1, [13, 33, 83, 208, 104, 52, 26])]:
    require([step(n, a, e) for n in cy] == cy[1:] + cy[:1], '[step(n, a, e) for n in cy] == cy[1:] + cy[:1]')
    controls.append(dict(multiplier=a, sign=e, cycle=cy, constant_value_is_weak=True))
idempotent_checks = 0
for t in (Q(-3, 2), Q(0), Q(2, 3), Q(4)):
    P = [[Q(1), Q(0)], [t, Q(0)]]
    c = [Q(2, 3), Q(-4, 5)]
    v = [Q(-1, 7), Q(9, 4)]
    s = [Q(11, 3), Q(-5, 2)]

    def state(n):
        z = s[:]
        for digit in bin(n)[3:]:
            z = add(z, v) if digit == '1' else add(mv(P, z), c)
        return z
    for b in range(10, 42):
        nn = (31 << b) + 9
        yy = (837 << b - 4) + 17
        nxt = (31 << b + 1) + 9
        actual = nn
        for _ in range(4):
            actual = step(actual)
        require(actual == yy, 'actual == yy')
        require(yy.bit_length() == nxt.bit_length() == b + 6, 'yy.bit_length() == nxt.bit_length() == b + 6')
        require(yy.bit_count() == nxt.bit_count() == 7, 'yy.bit_count() == nxt.bit_count() == 7')
        require(state(yy) == state(nxt), 'state(yy) == state(nxt)')
        idempotent_checks += 1
boundary_F = [[1, 0, 1], [0, -1, 1], [0, 0, 0]]
boundary_v = [0, 0, 1]

def boundary_state(n):
    z = [0, 0, 0]
    for digit in bin(n)[3:]:
        z = add(z, boundary_v) if digit == '1' else mv(boundary_F, z)
    return z
boundary_checks = 0
for m in range(1, 4097):
    z = boundary_state(m)
    require(z[0] >= abs(z[1]) and z[2] >= 0, 'z[0] >= abs(z[1]) and z[2] >= 0')
    require(1 + sq(mv(boundary_F, z)) - sq(z) >= 1, '1 + sq(mv(boundary_F, z)) - sq(z) >= 1')
    require(boundary_state(3 * m + 2)[2] - z[2] <= 1, 'boundary_state(3 * m + 2)[2] - z[2] <= 1')
    boundary_checks += 1
require(boundary_state(3) == boundary_state(5) == boundary_v, 'boundary_state(3) == boundary_state(5) == boundary_v')
for k in range(2, 65):
    n = (1 << k) - 1
    require(boundary_state(n) == boundary_state(step(n)), 'boundary_state(n) == boundary_state(step(n))')
    require(n.bit_length() - step(n).bit_length() == -1, 'n.bit_length() - step(n).bit_length() == -1')
out = dict(exact_interface_assertions=count, popcount_cycle=pop_pairs, scalar_difference_cycle=cycle, cycle_total=sum((x[2] for x in cycle)), nilpotent_reset_segments=reset_segments, controls=controls, idempotent_transfer_checks=idempotent_checks, singular_boundary=dict(matrix=boundary_F, drift=boundary_v, initial=[0, 0, 0], checked_prefixes=boundary_checks, failure=[3, 5, -1]), scope='Author interface checks only; no independent audit, no boundedness conclusion.')
(OUT / 'tail_exact_checks.json').write_text(json.dumps(out, indent=2))
print(json.dumps(dict(exact_interface_assertions=count, cycle=cycle, cycle_total=out['cycle_total'], reset_cases=len(reset_segments)), indent=2))
