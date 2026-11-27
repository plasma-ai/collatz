"""Exact unbounded post-defect Q row and finite mixed-reset first tests."""
from checks import require
from defect_transport import P, J, Q, data, branch, compose, literal, cylinder, decode
from fractions import Fraction as F
from itertools import product
import json
H = (F(9, 8), F(-11, 8))

def state(j):
    b = 2 if j % 2 == 0 else 3
    power = F(3) ** (j - 3)
    return (power / F(2) ** (b - 2), (7 * power - 1) / F(2) ** (b - 1))

def reset(w, j):
    k, a, n, _ = data(w)
    b = 2 if j % 2 == 0 else 3
    kt, at = (k + 5 - j, a + 5 - b)
    if kt < 1:
        return None
    raw = 18 * n - 22 * 2 ** a - 63 * 3 ** k + 3 ** kt
    div = 2 ** (b - 1)
    if raw % div:
        return None
    t = decode(raw // div, kt, at)
    if t is not None:
        require(compose(H, branch(w)) == compose(branch(t), state(j)), 'compose(H, branch(w)) == compose(branch(t), state(j))')
    return t
guards = []
for j in range(2, 65):
    b = 2 if j % 2 == 0 else 3
    prefix = P + J + P * j + Q
    target = (1, 1, 2, 5) + (1,) * (3 * j - 3) + (b,)
    require(compose(state(j), branch(prefix)) == compose(branch(target), H), 'compose(state(j), branch(prefix)) == compose(branch(target), H)')
    require(sum((e >= 2 for e in prefix)) - sum((e >= 2 for e in target)) == j + 1, 'sum((e >= 2 for e in prefix)) - sum((e >= 2 for e in target)) == j + 1')
    for following in (P, Q):
        start, mod = cylinder(prefix + following)
        start += mod
        source = literal(start, prefix + following)
        initial = F(9 * start - 11, 8)
        require(initial.denominator == 1, 'initial.denominator == 1')
        output = literal(int(initial), target)
        end = source[len(prefix)]
        u = source[len(prefix) - 3] + 5
        require(u % 128 == 112, 'u % 128 == 112')
        require(F(output[-1]) == state(j)[0] * end + state(j)[1], 'F(output[-1]) == state(j)[0] * end + state(j)[1]')
    if j <= 8:
        guards.append({'j': j, 'state': list(map(str, state(j))), 'prefix_target': target, 'saved_exits': j + 1})
hits = []
attempts = 0
for length in range(0, 13):
    for bits in product((P, Q), repeat=length):
        word = sum(bits, ())
        for j in range(2, 17):
            attempts += 1
            t = reset(word, j)
            if t is None:
                continue
            prefix = P + J + P * j + Q
            bt = 2 if j % 2 == 0 else 3
            first = (1, 1, 2, 5) + (1,) * (3 * j - 3) + (bt,)
            loss = sum((e >= 2 for e in prefix + word)) - sum((e >= 2 for e in first + t))
            require(data(prefix + word)[:2] == data(first + t)[:2], 'data(prefix + word)[:2] == data(first + t)[:2]')
            total = data(prefix + word)
            row = {'j': j, 'following': ''.join(('P' if bit == P else 'Q' for bit in bits)), 'target': t, 'loss': loss, 'positive_conductor': total[3] > 0, 'K': total[0], 'A': total[1]}
            hits.append(row)
counts = {j: sum((h['j'] == j for h in hits)) for j in range(2, 17)}
first_by_j = {j: next((h for h in hits if h['j'] == j and h['positive_conductor']), None) for j in range(2, 17)}
print(json.dumps({'guards_j2_through_64': guards, 'reset_attempts': attempts, 'counts_by_j': counts, 'first_positive_by_j': first_by_j, 'reset_hits': len(hits), 'first_hits': hits[:20], 'first_positive_hits': [h for h in hits if h['positive_conductor']][:20]}, indent=2))
