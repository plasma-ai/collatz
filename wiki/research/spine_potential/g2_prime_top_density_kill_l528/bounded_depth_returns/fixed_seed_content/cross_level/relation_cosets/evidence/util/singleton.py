"""Exact singleton first-split formulas on actual finite integer histories.

Includes the 3x-1 and 5x+1 controls and a convergent, globally shallow-pd
family. Nothing here is an infinite divergent source.
"""

from itertools import combinations
from math import gcd

from sympy import discrete_log

from .checks import require
from .cosets import egcd, image, kernel_basis
from .optimization import max_content
from .relations import history, v2


def determinant3(columns):
    a, b, c = columns
    return (b[1] - a[1]) * (c[2] - a[2]) - (c[1] - a[1]) * (b[2] - a[2])


def delta(columns):
    return gcd(*(determinant3(cs) for cs in combinations(columns, 3)))


def split_basis(hist, ts):
    vals = [hist[0][t] for t in ts]
    C = kernel_basis(vals)
    indices = [i for i, c in enumerate(C) if image(hist, ts, c, 0)[0]]
    if not indices:
        return None
    idx = indices[0]
    C[0], C[idx] = (C[idx], C[0])
    for j in range(1, len(C)):
        a, b = (image(hist, ts, C[0], 0)[0], image(hist, ts, C[j], 0)[0])
        if not b:
            continue
        g, s, t = egcd(a, b)
        old0, oldj = (C[0], C[j])
        C[0] = [s * x + t * y for x, y in zip(old0, oldj)]
        C[j] = [-(b // g) * x + a // g * y for x, y in zip(old0, oldj)]
    d = image(hist, ts, C[0], 0)[0]
    if d < 0:
        C[0], d = ([-x for x in C[0]], -d)
    return (d, C)


def probe(z0, ts, p=3, sigma=1):
    hist = history(z0, p, sigma, steps=max(ts) + 100)
    end = len(hist[1]) - max(ts)
    k = next((k for k in range(end) if len({hist[1][t + k] for t in ts}) > 1))
    bits = [hist[1][t + k] for t in ts]
    singletons = [i for i, b in enumerate(bits) if bits.count(b) == 1]
    if not singletons:
        return None
    i = singletons[0]
    split = split_basis(hist, ts)
    if split is None:
        return None
    d, C = split
    N, L, s = (max(ts), max(ts) + k, ts[i] + k)
    columns = [[1, hist[2][t] * 2 ** (N - t), hist[3][t] * 2 ** (N - t)] for t in ts]
    Delta = delta(columns)
    Delta_without = delta(columns[:i] + columns[i + 1 :])
    gap = gcd(*(hist[0][t] - hist[0][ts[0]] for t in ts[1:]))
    require(Delta == 2**N * gap * d, 'singleton: Delta == 2 ** N * gap * d')
    q = gcd(*(c[i] for c in C[1:]))
    require(Delta_without == Delta * q, 'singleton: Delta_without == Delta * q')
    r = C[0][i]
    require(r % 2 == q % 2 == 0, 'singleton: r % 2 == q % 2 == 0')
    ones = sum(hist[1][ts[0] : ts[0] + k])
    baseline = 1 if bits[i] else p
    epsilon = 1 if bits[i] else -1
    a = baseline * p**ones * d
    W = [
        (p - 1) * hist[2][s] * 2 ** (L - s),
        ((p - 1) * hist[3][s] - sigma * 2**s) * 2 ** (L - s),
    ]
    f = image(hist, ts, C[0], k + 1)
    require(
        f == [a + epsilon * r * W[0], -a * z0 + epsilon * r * W[1]],
        'singleton: f == [a + epsilon * r * W[0], -a * z0 + epsilon * r * W[1]]',
    )
    for c in C[1:]:
        require(
            image(hist, ts, c, k + 1) == [epsilon * c[i] * x for x in W],
            'singleton: image(hist, ts, c, k + 1) == [epsilon * c[i] * x for x in W]',
        )
    Ew = W[0] * z0 + W[1]
    require(
        Ew == 2**L * ((p - 1) * hist[0][s] - sigma),
        'singleton: Ew == 2 ** L * ((p - 1) * hist[0][s] - sigma)',
    )
    gw = gcd(*W)
    wp = [x // gw for x in W]
    nu = wp[0] * z0 + wp[1]
    require(
        wp[0] * f[1] - wp[1] * f[0] == -a * nu,
        'singleton: wp[0] * f[1] - wp[1] * f[0] == -a * nu',
    )
    record = dict(
        z0=z0,
        p=p,
        sigma=sigma,
        times=ts,
        mismatch=k,
        singleton_index=i,
        singleton_time=s,
        singleton_value=hist[0][s],
        initial_kernel_generator=d,
        formal_minor_gcd=Delta,
        value_difference_gcd=gap,
        coefficient_residue=r,
        coefficient_step=q,
        kernel_multiplier_after_split=a,
        branch_difference=W,
        branch_content=gw,
        branch_primitive=wp,
        generator_image=f,
        formal_image_rank=int(q > 0),
        branch_evaluation=Ew,
        determinant=-a * nu,
    )
    if q:
        v = [epsilon * q * x for x in W]
        h = gcd(*v)
        primitive = [x // h for x in v]
        _, alpha, beta = egcd(*primitive)
        rr = alpha * f[0] + beta * f[1]
        D = primitive[0] * f[1] - primitive[1] * f[0]
        G = max_content(rr, h, D)
        g0 = gcd(h, G)
        period = G // g0
        j0 = -rr // g0 * pow(h // g0, -1, period) % period if period > 1 else 0
        for j in (j0, j0 + period, j0 - period):
            require(
                gcd(f[0] + j * v[0], f[1] + j * v[1]) == G,
                'singleton: gcd(f[0] + j * v[0], f[1] + j * v[1]) == G',
            )
        record['maximal_content'] = G
        record['maximal_content_progression'] = [j0, period]
    return record


def convergent_family():
    word = [int(c) for c in '1101100110110110']
    A, E = (1, 0)
    for t, b in enumerate(word):
        if b:
            A, E = (3 * A, 3 * E)
        else:
            E += 2**t
    target = (E * pow(2 ** len(word), -1, A) - 1) % A
    k0 = int(discrete_log(A, target, 2))
    period = 2 * A // 3
    require(pow(2, period, A) == 1, 'singleton: pow(2, period, A) == 1')
    records = []
    for k in (k0, k0 + period):
        z0 = (2 ** len(word) * (2**k + 1) - E) // A
        hist = history(z0, steps=len(word) + 2)
        require(hist[1][: len(word)] == word, 'singleton: hist[1][:len(word)] == word')
        require(
            hist[0][len(word)] == 2**k + 1,
            'singleton: hist[0][len(word)] == 2 ** k + 1',
        )
        ts = [0, 3, 7, 10]
        require(
            all((v2(hist[0][t]) == 2 for t in ts)),
            'singleton: all((v2(hist[0][t]) == 2 for t in ts))',
        )
        rec = probe(z0, ts)
        require(
            rec and rec['coefficient_step'] > 0,
            "singleton: rec and rec['coefficient_step'] > 0",
        )
        records.append(
            dict(
                word=''.join(map(str, word)),
                terminal_k=k,
                k_period=period,
                source_bit_length=z0.bit_length(),
                times=ts,
                mismatch=rec['mismatch'],
                singleton_index=rec['singleton_index'],
                initial_kernel_generator=rec['initial_kernel_generator'],
                coefficient_step=rec['coefficient_step'],
                coefficient_residue_mod_step=rec['coefficient_residue']
                % rec['coefficient_step'],
                branch_primitive=rec['branch_primitive'],
                maximal_content_bits=rec['maximal_content'].bit_length(),
            )
        )
    return records
