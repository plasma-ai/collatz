"""First test of fixed-window avoidance, and scope corrections for valuation formulas."""

from shared_exact import need, OUTPUT, UTIL
from fractions import Fraction as F
from itertools import product
from math import gcd, ceil
from pathlib import Path
import json
import sys

from shared_exact import cycle, load, CONTROLS, control_word, norm, strip
from pair_bounds import forward_bounds


def vp(z, p):
    z = F(z)
    need(z, "fixed_windows: z")
    a, b = abs(z.numerator), z.denominator
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    while b % p == 0:
        b //= p
        out -= 1
    return out


def local():
    w0 = [1, 1, 2, 1]
    L, E0 = len(w0), sum(w0)
    alphas, betas = [F(1)], [F(0)]
    for a in w0:
        alphas.append(3 * alphas[-1] / (1 << a))
        betas.append((3 * betas[-1] + 1) / (1 << a))
    forms = []
    for first in product(range(-3, 4), repeat=L):
        c = first + (-sum(first),)
        if abs(c[-1]) > 3 or not any(c) or gcd(*c) != 1:
            continue
        if next(v for v in c if v) < 0:
            continue
        A = sum(a * v for a, v in zip(alphas, c)) * (1 << E0)
        B = sum(b * v for b, v in zip(betas, c)) * (1 << E0)
        need(
            A.denominator == B.denominator == 1,
            "fixed_windows: A.denominator == B.denominator == 1",
        )
        forms.append((c, int(A), int(B)))
    S0 = int(betas[-1] * (1 << E0))
    for f in range(1, 40):
        x2 = ((1 << E0) * F(1, (1 << f) - 3) - S0) / 3**L
        if all(A == 0 or A * x2 + B != 0 for _, A, B in forms):
            break
    else:
        raise AssertionError("future centre not found")
    for b in range(1, 40):
        x3 = F(1, (1 << b) - 3)
        if all(A == 0 or A * x3 + B != 0 for _, A, B in forms):
            break
    else:
        raise AssertionError("past centre not found")
    target2 = max(vp(A * x2 + B, 2) - vp(A, 2) + 1 for _, A, B in forms if A)
    target3 = max(vp(A * x3 + B, 3) - vp(A, 3) + 1 for _, A, B in forms if A)
    T = max(1, ceil(F(target2 - E0, f)), target3)
    outputs = []
    for K, E in ((306, 485), (15601, 24727)):
        r = K - L - 2 * T - 1
        drop = E - E0 - (f + b) * T - r
        need(
            drop > max(f, b, *w0) and r > 0,
            "fixed_windows: drop > max(f, b, *w0) and r > 0",
        )
        w = w0 + [f] * T + [1] * r + [drop] + [b] * T
        S = total = 0
        for a in w:
            S = 3 * S + (1 << total)
            total += a
        D = (1 << E) - 3**K
        g = gcd(S, D)
        n0, d = S // g, D // g
        n = n0
        kept = {}
        smallest = n
        for i, a in enumerate(w):
            smallest = min(n, smallest)
            if i <= L or i in (L + T, L + T + 1):
                kept[i] = n
            z = 3 * n + d
            need(z & -z == 1 << a, "fixed_windows: z & -z == 1 << a")
            n = z >> a
        need(
            n == n0 and smallest > d and w.count(drop) == 1,
            "fixed_windows: n == n0 and smallest > d and (w.count(drop) == 1)",
        )
        x0 = F(n0, d)
        failures2 = failures3 = strict = zeros = constants = 0
        least = None
        for c, A, B in forms:
            value = sum(v * kept[i] for i, v in enumerate(c))
            actual = (A * x0 + B) / (1 << E0)
            need(actual == F(value, d), "fixed_windows: actual == F(value, d)")
            if A:
                failures2 += vp(A * x0 + B, 2) != vp(A * x2 + B, 2)
                failures3 += vp(A * x0 + B, 3) != vp(A * x3 + B, 3)
            else:
                constants += 1
            if not value:
                zeros += 1
                continue
            nv = F(strip(value), d)
            strict += nv < 1
            least = nv if least is None else min(nv, least)
        pair = kept[L + T + 1] - kept[L + T]
        need(
            0 < strip(pair) < d and d > 1,
            "fixed_windows: 0 < strip(pair) < d and d > 1",
        )
        need(failures2 == failures3 == 0, "fixed_windows: failures2 == failures3 == 0")
        outputs.append(
            dict(
                K=K,
                E=E,
                r=r,
                drop=drop,
                denominator_bits=d.bit_length(),
                min_height=float(F(smallest, d)),
                window_first_height=float(x0),
                window_forms=len(forms),
                strict_window_forms=strict,
                zeros=zeros,
                slope_zero_forms=constants,
                least_window_norm=float(least),
                distant_strict_pair=[L + T, L + T + 1],
                distant_pair_norm_below_one_millionth=strip(pair) * 10**6 < d,
                valuation_stability_failures=[failures2, failures3],
            )
        )
    return dict(
        window=w0,
        coefficient_bound=3,
        future_exponent=f,
        past_exponent=b,
        tail_length=T,
        future_limit=str(x2),
        past_limit=str(x3),
        tests=outputs,
    )


def corrections_and_ranks():
    records = []
    for name in ("W1", "W2", "F"):
        w = load(name)
        _, _, d, ns, xs = cycle(w)
        actual = [
            max(vp(ns[i] - ns[j], 2) for j in range(len(w)) if i != j)
            for i in range(len(w))
        ]
        predicted = list(forward_bounds(w))
        need(actual == predicted, "fixed_windows: actual == predicted")
        records.append(dict(name=name, positions=len(w), failures=0))
    for q, epsilon, states in CONTROLS:
        w = control_word(q, epsilon, states)
        actual = [
            max(vp(states[i] - states[j], 2) for j in range(len(w)) if i != j)
            for i in range(len(w))
        ]
        need(
            list(forward_bounds(w)) == actual,
            "fixed_windows: list(forward_bounds(w)) == actual",
        )
        need(
            all(norm(F(x - y)) >= 1 for x in states for y in states if x != y),
            "fixed_windows: all((norm(F(x - y)) >= 1 for x in states for y in states if x != y))",
        )
        records.append(dict(q=q, epsilon=epsilon, states=states, failures=0))
    need(vp(15 - 21, 3) == 1, "fixed_windows: vp(15 - 21, 3) == 1")
    need(
        norm(F(13 - 33)) == 5 and norm(F(33 - 83)) == 25,
        "fixed_windows: norm(F(13 - 33)) == 5 and norm(F(33 - 83)) == 25",
    )
    return dict(
        rotation_bound_replays=records,
        backward_unit_counterexample=dict(
            q=3,
            c=-3,
            states=[15, 21],
            word=[1, 2],
            v3_difference=1,
            unqualified_prediction=0,
        ),
        norm_conservation_counterexample=dict(
            q=5, c=1, states=[13, 33, 83], equal_forward_exponents=[1, 1], norms=[5, 25]
        ),
    )
