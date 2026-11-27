"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter
import json
from pathlib import Path


def step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def depth(x):
    return (x + 1 & -(x + 1)).bit_length() - 1


def horizon(x, d):
    h = 13 * (x + 1).bit_length()
    require(
        (x + 1) ** 3 * 27**h <= 2 ** (3 * d) * 32**h,
        "(x + 1) ** 3 * 27 ** h <= 2 ** (3 * d) * 32 ** h",
    )
    return h


def full_pd_at(xs, k):
    d = depth(xs[k])
    H = horizon(xs[k], d)
    require(k + H < len(xs), "k + H < len(xs)")
    for h in range(H + 1):
        if depth(xs[k + h]) > d + 2 * h // 3:
            return (False, h)
    return (True, H)


def glide(n):
    xs = [n]
    while True:
        y = step(xs[-1])
        if y < n:
            break
        require(y not in xs, "y not in xs")
        xs.append(y)
        require(len(xs) < 10000, "len(xs) < 10000")
    G = len(xs)
    maxH = max((horizon(x, depth(x)) for x in xs))
    while len(xs) < G + maxH + 1:
        xs.append(step(xs[-1]))
    starts = []
    certificates = []
    for k in range(G):
        if depth(xs[k]) <= 2:
            yes, witness = full_pd_at(xs, k)
            if yes:
                starts.append(k)
                certificates.append([k, depth(xs[k]), witness])
    X = 0
    for h in range(1, G):
        groups = Counter((xs[t + h] - xs[t] for t in range(G - h)))
        X += sum((m * (m - 1) // 2 for m in groups.values()))
    return dict(
        n=n,
        G=G,
        X=X,
        full_shallow_count=len(starts),
        full_shallow_starts=starts,
        pd_certificates=certificates,
        maximum_computed_time=len(xs) - 1,
        maximum_prefix_bits=max(xs[:G]).bit_length(),
    )


def quotient(n, q):
    Q = 1 << q
    require(n < Q, "n < Q")
    seen = {}
    xs = []
    y = n
    firstwrap = None
    while y not in seen:
        seen[y] = len(xs)
        xs.append(y)
        z = step(y)
        if z >= Q and firstwrap is None:
            firstwrap = len(xs) - 1
        y = z % Q
        require(len(xs) <= Q, "len(xs) <= Q")
    K = seen[y]
    p = len(xs) - K
    t = 0
    while (n + 1) * 3**t < Q * 2**t:
        t += 1
    guaranteed = t
    actual = [n]
    while len(actual) < max(guaranteed, 1):
        actual.append(step(actual[-1]))

    def at(j):
        return xs[j] if j < len(xs) else xs[K + (j - K) % p]

    require(
        all((at(j) == actual[j] for j in range(guaranteed))),
        "all((at(j) == actual[j] for j in range(guaranteed)))",
    )
    return dict(
        n=n,
        q=q,
        K=K,
        p=p,
        first_wrap=firstwrap,
        guaranteed_common_terms=guaranteed,
        quadratic_period_energy=2 + 2 * K + 2 * p,
    )


def run():
    out = {"glides": [], "quotients": []}
    for n in [27, 703, 10087, 63728127, 12235060455, 2081751768559]:
        row = glide(n)
        out["glides"].append(row)
    for n in [1, 16, 27, 703, (4**8 - 1) // 3, 2**14]:
        for q in sorted({max(n.bit_length(), k) for k in [5, 8, 12, 16, 20]}):
            row = quotient(n, q)
            out["quotients"].append(row)
    return out
