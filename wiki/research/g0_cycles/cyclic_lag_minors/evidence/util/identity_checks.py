"""Targeted exact checks of the identities and repaired normalization."""

from fractions import Fraction as F
from math import gcd
import random
from arithmetic import cycle, N, v, tri
from triangle_identities import CE, block, det3
from minor_windows import L2171, bareiss
from fixed_divisors import affine, fast_core, fixed_divisor
from directional_series import coeffs, past


def require(test, detail):
    if not test:
        raise RuntimeError(detail)


def quadratic_content(w, rows, lag, m=3, c=1):
    cut = rows[0]
    pos = [(r - cut) % len(w) for r in rows]
    ab = affine(w, cut, max(pos) + lag, m, c)
    E = ab[-1][2]
    uv = [(a << E - e, b << E - e) for a, b, e in ab]
    r, s, t = pos
    a, b = (uv[s][0] - uv[r][0], uv[s][1] - uv[r][1])
    aa, bb = (uv[t][0] - uv[r][0], uv[t][1] - uv[r][1])
    cc, dd = (uv[t + lag][0] - uv[r + lag][0], uv[t + lag][1] - uv[r + lag][1])
    cc0, dd0 = (uv[s + lag][0] - uv[r + lag][0], uv[s + lag][1] - uv[r + lag][1])
    A = a * cc - aa * cc0
    B = a * dd + b * cc - aa * dd0 - bb * cc0
    C = b * dd - bb * dd0
    return (fast_core(gcd(A, B, C)), (A, B, C), E)


def normalization_checks():
    rng = random.Random(2950)
    controls = [
        (L2171, 3, 1),
        ([1, 1, 3], 3, 1),
        ([1, 1, 3], 3, 5),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        ([1, 1, 1, 2, 1, 1, 4], 3, 1),
        ([1, 1, 5], 5, 1),
        ([1, 3, 3], 5, 1),
    ]
    cnt = 0
    for w, m, c in controls:
        _, _, x = cycle(w, m, c)
        for _ in range(120):
            rows = sorted(rng.sample(range(len(w)), 3))
            lag = rng.randrange(1, min(4, len(w)))
            g, abc, E = quadratic_content(w, rows, lag, m, c)
            gd, *_ = fixed_divisor(w, rows, [(), (0,), (lag,)], m, c)
            require(g == gd, ("content versus Newton values", rows, lag, g, gd))
            th = det3([(1, x[i], x[(i + lag) % len(w)]) for i in rows])
            seed = x[rows[0]]
            A, B, C = abc
            require(
                A * seed**2 + B * seed + C == th * (1 << 2 * E),
                ("polynomial at cyclic seed", rows, lag),
            )
            if th and x[0].denominator == 1:
                require(N(th) / g >= 1, ("integer control", w, rows, lag))
            cnt += 1
    print(
        "Quadratic content, Newton fixed divisor, and cyclic evaluation:", cnt, "checks"
    )


def residual_counterexample():
    w = [2, 2, 2, 1, 1, 3, 2, 1, 2, 3, 3, 1, 1, 2, 1, 1, 2, 1, 2, 1, 1]
    D, S, x = cycle(w)
    r, s, t = (2, 6, 9)
    C, E = CE(block(w, r, 2))
    R = 2**E * x[t + 2] - 9 * x[t] - C
    require((D, S) == (23899385165, 474748871629), "fixed point data")
    require(min(x) > 1 and len(set(x)) == len(w), "positive primitive witness")
    require(
        block(w, r, 2) == block(w, s, 2) == (2, 1) and block(w, t, 2) == (3, 3),
        "blocks",
    )
    require(N(R) == F(14811177239, 23899385165), "small residual")
    th = tri(x, [r, s, t], 2)
    require(th == F(1, 2**E) * (x[s] - x[r]) * R, "shared-block identity")
    require(N(th) < N(x[s] - x[r]), "multi-switch improvement")
    print("Multiple-switch residual counterexample verified; all labels exceed one")


def local_minimum_selection():
    accepted = 0
    for m in range(33, 100000, 2):
        if m % 4 != 3:
            continue
        r = v(m + 1, 2) - 1
        x = [F(m)]
        w = []
        for j in range(max(r + 1, 3)):
            y = 3 * int(x[-1]) + 1
            a = v(y, 2)
            w.append(a)
            x.append(F(y, 2**a))
        if min(x) < m:
            continue
        if r == 1:
            require(w[:3] == [1, 2, 1], ("forced local word", m, w))
            rows = [0, 1, 2]
            theta = (x[2] - x[0]) * x[2]
            H = F(9, 4) * (m + 1)
        else:
            rows = [r - 2, r - 1, r]
            theta = F(2 - 2 ** w[r], 2) * (x[r - 1] - x[r - 2]) * x[r + 1]
            H = F(3, 2) ** r * (m + 1)
        got = det3([(1, x[i], x[i + 1]) for i in rows])
        require(got == theta and got != 0, ("nonvanishing", m))
        require(all((x[i] <= H and x[i + 1] <= H for i in rows)), ("height", m))
        require(abs(got) <= 2 * H**2 and N(got) >= m, ("norm and height", m))
        accepted += 1
    print(
        "Minimum-anchored nonzero triangle checked on",
        accepted,
        "guarded ordinary windows",
    )


if __name__ == "__main__":
    normalization_checks()
    residual_counterexample()
    local_minimum_selection()
