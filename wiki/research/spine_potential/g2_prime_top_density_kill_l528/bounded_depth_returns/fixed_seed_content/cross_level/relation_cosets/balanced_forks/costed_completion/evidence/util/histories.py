"""Exact shifted histories and complete original-prefix rows."""

from math import gcd


def v2(n):
    n = abs(n)
    if not n:
        raise AssertionError('Exact obligation: n')
    return (n & -n).bit_length() - 1


def odd(n):
    n = abs(n)
    return n >> v2(n)


def prime_to_6(n, p=3):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    while n % p == 0:
        n //= p
    return n


def history(z0, p, steps, stop_cycle=True):
    zs, bs, A, E = ([z0], [], [1], [0])
    seen = set()
    for t in range(steps):
        z = zs[-1]
        if stop_cycle and z in seen:
            break
        seen.add(z)
        b = int(z % 2 == 0)
        bs.append(b)
        zs.append(p * z // 2 if b else (z + 1) // 2)
        A.append(p * A[-1] if b else A[-1])
        E.append(p * E[-1] if b else E[-1] + 2**t)
    return (zs, bs, A, E)


def image(H, ts, c, shift):
    zs, bs, A, E = H
    N = max(ts) + shift
    return [
        sum((ci * X[t + shift] * 2 ** (N - t - shift) for t, ci in zip(ts, c)))
        for X in (A, E)
    ]


def pd_times(zs, horizon):
    ds = [v2(z) if z else 0 for z in zs[: horizon + 1]]
    best = -(10**18)
    out = [False] * (horizon + 1)
    for t in range(horizon, -1, -1):
        h = 3 * ds[t] - 2 * t
        if h >= best:
            out[t] = True
            best = h
    return (ds, out)


def segment_content(H, u, v):
    zs, bs, A, E = H
    n = v - u
    o_mult = A[v] // A[u]
    Ew = 2**n * zs[v] - o_mult * zs[u]
    D = 2**n - o_mult
    return gcd(D, Ew)
