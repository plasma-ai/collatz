"""Exact author checks for paired returns, finite k=1 reduction and controls."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
import random, json
from words import rho, build_word, coords, random_ch_word, v2, v2q, v3
from phase_bounds import lower_bounds

def block_check(alpha, J, H, d=1):
    w, _ = build_word(alpha, J, H, 1)
    C, P = coords(w, H)
    B = 2 ** H
    b = P['b']
    c = P['c']
    g = gcd(P['D'], B + 1)
    L = F(b * (B + 1), g)
    outs = sorted(((j + 1) % len(alpha) for j in J))
    k = len(outs)
    ns = []
    As = []
    Rs = []
    Y = []
    X = []
    ds = []
    zs = []
    for l, p in enumerate(outs):
        n = (outs[(l + 1) % k] - p) % len(alpha) or len(alpha)
        al = [alpha[(p + u) % len(alpha)] for u in range(n)]
        A = sum(al)
        ns.append(n)
        As.append(A)
        Rs.append(rho(al))
        Y.append(d * C[p]['Y'])
        X.append(d * C[p]['X'])
        ds.append((X[-1] - Y[-1]) / 2 ** (A - H))
        zs.append(ds[-1] / L)
    if not all((dd > 0 for dd in ds)):
        raise ValueError('Required exact check failed: all((dd > 0 for dd in ds))')
    if not all((x > y and x < B * B * y for x, y in zip(X, Y))):
        raise ValueError('Required exact check failed: all((x > y and x < B * B * y for x, y in zip(X, Y)))')
    for l in range(k):
        p = (l - 1) % k
        q = (l + 1) % k
        if not 2 ** (As[l] + As[q]) * ds[q] == 3 ** (ns[p] + ns[l]) * ds[p] + (B * B - 1) * d * Rs[l]:
            raise ValueError('Required exact check failed: 2 ** (As[l] + As[q]) * ds[q] == 3 ** (ns[p] + ns[l]) * ds[p] + (B * B - 1) * d * Rs[l]')
        if not Y[l] == (3 ** ns[p] * ds[p] + 2 ** (As[l] - H) * ds[l]) / F(B * B - 1):
            raise ValueError('Required exact check failed: Y[l] == (3 ** ns[p] * ds[p] + 2 ** (As[l] - H) * ds[l]) / F(B * B - 1)')
        if not 2 ** (As[l] + As[q]) * zs[q] == 3 ** (ns[p] + ns[l]) * zs[p] + g * c * d * Rs[l]:
            raise ValueError('Required exact check failed: 2 ** (As[l] + As[q]) * zs[q] == 3 ** (ns[p] + ns[l]) * zs[p] + g * c * d * Rs[l]')
        if not Y[l] == (3 ** ns[p] * zs[p] + 2 ** (As[l] - H) * zs[l]) / F(g * c):
            raise ValueError('Required exact check failed: Y[l] == (3 ** ns[p] * zs[p] + 2 ** (As[l] - H) * zs[l]) / F(g * c)')
        if not v2q(ds[l]) == 0:
            raise ValueError('Required exact check failed: v2q(ds[l]) == 0')
    integral = all(((d * x).denominator == 1 for x in P['xs']))
    if integral:
        if not all((z.denominator == 1 and z.numerator % 2 == 1 for z in zs)):
            raise ValueError('Required exact check failed: all((z.denominator == 1 and z.numerator % 2 == 1 for z in zs))')
        low, gg, nn = lower_bounds(alpha, J, H)
        if not all((d * C[i]['S'] / (B + 1) >= low[i] for i in range(len(alpha)))):
            raise ValueError("Required exact check failed: all((d * C[i]['S'] / (B + 1) >= low[i] for i in range(len(alpha))))")
        t = len(alpha)
        a = sum(alpha)
        if not all((ell * P['D'] <= d * 2 ** (a - t) * (3 ** t - 2 ** t) for ell in low)):
            raise ValueError("Required exact check failed: all((ell * P['D'] <= d * 2 ** (a - t) * (3 ** t - 2 ** t) for ell in low))")
        lam = F(2 ** sum(alpha), 3 ** len(alpha))
        if not lam <= prod((1 + F(d, 3 * ell) for ell in low)):
            raise ValueError('Required exact check failed: lam <= prod((1 + F(d, 3 * ell) for ell in low))')
        if not all((Y[l] >= F(3 ** ns[(l - 1) % k] + 2 ** (As[l] - H), g * c) for l in range(k))):
            raise ValueError('Required exact check failed: all((Y[l] >= F(3 ** ns[(l - 1) % k] + 2 ** (As[l] - H), g * c) for l in range(k)))')
    return dict(H=H, t=len(alpha), a=sum(alpha), k=k, ns=ns, As=As, g=g, c=c, d=d, integral=integral, Y=[str(y) for y in Y], z=[str(z) for z in zs])
rng = random.Random(2052)
count = 0
for _ in range(180):
    H = rng.randint(1, 9)
    k = rng.choice([1, 3, 5])
    t = rng.randint(k, 35)
    al, J, s = random_ch_word(t, H, k, rng)
    if 2 ** sum(al) <= 3 ** t:
        continue
    block_check(al, J, H)
    count += 1
print('block/positive-difference identities', count)
print('3x+59', json.dumps(block_check([1, 1, 3], {2}, 2, 59)))
found = None
for Jt in combinations(range(4), 3):
    for q in range(4):
        al = [2 if j in Jt else 1 for j in range(4)]
        al[q] += 1
        r = block_check(al, set(Jt), 1, 337)
        if r['integral']:
            found = r
            break
    if found:
        break
if not found is not None:
    raise ValueError('Required exact check failed: found is not None')
print('3x+337', json.dumps(found))

def control(m, d, start):
    x = start
    xs = []
    w = []
    while x not in xs:
        xs.append(x)
        u = m * x + d
        e = v2(u)
        if not e > 0:
            raise ValueError('Required exact check failed: e > 0')
        w.append(e)
        x = u // 2 ** e
    if not x == start:
        raise ValueError('Required exact check failed: x == start')
    R = 0
    E = 0
    for e in w:
        R = m * R + 2 ** E
        E += e
    if not F(m ** len(w), 2 ** E) * start + F(d * R, 2 ** E) == start:
        raise ValueError('Required exact check failed: F(m ** len(w), 2 ** E) * start + F(d * R, 2 ** E) == start')
    if not F(d * R, 2 ** E - m ** len(w)) == start:
        raise ValueError('Required exact check failed: F(d * R, 2 ** E - m ** len(w)) == start')
    ww = w * (2 if len(w) % 2 or sum(w) % 2 else 1)
    t = len(ww) // 2
    a = sum(ww) // 2
    hs = [sum((ww[(i + j) % len(ww)] for j in range(t))) - a for i in range(len(ww))]
    if not all((h == 0 for h in hs)):
        raise ValueError('Required exact check failed: all((h == 0 for h in hs))')
    return dict(m=m, d=d, xs=xs, w=w, R=R, lambda_=str(F(2 ** E, m ** len(w))), heights=hs)
for m, d, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17)]:
    print('control', json.dumps(control(m, d, x)))
surv = []
for t in range(1, 400):
    for a in range(t, 2 * t):
        D = 2 ** a - 3 ** t
        if D > 0 and D * 4 ** t < 2 ** a * 3 ** t:
            surv.append((t, a))
if not surv == [(3, 5), (5, 8)]:
    raise ValueError(surv)
for t, a in surv:
    total = 0
    for cuts in combinations(range(1, 2 * a), 2 * t - 1):
        w = [j - i for i, j in zip((0,) + cuts, cuts + (2 * a,))]
        if not rho(w) % (2 ** (2 * a) - 3 ** (2 * t)) != 0:
            raise ValueError('Required exact check failed: rho(w) % (2 ** (2 * a) - 3 ** (2 * t)) != 0')
        total += 1
    if not total == {3: 126, 5: 5005}[t]:
        raise ValueError('Required exact check failed: total == {3: 126, 5: 5005}[t]')
    print('k1 finite cell', t, a, total)
if not F(842, 1215) > F(69, 100):
    raise ValueError('Required exact check failed: F(842, 1215) > F(69, 100)')
if not 4 ** 4000 * 69 ** 10 > 3 ** 4000 * 72000 ** 10 * 400 ** 133:
    raise ValueError('Required exact check failed: 4 ** 4000 * 69 ** 10 > 3 ** 4000 * 72000 ** 10 * 400 ** 133')
print('k1 tail exact at 400; ln(2)>842/1215>69/100')
X, Y, H = (213, 35, 3)
B = 2 ** H
W = X - B * Y
ex = v2(3 * X + 1)
ey = v2(3 * Y + 1)
aa = (ex + ey) // 2
Xp = (3 * Y + 1) // 2 ** ey
Yp = (3 * X + 1) // 2 ** ex
Wp = Xp - B * Yp
if not (Xp, Yp, W, Wp, aa) == (53, 5, -67, 13, 4):
    raise ValueError('Required exact check failed: (Xp, Yp, W, Wp, aa) == (53, 5, -67, 13, 4)')
if not Yp == F(3 * Y + 1, 2 ** aa) - F(Wp, B):
    raise ValueError('Required exact check failed: Yp == F(3 * Y + 1, 2 ** aa) - F(Wp, B)')
print('local H3 guard checked')

if count != 175:
    raise ValueError("Incomplete paired-return test domain")
