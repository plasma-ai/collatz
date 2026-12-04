"""Fixed-seed finite tests, not the universal price proof."""
from fractions import Fraction as F
import random
from .common import need
MU=F(26,9)
EXCEPTION={1,5,7,10}

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def check():
    rng = random.Random(291123)
    count = 0
    with_surplus = 0
    worst = None
    samples = []
    for B in range(3, 31):
        for c in range(-40, min(101, 3 ** B)):
            if c in EXCEPTION:
                continue
            y = 3 ** B - c
            for _ in range(10):
                x, b, t = (y, 0, 0)
                for _ in range(rng.randrange(60)):
                    if x % 3 == 2 and (2 * x - 1) // 3 % 3 and rng.randrange(3):
                        x = (2 * x - 1) // 3
                        b += 1
                    else:
                        x *= 2
                    t += 1
                if not x & 1:
                    continue
                r, v = (0, x + 1)
                while v % 3 == 0:
                    v //= 3
                    r += 1
                Q = v * 2 ** r
                q = Q - 1
                z = q
                for _ in range(r):
                    need('z & 1', z & 1)
                    z = T(z)
                need('z == x', z == x)
                z, replay_odd = (q, 0)
                for _ in range(t + r):
                    replay_odd += z & 1
                    z = T(z)
                need('z == y and replay_odd == b + r', z == y and replay_odd == b + r)
                e = max(0, b + r - B)
                bound = F(2, 3) ** e * MU ** B / max(1, abs(c))
                need('Q >= bound', Q >= bound)
                ratio = F(Q) / bound
                if worst is None or ratio < worst[0]:
                    worst = (ratio, dict(B=B, c=c, Q=Q, odd=b + r, clock=t + r, excess=e, ratio=str(ratio)))
                count += 1
                with_surplus += e > 0
                if len(samples) < 5 and e > 0:
                    samples.append(dict(B=B, c=c, Q=Q, odd=b + r, clock=t + r, excess=e))
    need('count > 5000 and with_surplus > 100', count > 5000 and with_surplus > 100)
    need('26 ** 128 > 9 ** 128 * 2 ** 195', 26 ** 128 > 9 ** 128 * 2 ** 195)
    need('MU < 4', MU < 4)
    return dict(checked=count, with_surplus=with_surplus, smallest_ratio=worst[1], samples=samples, log_bound='(26/9)^128 > 2^195')

def core_controls():
    """The four excluded germs really defeat the extended inequality."""
    rows = []
    for c, B in ((1, 200), (5, 200), (7, 201), (10, 200)):
        y = 3 ** B - c
        x, germ, b, t = (y, c, 0, 0)
        while b < B:
            if germ % 3 == 1:
                need('x % 3 == 2', x % 3 == 2)
                x, germ = ((2 * x - 1) // 3, (2 * germ + 1) // 3)
                b += 1
            else:
                x, germ = (2 * x, 2 * germ)
            t += 1
        need('x & 1', x & 1)
        r, v = (0, x + 1)
        while v % 3 == 0:
            v //= 3
            r += 1
        Q = v * 2 ** r
        z = Q - 1
        odd = 0
        for _ in range(t + r):
            odd += z & 1
            z = T(z)
        need('z == y and odd == B + r', z == y and odd == B + r)
        forbidden_bound = F(2, 3) ** r * MU ** B / c
        need('Q < forbidden_bound', Q < forbidden_bound)
        rows.append(dict(c=c, B=B, canonical_extra=r, clock=t + r, price=Q, bound_would_fail=True))
    return rows
