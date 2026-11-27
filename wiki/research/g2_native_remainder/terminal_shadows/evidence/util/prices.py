"""Exact finite-height, cycle-control, and original-payment checks."""

import math
import random
from fractions import Fraction as F

from .obligations import require
from .terminal import shadows


def integer_orbit(n):
    states = [n]
    ones = 0
    while n != 1:
        ones += n % 2
        n = (3 * n + 1) // 2 if n % 2 else n // 2
        states.append(n)
        require(len(states) < 100000, "len(states) < 100000")
    return (states, ones)


def depth(z):
    require(z > 0, "z > 0")
    return (z & -z).bit_length() - 1


def full_envelope(states):
    require(states[-1] == 1, "closed shortcut orbit ends at one")
    values = [n + 1 for n in states]
    ds = [0] * len(values)
    ds[-1] = 3
    for t in range(len(values) - 2, -1, -1):
        ds[t] = max(3 * depth(values[t]), ds[t + 1] - 2)
    return ds[: len(states)]


def main():
    random.seed(4441)
    count = 0
    examples = [4, 6, 8, 28, 32, 42, 112, 2816, 19561315264]
    examples += [2 * random.randrange(2, 1 << 25) for _ in range(50)]
    for r in examples:
        rows, zs, ys, _, _ = shadows(r, 130, replay=True)
        O = 0
        V = 0
        for t, (K, B, w) in enumerate(rows, 1):
            O += zs[t - 1].numerator % 2 == 0
            if t > 1:
                V += ys[t - 2].numerator % 2 == 0
            h = max(abs(w.numerator), w.denominator)
            require(
                h <= 5 * 3 ** max(O, V) <= 5 * 3**t,
                "h <= 5 * 3 ** max(O, V) <= 5 * 3 ** t",
            )
            if 5 * 3**t <= r**5:
                require(h <= r**5, "h <= r ** 5")
            count += 1
    rational_rows, _, _, _, _ = shadows(F(28, 5), 300, replay=True)
    for j in range(20):
        t = 15 * j + 4
        K, B, w = rational_rows[t - 1]
        require(K == 4 * j + 2, "K == 4 * j + 2")
        require(w == F(9 * 3**K - 52, 5 * 3**K), "w == F(9 * 3 ** K - 52, 5 * 3 ** K)")
        require(w.denominator == 5 * 3**K, "w.denominator == 5 * 3 ** K")
    count_family = []
    for j in range(4, 41):
        r = 8**j - 4
        rows, zs, ys, _, _ = shadows(r, 3 * j, replay=True)
        require(min(zs[: 3 * j + 1]) >= r, "min(zs[:3 * j + 1]) >= r")
        K, B, w = rows[3 * j - 1]
        require(
            (K, B, zs[3 * j], ys[3 * j - 1])
            == (3 - j, F(4), F(9**j - 4), F(3 ** (3 * j - 3))),
            "(K, B, zs[3 * j], ys[3 * j - 1]) == (3 - j, F(4), F(9 ** j - 4), F(3 ** (3 * j - 3)))",
        )
        require(w == F(19 * 3 ** (j - 3), 5), "w == F(19 * 3 ** (j - 3), 5)")
        count_family.append(dict(j=j, r=r, K=K, B=str(B), w=str(w)))
    j = 19
    r = 5 * 8**j - 4
    rows, zs, ys, _, _ = shadows(r, 3 * j + 3, replay=True)
    K, B, w = rows[3 * j + 2]
    require(min(zs[: 3 * j + 4]) >= r, "min(zs[:3 * j + 4]) >= r")
    require(K == 2 - j, "K == 2 - j")
    require(B == (F(3) ** (4 - j) - 3) / 8 < 0, "B == (F(3) ** (4 - j) - 3) / 8 < 0")
    negative_family = dict(
        j=j, r=r, t=3 * j + 3, K=K, B=str(B), z=str(zs[3 * j + 3]), y=str(ys[3 * j + 2])
    )
    sign_witnesses = []
    for r, t in ((112, 30), (2816, 18)):
        rows, zs, ys, _, _ = shadows(r, t, replay=True)
        require(min(zs[: t + 1]) >= r, "min(zs[:t + 1]) >= r")
        K, B, w = rows[t - 1]
        require(K < 0, "K < 0")
        if r == 2816:
            require(B == F(-1, 3), "B == F(-1, 3)")
        sign_witnesses.append(
            dict(r=r, t=t, K=K, B=str(B), z=str(zs[t]), y=str(ys[t - 1]))
        )
    crt_checks = 0
    for N in range(1, 301):
        r = 28 * pow(5, -1, 1 << N) % (1 << N)
        while r < 4:
            r += 1 << N
        require(r % 2 == 0, "r % 2 == 0")
        if N >= 4:
            require(5 * r - 28 >= 1 << N, "5 * r - 28 >= 1 << N")
        for _, _, w in rational_rows[:N]:
            require(
                max(abs(w.numerator), w.denominator) <= r**5,
                "max(abs(w.numerator), w.denominator) <= r ** 5",
            )
            crt_checks += 1
    integer28, _ = integer_orbit(27)
    D = full_envelope(integer28)
    rows28, zs, ys, _, _ = shadows(28, len(integer28) + 4, replay=True)
    zero_lift = []
    for t in (5, 6):
        K, B, w = rows28[t - 1]
        require(28 % (1 << t) == 28, "28 % (1 << t) == 28")
        require(
            D[t] == 3 * depth(integer28[t] + 1), "D[t] == 3 * depth(integer28[t] + 1)"
        )
        zero_lift.append(
            dict(
                t=t,
                z=int(zs[t]),
                y=int(ys[t - 1]),
                K=K,
                B=str(B),
                shadow=str(w),
                height=max(abs(w.numerator), w.denominator),
                source_D=D[t],
                source_depth=depth(integer28[t] + 1),
            )
        )
    stopping_checks = 0
    for n in range(3, 10002, 2):
        src, os = integer_orbit(n)
        out, vo = integer_orbit((n - 1) // 2)
        ts, to = (len(src) - 1, len(out) - 1)
        hdiff = F(2 * os - ts, 2) - F(2 * vo - to, 2)
        t = max(ts, to + 1) + 2
        Ot = os + (t - ts + 1) // 2
        Vt = vo + (t - 1 - to + 1) // 2
        K = Ot - Vt
        require(0 <= K - hdiff <= 1, "0 <= K - hdiff <= 1")
        L = math.ceil(math.log2(n + 1))
        cap = L * (10 * math.log(n + 1, 3) + 4)
        require(abs(os - F(ts, 2)) <= cap, "abs(os - F(ts, 2)) <= cap")
        time_cap = (math.log(n) + cap * math.log(10 / 3)) / (math.log(6 / 5) / 2)
        require(ts <= time_cap, "ts <= time_cap")
        stopping_checks += 1
    result = dict(
        prefix_height_checks=count,
        rational_formula_checks=20,
        finite_rational_lift_price_checks=crt_checks,
        zero_lift_shallow_pd=zero_lift,
        stopping_identity_checks=stopping_checks,
        negative_count_family_checks=len(count_family),
        negative_count_family_first=count_family[0],
        negative_count_family_last=count_family[-1],
        negative_carry_family=negative_family,
        independent_sign_witnesses=sign_witnesses,
    )
    return result
