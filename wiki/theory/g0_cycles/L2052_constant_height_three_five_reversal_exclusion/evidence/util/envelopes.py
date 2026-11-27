"""Exact generic envelope identity checks, plus a continuous-family obstruction."""
from fractions import Fraction as F
from math import gcd, prod
import random, json
from words import rho, build_word, coords

def analyse(al, J, H):
    w, _ = build_word(al, J, H, 1)
    C, P = coords(w, H)
    B = 2 ** H
    t = len(al)
    a = sum(al)
    g = gcd(P['D'], B + 1)
    c = P['c']
    b = P['b']
    L = F(b * (B + 1), g)
    outs = sorted(((j + 1) % t for j in J))
    k = len(outs)
    ns = []
    As = []
    Rs = []
    zs = []
    for i, p in enumerate(outs):
        n = (outs[(i + 1) % k] - p) % t or t
        seg = [al[(p + j) % t] for j in range(n)]
        ns.append(n)
        As.append(sum(seg))
        Rs.append(rho(seg))
        zs.append((C[p]['X'] - C[p]['Y']) / 2 ** (sum(seg) - H) / L)
    beta = F(3 ** (2 * t), 2 ** (2 * a))
    bounds = []
    for j in range(k):
        edges = [(j + 1 + 2 * l) % k for l in range(k)]
        value = F(0)
        bound = F(0)
        for i in edges:
            gain = F(3 ** (ns[(i - 1) % k] + ns[i]), 2 ** (As[i] + As[(i + 1) % k]))
            value = gain * value + F(g * c * Rs[i], 2 ** (As[i] + As[(i + 1) % k]))
            box = 2 ** (As[i] - H - ns[i]) * 3 ** ns[i]
            bound = gain * bound + F(g * c * box, 2 ** (As[i] + As[(i + 1) % k]))
        if not zs[j] == value / (1 - beta):
            raise ValueError('Required exact check failed: zs[j] == value / (1 - beta)')
        if not zs[j] < bound / (1 - beta):
            raise ValueError('Required exact check failed: zs[j] < bound / (1 - beta)')
        bounds.append(bound)
    factor = F(g * c, B * B)
    if k == 5:
        if not (min(bounds) / factor) ** 125 * 2 ** (6 * t) < 5 ** 125:
            raise ValueError((ns, As, H))
    return (ns, As)
rng = random.Random(2054)
counts = {3: 0, 5: 0, 7: 0}
for k in counts:
    for _ in range(65):
        H = rng.randint(1, 8)
        t = rng.randint(max(k * H * 2, k + 1), max(40, k * H * 3))
        a = (3 ** t).bit_length()
        J = set(rng.sample(range(t), k))
        al = [H + 1 if i in J else 1 for i in range(t)]
        for _ in range(a - sum(al)):
            al[rng.randrange(t)] += 1
        analyse(al, J, H)
        counts[k] += 1
print('exact generic envelope checks', counts)
r = F(8, 5)
for k in [3, 5, 7, 9, 15, 21]:
    cc = (r - 1) / (r ** k - 1)
    xx = [cc * r ** i for i in range(k)]
    yy = list(xx)
    yy[0] += r - 1
    if not (sum(xx) == 1 and sum(yy) == r):
        raise ValueError('Required exact check failed: sum(xx) == 1 and sum(yy) == r')
    for i in range(k):
        gain = r * (xx[(i - 1) % k] + xx[i]) - yy[i] - yy[(i + 1) % k]
        term = -yy[(i + 1) % k] + (r - 1) * xx[i]
        if not (gain == 0 and term == -xx[i]):
            raise ValueError('Required exact check failed: gain == 0 and term == -xx[i]')
    print('geometric envelope family', k, 'margin', str(cc), float(cc))
