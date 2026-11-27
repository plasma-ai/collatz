"""Rerun the window-modulus and monomial-rotation interface checks."""
import json, math
from pathlib import Path
P = Path(__file__).resolve().parents[1] / 'output'
r = json.loads((P.parent / 'assets/window.json').read_text())
e = r['source']
xs = r['states']
b = r['b']
K = len(e)
if not all((3 * x + b == (1 << a) * y for x, a, y in zip(xs, e, xs[1:] + xs[:1]))):
    raise ArithmeticError('Failed obligation: all((3 * x + b == (1 << a) * y for x, a, y in zip(xs, e, xs[1:] + xs[:1])))')
j, t, n = (r['j'], r['t'], r['n'])
word = [e[(j + i) % K] for i in range(t - 1)] + [r['k']]
R = 0
power = 1
for a in word:
    R = 3 * R + power
    power <<= a
D = 2 ** n - 3 ** t
E = D // math.gcd(D, b)
N = sum((e[(j + i) % K] for i in range(t)))
X = xs[j]
Y = xs[(j + t) % K]
if not (R, D, E, b * R) == (119, 175, 35, 595):
    raise ArithmeticError('Failed obligation: (R, D, E, b * R) == (119, 175, 35, 595)')
if not (b * R == 2 ** N * Y - 3 ** t * X and b * R % E == 0 and (b * R % D != 0)):
    raise ArithmeticError('Failed obligation: b * R == 2 ** N * Y - 3 ** t * X and b * R % E == 0 and (b * R % D != 0)')
if not (sum(word) == n and N == n and ((X - Y) % E == 0) and ((X - Y) % D != 0)):
    raise ArithmeticError('Failed obligation: sum(word) == n and N == n and ((X - Y) % E == 0) and ((X - Y) % D != 0)')
rows = [json.loads((P / 'least_first.json').read_text())['source']] + json.loads((P / 'least_others.json').read_text())
counts = []
for r in rows:
    xs = r['xs']
    K = len(xs)
    A = sum(r['word'])
    t = A - K
    M = max(xs)
    rr = [(M // x).bit_length() - 1 for x in xs]
    z = [x << h for x, h in zip(xs, rr)]
    order = sorted(range(K), key=lambda i: z[i])
    h = [rr[i] for i in order]
    rank = [i * t % K for i in range(K)]
    v = [1 + (j + t >= K) for j in rank]
    original = [v[i] - h[rank[i]] + h[rank[(i + 1) % K]] for i in range(K)]
    for shift in range(1, K + 1):
        h = h[1:] + [h[0] + 1]
        ee = [v[i] - h[rank[i]] + h[rank[(i + 1) % K]] for i in range(K)]
        if not any((ee == original[j:] + original[:j] for j in range(K))):
            raise ArithmeticError('Failed obligation: any((ee == original[j:] + original[:j] for j in range(K)))')
    counts.append(dict(K=K, A=A, monomial_steps=K, all_rotations=True))
(P / 'monomials.json').write_text(json.dumps(counts, indent=2) + '\n')
print('window full-prime-power counterexample and all monomial checks passed')
