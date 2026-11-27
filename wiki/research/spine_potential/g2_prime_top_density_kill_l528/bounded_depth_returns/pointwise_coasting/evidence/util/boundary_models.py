"""Exact finite checks; author code, with optimization-safe obligations."""
from .arithmetic import require
import random
from fractions import Fraction

def step(z, q=3, c=1):
    return (q * z + c) // 2 if z & 1 else z // 2

def order(z):
    v = z + 1
    d = (v & -v).bit_length() - 1
    return (v >> d, d)

def make_source(bits, p, rng, q=3, c=1):
    es = [1] + [int(rng.random() < p) for _ in range(bits - 1)]
    modulus = 1 << bits
    inv = pow(q, -1, modulus)
    acc, power = (0, 1)
    for t, e in enumerate(es):
        if e:
            power = power * inv % modulus
            acc = (acc + c * (power << t)) % modulus
    n = -acc % modulus
    require(n > 0, 'exact obligation: n > 0')
    return (n, es)

def orbit(n, length, q=3, c=1):
    result = [n]
    for _ in range(length):
        result.append(step(result[-1], q, c))
    return result

def boundary(bits, trials, seed):
    rng = random.Random(seed)
    out = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for p in (0.5, 0.6309, 0.75):
            pre, post, outpost = ([], [], [])
            merges, late_merges, overlap = (0, 0, 0)
            minloss = []
            for _ in range(trials):
                n, es = make_source(bits, p, rng, q, c)
                m = n // 2
                x = orbit(n, 3 * bits, q, c)
                y = orbit(m, 3 * bits, q, c)
                require([v & 1 for v in x[:bits]] == es, 'exact obligation: [v & 1 for v in x[:bits]] == es')
                B = n.bit_length()
                overlap += max(0, bits - B)
                pre.append(sum((v & 1 for v in x[:bits])))
                post.append(sum((v & 1 for v in x[bits:2 * bits])))
                outpost.append(sum((v & 1 for v in y[bits:2 * bits])))
                a, b = (Fraction(1, q), Fraction(-(q + c), 2 * q))
                K, active, O_x, O_y = (1, 0, 1, 0)
                for s in range(2 * bits):
                    require(y[s] == a * x[s + 1] + b, 'exact obligation: y[s] == a * x[s + 1] + b')
                    e = x[s + 1] & 1
                    delta = y[s] & 1
                    odd_b = b.numerator & 1
                    require(delta == (e + odd_b) % 2, 'exact obligation: delta == (e + odd_b) % 2')
                    if odd_b:
                        active += 1
                        require(e - delta == 2 * e - 1, 'exact obligation: e - delta == 2 * e - 1')
                    else:
                        require(e == delta, 'exact obligation: e == delta')
                    O_x += e
                    O_y += delta
                    K += e - delta
                    require(K == O_x - O_y, 'exact obligation: K == O_x - O_y')
                    a *= Fraction(q) ** (delta - e)
                    b = (q ** delta * b + c * delta - c * e * a) / 2
                ys = set(y)
                ts = [t for t, z in enumerate(x) if z in ys]
                if ts:
                    merges += 1
                    late_merges += ts[0] >= B
                if (q, c) == (3, 1):
                    tau = next((t for t, z in enumerate(x[1:], 1) if order(z) < order(n)), None)
                    minloss.append(tau)
            out.append(dict(q=q, c=c, p=p, bits=bits, trials=trials, mean_prescribed=sum(pre) / (bits*trials), mean_post_input=sum(post) / (bits*trials), mean_post_half=sum(outpost) / (bits*trials), odd_totals=[sum(pre), sum(post), sum(outpost)], post_bit_prescribed_total=overlap, merges=merges, first_merge_post_bit=late_merges, minimum_losses=minloss))
    return out

def surgery():
    checks, example = (0, None)
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for n in (3, 7, 27, 507, 17948509257119, 24243964936191):
            B = n.bit_length()
            x = orbit(n, B + 12, q, c)
            A, C = (1, 0)
            for t, z in enumerate(x):
                require((1 << t) * z == A * n + C, 'exact obligation: (1 << t) * z == A * n + C')
                if t >= B:
                    targets = {1, max(1, z // 2), max(1, z - 1)}
                    for target in targets:
                        if target >= z:
                            continue
                        numerator = (1 << t) * target - C
                        if numerator % A == 0:
                            m = numerator // A
                            require(not 0 < m < n, 'exact obligation: not 0 < m < n')
                        checks += 1
                    for m in {1, n // 2, n - 1}:
                        require(m == n or (m - n) % (1 << t) != 0, 'exact obligation: m == n or (m - n) % (1 << t) != 0')
                if t < len(x) - 1:
                    e = z & 1
                    C = q ** e * C + c * e * (1 << t)
                    A *= q ** e
            if n == 507 and q == 3 and (c == 1):
                example = dict(n=n, bitlength=B, endpoint_at_B=x[B])
    return dict(checks=checks, example=example)

def reset_lifts(count):
    rows = []
    for k in range(count):
        n = 507 + (1 << 57) * k
        m = n // 2
        B = n.bit_length()
        x, y = (orbit(n, 1000), orbit(m, 2000))
        tau = next((t for t, z in enumerate(x[1:], 1) if order(z) < order(n)), len(x))
        yfirst = {}
        for s, z in enumerate(y):
            yfirst.setdefault(z, s)
        hits, allhits = ([], [])
        for t, z in enumerate(x):
            if z % 768 == 181 and (z + 2) // 3 in yfirst:
                item = (t, yfirst[(z + 2) // 3], z)
                allhits.append(item)
                if B <= t < tau:
                    hits.append(item)
        shared = [(t, yfirst[z], z) for t, z in enumerate(x[:tau]) if z in yfirst]
        error = y[56] * 3 - x[11] - 2
        require(error == 3 ** 6 * (3 ** 29 - 2 ** 46) * k, 'exact obligation: error == 3 ** 6 * (3 ** 29 - 2 ** 46) * k')
        rows.append(dict(k=k, bits=B, minimum_loss=tau, post_bit_cylinder_hits_before_loss=hits, first_cylinder=allhits[:1], first_shared=shared[:1]))
    return rows
