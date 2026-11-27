"""Exact dependency-set inequalities on fixed sparse models and every word through length twelve."""

from fractions import Fraction
import itertools, json, math, random
from runtime import ASSETS

rng = random.Random(831)


def step(rows, b, x, floor=True):
    out = []
    for kind, args, const in rows[b]:
        vals = [x[j] + a for j, a in args]
        if floor and const is not None:
            vals.append(const)
        v = (min if kind == 'min' else max)(vals)
        out.append(max(0, v) if floor else v)
    return tuple(out)


def dep(rows, w, T):
    for b in reversed(w):
        T = frozenset(j for i in T for j, a in rows[b][i][1])
    return T


def trajectory(rows, w, x, floor=True):
    for b in w:
        x = step(rows, b, x, floor)
    return x


models = []
for _ in range(7):
    d = rng.randrange(2, 5)
    rows = []
    for b in range(2):
        rb = []
        for i in range(d):
            kind = rng.choice(['min', 'max'])
            S = rng.sample(range(d), rng.randrange(1, d + 1))
            c = rng.randrange(-4, 5) if kind == 'max' and rng.randrange(2) else None
            rb.append((kind, tuple((j, rng.randrange(-4, 5)) for j in S), c))
        rows.append(rb)
    models.append((f'random_{_}', rows))
for k, r in enumerate(json.loads((ASSETS / 'support_examples.json').read_text())):
    scale = math.lcm(
        *[Fraction(x).denominator for mat in r['weights'] for row in mat for x in row]
    )
    rows = [
        [
            (
                r['types'][b][i],
                tuple(
                    (j, int(Fraction(r['weights'][b][i][j]) * scale))
                    for j in r['supports'][b][i]
                ),
                None,
            )
            for i in range(3)
        ]
        for b in range(2)
    ]
    models.append((f'retained_{k}', rows))

checks = 0
for name, rows in models:
    d = len(rows[0])
    H = {(): tuple([0] * d)}
    G = {(): tuple([0] * d)}
    for n in range(1, 13):
        for w in itertools.product(range(2), repeat=n):
            H[w] = step(rows, w[-1], H[w[:-1]], False)
            G[w] = step(rows, w[-1], G[w[:-1]], True)
    Ts = [frozenset([0]), frozenset(range(d))]
    for w, h in H.items():
        for cut in range(len(w) + 1):
            u, v = w[:cut], w[cut:]
            for T in Ts:
                D = dep(rows, v, T)
                if not min(h[j] for j in T) >= min(H[v][j] for j in T) + min(
                    H[u][j] for j in D
                ):
                    raise RuntimeError(('BSS lower', name, w, cut, T))
                if not max(G[w][j] for j in T) <= max(G[v][j] for j in T) + max(
                    G[u][j] for j in D
                ):
                    raise RuntimeError(('BSS upper', name, w, cut, T))
                checks += 1
    print(name, 'BSS passed', flush=True)

if len(models) != 9 or checks != 1769490:
    raise RuntimeError('dependency test coverage')
print(json.dumps(dict(systems=len(models), word_length=12, comparisons=checks)))
