"""Exact full-support arithmetic; all checks remain active under -O."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
import time

from arithmetic import orbit, mul, norm, require, solve_bareiss
from cycles import vertices, gram_min


def work(n, N, a=3, c=1):
    begun = time.monotonic()
    xs = orbit(n, N, a, c)
    keys = {(0, 0)}
    windows = []
    for start in range(N - 4):
        if all((x % 2 for x in xs[start : start + 4])):
            local, _ = vertices(xs[start : start + 5], a)
            keys.update(local)
            windows.append(start)
    keys = sorted(keys)
    auto = Counter(((j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs)))
    G = [
        [
            N + 1 if i == j else auto.get((t - v, x - y), 0)
            for j, (v, y) in enumerate(keys)
        ]
        for i, (t, x) in enumerate(keys)
    ]
    E, coeffs = gram_min(G)
    D = lcm(*(v.denominator for v in coeffs))
    h = {k: int(v * D) for k, v in zip(keys, coeffs) if v}
    F = {(t, x): 1 for t, x in enumerate(xs)}
    g = mul(h, F)
    require(E == Q(norm(h) + norm(g), D * D), 'E == Q(norm(h) + norm(g), D * D)')
    r = defaultdict(int, h)
    for (t, x), v in g.items():
        for j, y in enumerate(xs):
            if t >= j and x >= y:
                r[t - j, x - y] += v
    r = {k: v for k, v in r.items() if k != (0, 0) and v}
    require(
        all((r.get(k, 0) == 0 for k in keys[1:])),
        'all((r.get(k, 0) == 0 for k in keys[1:]))',
    )
    rg = mul(r, F)
    rr = norm(r)
    rr_energy = rr + norm(rg)
    eta = Q(rr, rr_energy)
    candidate = {k: rr_energy * v for k, v in h.items()}
    for k, v in r.items():
        candidate[k] = candidate.get(k, 0) - rr * v
    candidate = {k: v for k, v in candidate.items() if v}
    DD = D * rr_energy
    content = gcd(DD, *candidate.values())
    candidate = {k: v // content for k, v in candidate.items()}
    DD //= content
    cg = mul(candidate, F)
    new_E = Q(norm(candidate) + norm(cg), DD * DD)
    require(candidate[0, 0] == DD, 'candidate[0, 0] == DD')
    require(
        new_E == E - Q(rr * rr, D * D * rr_energy),
        'new_E == E - Q(rr * rr, D * D * rr_energy)',
    )
    result = {
        'n': str(n),
        'N': N,
        'a': a,
        'c': c,
        'windows': windows,
        'directions': len(keys) - 1,
        'spatial_gcd': gcd(*(x for t, x in keys)),
        'joint_energy': str(E),
        'joint_energy_decimal': float(E),
        'after_full_gradient': str(new_E),
        'after_full_gradient_decimal': float(new_E),
        'full_gradient_saving_decimal': float(E - new_E),
        'joint_multiplier_norm': str(Q(norm(h), D * D)),
        'final_multiplier_norm': str(Q(norm(candidate), DD * DD)),
        'joint_h': [[t, str(x), str(Q(v, D))] for (t, x), v in h.items()],
        'gradient_step': str(eta),
        'gradient_terms': len(r),
        'h_terms': len(candidate),
        'product_terms': len(cg),
        'last_h_time': max((t for t, x in candidate)),
        'last_product_time': max((t for t, x in cg)),
        'normalization': 'Original bidisk h(0,0)=1',
        'seconds': time.monotonic() - begun,
    }
    return result
