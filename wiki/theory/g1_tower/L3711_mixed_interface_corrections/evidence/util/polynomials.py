"""Exact sparse polynomial products, full Gram energies and orbit controls."""
from checks import require
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import argparse
from itertools import product
import json
import time
import sympy as sp

def orbit(n, count, a=3, c=1):
    out = []
    for _ in range(count):
        out.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return out

def until_repeat(n, a=3, c=1, cap=2000):
    out, seen = ([], set())
    while n not in seen and len(out) < cap:
        seen.add(n)
        out.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return out

def clean(p):
    return {z: v for z, v in p.items() if v}

def multiply(p, q, group):
    r = defaultdict(int)
    for (t, x), v in p.items():
        for (k, y), w in q.items():
            z = x + y if group in ('add', 'laurent') else x * y
            r[t + k, z] += v * w
    return clean(r)

def inner(p, q):
    if len(p) > len(q):
        p, q = (q, p)
    return sum((v * q.get(z, 0) for z, v in p.items()))

def adjoint(f, g, group, free):
    r = defaultdict(int)
    for (t, x), v in g.items():
        for (k, y), w in f.items():
            d = t - k
            if d < 0 or (free and d == 0):
                continue
            z = x - y if group in ('add', 'laurent') else x / y
            if group == 'add' and z < 0:
                continue
            r[d, z] += v * w
    return clean(r)

def add(p, q):
    r = dict(p)
    for z, v in q.items():
        r[z] = r.get(z, 0) + v
    return clean(r)

def fit(xs, mode='shared', rounds=2, a=3, c=1):
    group = 'add' if mode == 'original' else 'laurent' if mode == 'depth' else 'mul'
    identity = 0 if group in ('add', 'laurent') else Q(1)
    one = {(0, identity): 1}
    if mode == 'original':
        f = {(t, x): 1 for t, x in enumerate(xs)}
        q = one
    elif mode == 'untwisted':
        ys, scale = ([], Q(1))
        for x in xs:
            ys.append(scale * x)
            scale *= Q(2, a if x % 2 else 1)
        f = {(t, y): 1 for t, y in enumerate(ys)}
        q = {(0, Q(1)): 1, (1, Q(1)): -1}
    elif mode == 'depth':
        ds = []
        for x in xs:
            y = (a - 2) * x + c
            require(y > 0, 'y > 0')
            ds.append((y & -y).bit_length() - 1)
        f = {(t, d): 1 for t, d in enumerate(ds)}
        q = {(0, 0): 1, (1, 0): -1, (1, -1): -1, (2, -1): 1}
    else:
        ys = [(a - 2) * x + (c if x % 2 else 0) for x in xs]
        require(all((y > 0 for y in ys)), 'all((y > 0 for y in ys))')
        f = {(t, Q(y)): 1 for t, y in enumerate(ys)}
        q = {(0, Q(1)): 1, (1, Q(a, 2)): -1, (1, Q(1, 2)): -1, (2, Q(a, 4)): 1}
    g = multiply(q, f, group)
    p = one
    basis, images, results = ([], [], [])
    for depth in range(rounds + 1):
        basis.append(p)
        images.append((multiply(q, p, group), multiply(g, p, group)))
        gram = sp.Matrix([[inner(v[0], w[0]) + inner(v[1], w[1]) for w in images] for v in images])
        if depth == 0:
            coefs = [sp.Integer(1)]
        else:
            block = gram[1:, 1:]
            if block.det() == 0:
                break
            coefs = [sp.Integer(1)] + list(-block.inv() * gram[1:, 0])
        energy = (sp.Matrix(coefs).T * gram * sp.Matrix(coefs))[0]
        h = {}
        for b, coeff in zip(basis, coefs):
            for z, v in b.items():
                h[z] = h.get(z, 0) + coeff * v
        h = clean(h)
        require(h[0, identity] == 1, 'h[0, identity] == 1')
        if group != 'add':
            require(all((t > 0 or (t, x) == (0, identity) for t, x in h)), 'all((t > 0 or (t, x) == (0, identity) for t, x in h))')
        qh = multiply(q, h, group)
        gh = multiply(g, h, group)
        require(inner(qh, qh) + inner(gh, gh) == energy, 'inner(qh, qh) + inner(gh, gh) == energy')
        require(multiply(qh, f, group) == gh, 'multiply(qh, f, group) == gh')
        results.append({'depth': depth, 'support_k': len(h), 'support_h': len(qh), 'support_hF': len(gh), 'energy': str(energy), 'energy_float': float(energy), 'coefficients_in_krylov_basis': [str(v) for v in coefs], 'max_time_hF': max((t for t, _ in gh))})
        if depth == rounds:
            break
        p = add(adjoint(q, images[-1][0], group, group != 'add'), adjoint(g, images[-1][1], group, group != 'add'))
        if group == 'add':
            p.pop((0, 0), None)
        if not p:
            break
        require(len(p) < 300000, 'len(p) < 300000')
    return {'mode': mode, 'N': len(xs), 'a': a, 'c': c, 'seed': xs[0], 'transitions': sum((x % 2 != y % 2 for x, y in zip(xs, xs[1:]))), 'boundary_rows': len({t for t, _ in g}), 'initial_boundary_energy': inner(g, g), 'fits': results}

def core(x, primes=(2, 3)):
    for p in primes:
        while x % p == 0:
            x //= p
    return x

def toll_test(n, a=3, c=1, cap=2000):
    xs = until_repeat(n, a, c, cap)
    tolls = [xs[t] for t in range(1, len(xs)) if xs[t - 1] % 2 and (not xs[t] % 2)]
    cores = [core(z, (2, a)) for z in tolls]
    require(a in (3, 5), 'a in (3, 5)')
    require(all((z % a != 0 for z in tolls)), 'all((z % a != 0 for z in tolls))')
    starts = [x for t, x in enumerate(xs) if x % 2 and (t == 0 or not xs[t - 1] % 2)]
    odd_cores = [core((a - 2) * x + c, (2, a)) for x in starts if (a - 2) * x + c > 0]
    common = sorted(set(cores) & set(odd_cores))
    return {'seed': n, 'a': a, 'c': c, 'distinct_prefix': len(xs), 'tolls': len(tolls), 'repeated_toll_cores': len(cores) - len(set(cores)), 'repeated_odd_cores': len(odd_cores) - len(set(odd_cores)), 'common_toll_and_odd_cores': common[:20], 'common_count': len(common)}

def mahler_test(xs, a=3, c=1):
    f2 = {(t, 2 * x): 1 for t, x in enumerate(xs)}
    rhs = {(0, 2 * xs[0]): 1}
    for t, x in enumerate(xs[:-1]):
        e = x if x % 2 == 0 else a * x + c
        rhs[t + 1, e] = rhs.get((t + 1, e), 0) + 1
    require(f2 == rhs, 'f2 == rhs')
    all_rhs = {(0, 2 * xs[0]): 1}
    for t, x in enumerate(xs):
        e = x if x % 2 == 0 else a * x + c
        all_rhs[t + 1, e] = all_rhs.get((t + 1, e), 0) + 1
    last = xs[-1] // 2 if xs[-1] % 2 == 0 else (a * xs[-1] + c) // 2
    all_rhs[len(xs), 2 * last] -= 1
    require(clean(all_rhs) == f2, 'clean(all_rhs) == f2')

def shared_boundary_identity(xs, a=3, c=1):
    """Full mixed identity using the same character family for both branches."""
    ro, re = (Q(a, 2), Q(1, 2))
    one = {(0, Q(1)): 1}
    ao = {(0, Q(1)): 1, (1, ro): -1}
    ae = {(0, Q(1)): 1, (1, re): -1}
    q = multiply(ao, ae, 'mul')
    ys = [(a - 2) * x + (c if x % 2 else 0) for x in xs]
    require(min(ys) > 0, 'min(ys) > 0')
    f = {(t, Q(y)): 1 for t, y in enumerate(ys)}
    initial_other = ae if xs[0] % 2 else ao
    rhs = multiply({(0, Q(ys[0])): 1}, initial_other, 'mul')
    for t in range(1, len(xs)):
        if xs[t] % 2 == xs[t - 1] % 2:
            continue
        v = (a - 2) * xs[t]
        sign = 1 if xs[t] % 2 else -1
        jump = add(multiply(ae, {(t, Q(v + c)): sign}, 'mul'), multiply(ao, {(t, Q(v)): -sign}, 'mul'))
        rhs = add(rhs, jump)
    last_r = ro if xs[-1] % 2 else re
    last_other = ae if xs[-1] % 2 else ao
    rhs = add(rhs, multiply({(len(xs), last_r * ys[-1]): -1}, last_other, 'mul'))
    lhs = multiply(q, f, 'mul')
    require(lhs == rhs, 'lhs == rhs')
    flips = sum((x % 2 != y % 2 for x, y in zip(xs, xs[1:])))
    require(inner(q, q) + inner(lhs, lhs) == 8 + 4 * flips, 'inner(q, q) + inner(lhs, lhs) == 8 + 4 * flips')

def controls():
    rows = []
    for n, a, c, period in [(1, 3, 1, 2), (5, 3, -1, 3), (17, 3, -1, 11), (1, 5, 1, 5), (13, 5, 1, 7)]:
        for count in (1, period, 2 * period + 1, 100):
            xs = orbit(n, count, a, c)
            h = {(0, Q(1)): 1, (period, Q(1)): -1}
            ys = [(a - 2) * x + (c if x % 2 else 0) for x in xs]
            f = {(t, Q(y)): 1 for t, y in enumerate(ys)}
            hf = multiply(h, f, 'mul')
            en = inner(h, h) + inner(hf, hf)
            require(en <= 2 + 2 * period, 'en <= 2 + 2 * period')
            shared_boundary_identity(xs, a, c)
            rows.append({'seed': n, 'a': a, 'c': c, 'N': count, 'period': period, 'periodic_energy': en})
    for depth in (4, 16, 64):
        for count in (depth, depth + 3, 4 * depth):
            xs = orbit(2 ** depth, count)
            f = {(t, Q(x + x % 2)): 1 for t, x in enumerate(xs)}
            h = multiply({(0, Q(1)): 1, (1, Q(1, 2)): -1}, {(0, Q(1)): 1, (1, Q(1)): -1}, 'mul')
            hf = multiply(h, f, 'mul')
            en = inner(h, h) + inner(hf, hf)
            require(en <= 12, 'en <= 12')
            shared_boundary_identity(xs)
            rows.append({'seed': 2 ** depth, 'N': count, 'shallow_pd_mixed_energy': en})
    return rows

def identities():
    tested = 0
    for a, c in ((3, 1), (3, -1), (5, 1), (5, -1)):
        fixed = Q(-c, a - 2)
        for length in range(1, 11):
            for word in product((0, 1), repeat=length):
                slope, intercept = (Q(1), Q(0))
                for bit in word:
                    slope = (a if bit else 1) * slope / 2
                    intercept = (a * intercept + c if bit else intercept) / 2
                if 0 in word:
                    require(slope * fixed + intercept != fixed, 'slope * fixed + intercept != fixed')
                if 1 in word:
                    require(intercept != 0, 'intercept != 0')
                tested += 1
        for n in range(2, 102):
            xs = orbit(n, 12, a, c)
            if a == 3 and c == -1 and (1 in xs):
                continue
            shared_boundary_identity(xs, a, c)
            mahler_test(xs, a, c)
    ds = [d for i in range(1, 101) for d in range(i, -1, -1)]
    checked = 0
    for i in range(1, 26):
        start = (i - 1) * (i + 2) // 2
        for j in range(i + 1):
            t = start + j
            observed = max((3 * ds[r] - 2 * (r - t) for r in range(t, len(ds))))
            expected = max(3 * (i - j), i + 1 + 2 * j)
            require(observed == expected, 'observed == expected')
            require((observed == 3 * ds[t]) == (5 * j <= 2 * i - 1), '(observed == 3 * ds[t]) == (5 * j <= 2 * i - 1)')
            checked += 1
    down = fit([4, 2], 'original', 2)
    require(len(down['fits']) == 1 and down['fits'][0]['energy'] == '3', "len(down['fits']) == 1 and down['fits'][0]['energy'] == '3'")
    f = {(t, 1): 1 for t in range(100)}
    h = {(0, 0): 1, (1, 0): -1}
    hf = multiply(h, f, 'add')
    require(inner(h, h) + inner(hf, hf) == 4, 'inner(h, h) + inner(hf, hf) == 4')
    return [{'affine_word_cases': tested, 'formal_pd_rows': checked, 'source_4_N2_bidisk_energy': 3, 'signed_fixed_point_energy': 4}]
