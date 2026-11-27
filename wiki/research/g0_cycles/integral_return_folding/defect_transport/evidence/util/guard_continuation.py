"""Check parameter transitions, the unbounded exceptional carry, and full windows."""
from checks import require
from defect_transport import P, J, Q, branch, compose, literal, cylinder, data, decode
from fractions import Fraction as F
import json
H = (F(9, 8), F(-11, 8))

def M(j):
    b = 2 if j % 2 == 0 else 3
    power = F(3) ** (j - 3)
    return (power / F(2) ** (b - 2), (7 * power - 1) / F(2) ** (b - 1))
for j in range(2, 65, 2):
    require(compose(branch((1,)), M(j)) == M(j + 1), 'compose(branch((1,)), M(j)) == M(j + 1)')
for t in range(65):
    b = 3 if t % 2 == 0 else 2
    emit = (1,) * (3 * t + 2) + (b,)
    require(compose(M(t + 3), branch(P * t + Q)) == compose(branch(emit), M(3)), 'compose(M(t + 3), branch(P * t + Q)) == compose(branch(emit), M(3))')
carry_examples = []
for r in range(65):
    prefix = P + J + P + Q + P * r
    full = prefix + Q + P
    start, mod = cylinder(full)
    start += mod
    source = literal(start, full)
    x = source[len(prefix)]
    t = (x + 5) // 16
    require(x + 5 == 16 * t and t % 32 == 7 and (t % 3 ** (2 * r + 1) == 0), 'x + 5 == 16 * t and t % 32 == 7 and (t % 3 ** (2 * r + 1) == 0)')
    raw = (t + 9 ** r) // 9 ** r
    require(raw * 9 ** r == t + 9 ** r, 'raw * 9 ** r == t + 9 ** r')
    b = (raw & -raw).bit_length() - 1
    if r % 2 == 0:
        require(b == 3, 'b == 3')
    elif r % 4 == 1:
        require(b == 4, 'b == 4')
    else:
        require(b >= 5, 'b >= 5')
    left = (F(2, 3 ** (2 * r + 3) * 2 ** b), F(7 + 3 ** (2 * r + 3), 3 ** (2 * r + 3) * 2 ** b))
    ell = (F(1, 16 * 3 ** (2 * r + 1)), F(5, 16 * 3 ** (2 * r + 1)))
    require(compose(left, branch(Q)) == compose(branch((b,)), ell), 'compose(left, branch(Q)) == compose(branch((b,)), ell)')
    y = F(x + 5, 16 * 3 ** (2 * r + 1))
    require(y.denominator == 1, 'y.denominator == 1')
    target = literal(int(y), (b,))
    end = source[len(prefix) + 3]
    require(target[-1] == left[0] * end + left[1], 'target[-1] == left[0] * end + left[1]')
    if r < 8:
        carry_examples.append({'r': r, 'b': b, 'start': start, 't': t})
for r in (3, 7):
    prefix = P + J + P + Q + P * r
    full = prefix + Q + P
    base, mod = cylinder(full)
    base += mod
    k, a, n, _ = data(prefix)
    t0 = (literal(base, full)[len(prefix)] + 5) // 16
    for b in (5, 6, 7, 8, 16, 32, 64):
        q = 2 ** (b - 4)
        index = (2 ** (b - 5) - (t0 + 9 ** r) // 32) * pow(3 ** k, -1, q) % q
        start = base + index * mod
        source = literal(start, full)
        t = (source[len(prefix)] + 5) // 16
        numerator = t + 9 ** r
        require((numerator & -numerator).bit_length() - 1 == b, '(numerator & -numerator).bit_length() - 1 == b')
windows = []
for j, name in [(2, 'PPPQQPQQPQQ'), (3, 'PPPQQPQQPQQ'), (4, 'QQPPPQQPQQQP')]:
    source = P + J + P * j + Q + sum((P if letter == 'P' else Q for letter in name), ())
    k, a, n, d = data(source)
    nt = F(9 * n - 11 * d, 8)
    require(nt.denominator == 1, 'nt.denominator == 1')
    target = decode(int(nt), k, a)
    require(target is not None and d > 0, 'target is not None and d > 0')
    require(compose(H, branch(source)) == compose(branch(target), H), 'compose(H, branch(source)) == compose(branch(target), H)')
    start, mod = cylinder(source + P)
    start += mod
    original = literal(start, source + P)
    transformed = literal((9 * start - 11) // 8, target)
    require(transformed[-1] == F(9 * original[len(source)] - 11, 8), 'transformed[-1] == F(9 * original[len(source)] - 11, 8)')
    windows.append({'j': j, 'following': name, 'K': k, 'A': a, 'source': source, 'target': target, 'saved': sum((e >= 2 for e in source)) - sum((e >= 2 for e in target)), 'ordinary_open_start': start})
print(json.dumps({'unbounded_family_checks': 'M pairs j2..64 and P-run t0..64', 'L_r_Q_samples': carry_examples, 'exceptional_b_samples': [5, 6, 7, 8, 16, 32, 64], 'complete_positive_windows': windows}, indent=2))
