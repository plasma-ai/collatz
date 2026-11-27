"""Exact checks of automatic inverse congruence and conditional height lifting."""
from fractions import Fraction as F
from math import gcd, lcm
import random, json
from words import build_word, coords, random_ch_word, rho
rng = random.Random(2057)
count = 0
heights = 0
for trial in range(400):
    H = rng.randint(1, 25)
    k = rng.choice([1, 3, 5, 7, 9])
    t = rng.randint(k, 55)
    alpha, J, _ = random_ch_word(t, H, k, rng)
    if 2 ** sum(alpha) <= 3 ** t:
        continue
    word, _ = build_word(alpha, J, H, 1)
    Cs, P = coords(word, H)
    B = 2 ** H
    g = gcd(P['D'], B + 1)
    p = gcd(P['M'], B - 1)
    G = g * p
    L = (B * B - 1) // G
    outs = sorted(((j + 1) % t for j in J))
    zs = []
    ns = []
    As = []
    Ys = []
    Xs = []
    for i, at in enumerate(outs):
        n = (outs[(i + 1) % k] - at) % t or t
        aa = sum((alpha[(at + j) % t] for j in range(n)))
        T = 2 ** (aa - H)
        ns.append(n)
        As.append(aa)
        X = Cs[at]['X']
        Y = Cs[at]['Y']
        z = (X - Y) / (L * T)
        if not z.denominator == X.denominator == Y.denominator:
            raise ValueError('Required exact check failed: z.denominator == X.denominator == Y.denominator')
        zs.append(z)
        Ys.append(Y)
        Xs.append(X)
    force = zs[0].denominator
    Z = [force * z for z in zs]
    if not all((z.denominator == 1 and gcd(z.numerator, 6) == 1 for z in Z)):
        raise ValueError('Required exact check failed: all((z.denominator == 1 and gcd(z.numerator, 6) == 1 for z in Z))')
    for i in range(k):
        prev = (i - 1) % k
        tau = 2 ** (As[i] - H) * Z[i]
        kap = 3 ** ns[prev] * Z[prev]
        if not (tau + kap) % G == 0:
            raise ValueError('Required exact check failed: (tau + kap) % G == 0')
        if not F(tau + kap, G) == force * Ys[i]:
            raise ValueError('Required exact check failed: F(tau + kap, G) == force * Ys[i]')
        u = F(2 ** As[i], G) * Z[i]
        v = F(3 ** ns[prev], G) * Z[prev]
        delta = lcm(u.denominator, v.denominator)
        U = u * delta
        V = v * delta
        if not (U.denominator == V.denominator == 1 and gcd(U.numerator, delta) == 1):
            raise ValueError('Required exact check failed: U.denominator == V.denominator == 1 and gcd(U.numerator, delta) == 1')
        if not (delta <= G and G % delta == 0):
            raise ValueError('Required exact check failed: delta <= G and G % delta == 0')
        for h in range(H + 1):
            Bh = 2 ** h
            xx = Bh * u + v
            yy = v + u / Bh
            integral = xx.denominator == yy.denominator == 1
            if not integral == ((Bh - B) % delta == 0):
                raise ValueError('Required exact check failed: integral == ((Bh - B) % delta == 0)')
            if integral:
                if not xx.numerator % 2 == yy.numerator % 2 == 1:
                    raise ValueError('Required exact check failed: xx.numerator % 2 == yy.numerator % 2 == 1')
                if not xx + yy <= force * (Xs[i] + Ys[i]):
                    raise ValueError('Required exact check failed: xx + yy <= force * (Xs[i] + Ys[i])')
                if h < H:
                    if not xx + yy < force * (Xs[i] + Ys[i]):
                        raise ValueError('Required exact check failed: xx + yy < force * (Xs[i] + Ys[i])')
            heights += 1
    count += 1
print(json.dumps({'exact_words': count, 'height_lift_cases': heights}), flush=True)

if (count, heights) != (398, 29419):
    raise ValueError("Incomplete denominator/height domain")
