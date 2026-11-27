"""Three-reversal positive difference bound, exact scalar survivor scan."""
from fractions import Fraction as F
from math import gcd
from words import rho, build_word, coords, random_ch_word
import random
rng = random.Random(2053)
checks = 0
for _ in range(250):
    H = rng.randint(1, 15)
    t = rng.randint(3, 90)
    al, J, _ = random_ch_word(t, H, 3, rng)
    a = sum(al)
    if not 3 ** t < 2 ** a < 4 ** t:
        continue
    w, _ = build_word(al, J, H, 1)
    C, P = coords(w, H)
    B = 2 ** H
    b = P['b']
    c = P['c']
    g = gcd(P['D'], B + 1)
    L = F(b * (B + 1), g)
    outs = sorted(((j + 1) % t for j in J))
    ns = []
    As = []
    Rs = []
    zs = []
    for i, p in enumerate(outs):
        n = (outs[(i + 1) % 3] - p) % t
        seg = [al[(p + j) % t] for j in range(n)]
        ns.append(n)
        As.append(sum(seg))
        Rs.append(rho(seg))
        zs.append((C[p]['X'] - C[p]['Y']) / 2 ** (sum(seg) - H) / L)
    Delta = 2 ** (2 * a) - 3 ** (2 * t)
    bounds = []
    for i in range(3):
        nxt = (i + 1) % 3
        prv = (i - 1) % 3
        numerator = 2 ** (a + As[nxt]) * Rs[prv] + 3 ** (t - ns[i]) * 2 ** (a - As[i]) * Rs[i] + 3 ** (t + ns[prv]) * Rs[nxt]
        if not zs[i] == F(g * c * numerator, Delta):
            raise ValueError('Required exact check failed: zs[i] == F(g * c * numerator, Delta)')
        bounds.append(F(g * c, Delta) * (2 ** (a + As[nxt] + As[prv] - H - ns[prv]) * 3 ** ns[prv] + 3 ** t * 2 ** (a - H - ns[i]) + 3 ** (2 * t - ns[i]) * 2 ** (As[nxt] - H - ns[nxt])))
    if not all((z < ub for z, ub in zip(zs, bounds))):
        raise ValueError('Required exact check failed: all((z < ub for z, ub in zip(zs, bounds)))')
    lhs = min(bounds) * (1 - F(3 ** (2 * t), 2 ** (2 * a)))
    if not lhs ** 135 * 2 ** (7 * t) < 3 ** 135:
        raise ValueError((ns, As, H, lhs))
    checks += 1
print('k3 bound random exact checks', checks)
surv = []
for t in range(64, 5000):
    a = max((3 ** t).bit_length(), t + 63)
    q = 7 * t // 135
    while a < 2 * t:
        if (2 ** (2 * a) - 3 ** (2 * t)) * 2 ** q >= 3 * 2 ** (2 * a):
            break
        surv.append((t, a, (a - t) // 3))
        a += 1
print('scalar survivors for H>=21', len(surv), surv)
t = 5000
if not 2 ** (70 * t) * 69 ** 1350 > 216000 ** 1350 * t ** 17955:
    raise ValueError('Required exact check failed: 2 ** (70 * t) * 69 ** 1350 > 216000 ** 1350 * t ** 17955')
print('tail t>=5000 exact base passes')
from words import v3
for t, a, maxH in surv:
    q = 7 * t // 135
    for H in range(21, maxH + 1):
        B = 2 ** H
        b = 3 ** v3(B - 1)
        c = (B - 1) // b
        g = gcd(2 ** a - 3 ** t, B + 1)
        lhs = (2 ** (2 * a) - 3 ** (2 * t)) * 2 ** q * B * B
        rhs = 3 * g * c * 2 ** (2 * a)
        if not lhs >= rhs:
            raise ValueError('Required exact check failed: lhs >= rhs')
        print('residual excluded', t, a, H, 'g', g, 'b', b, 'margin', float(F(lhs, rhs)))

if surv != [(111, 176, 21), (147, 233, 28)] or checks != 69:
    raise ValueError("Three-reversal finite domain mismatch")
