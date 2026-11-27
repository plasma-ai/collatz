"""Exact exit identities/ranks and full-norm correction first tests.

The fixed seeds are finite tests only. No infinite H1 source is asserted.
All polynomials use keys (time, positive rational character argument).
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
from sympy import factorint
from . import rings as R
OUT = Path(__file__).resolve().parents[1] / 'output'

def dot(p, q):
    return sum((z * q.get(m, Q(0)) for m, z in p.items()), Q(0))

def distinct_orbit(n, a=3, c=1, cap=2000):
    xs, seen, x = ([], {}, n)
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        x = x // 2 if x % 2 == 0 else (a * x + c) // 2
    return (xs, seen.get(x))

def census(n, N=None, a=3, c=1):
    all_xs, cycle_start = distinct_orbit(n, a, c)
    xs = all_xs if N is None else all_xs[:N]
    vs = [(a - 2) * x + c for x in xs]
    times = [t for t, x in enumerate(xs) if x % 2 == 0]
    absolute, timed, relative = (R.Rank(), R.Rank(), R.Rank())
    first = None
    relations = []
    identities = []
    for t in times:
        fac = {int(p): int(e) for p, e in factorint(vs[t]).items()}
        require(fac.get(2, 0) == 0, 'exact mathematical obligation')
        grew = absolute.add(fac)
        timed_vec = {**fac, 0: t}
        timed.add(timed_vec)
        if first is None:
            first = timed_vec
        rel = {p: timed_vec.get(p, 0) - first.get(p, 0) for p in set(timed_vec) | set(first)}
        relative.add(rel)
        if not grew:
            relations.append(dict(t=t, v=str(vs[t]), factors=fac))
    for i, j in zip(times, times[1:]):
        d = R.v2(vs[i] + c) - 1
        require(j - i == d + 1, 'exact mathematical obligation')
        require(2 ** (d + 1) * vs[j] == a ** d * (vs[i] + c), 'exact mathematical obligation')
        identities.append(dict(i=i, j=j, d=d, vi=str(vs[i]), vj=str(vs[j])))
    return dict(n=str(n), a=a, c=c, N=len(xs), even_rows=len(times), absolute_rank=len(absolute.basis), timed_rank=len(timed.basis), relative_timed_rank=len(relative.basis), dependent_rows=relations, successive_even_identities=identities, first_repeat_at=len(all_xs), cycle_start=cycle_start)

def correction(n, N, a=3, c=1):
    xs = R.orbit(n, a, c, N)
    vs = [(a - 2) * x + c for x in xs]
    Z = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1])}
    G = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1]) if xs[t] % 2 == 0}
    A = {(0, Q(1)): Q(1), (1, Q(a, 2)): Q(-1)}
    residual = R.mul(A, Z)
    E0 = R.norm(A) + R.norm(residual)
    P = {m: z for m, z in R.corr(G).items() if m[0] > 0}
    if not P:
        return dict(n=str(n), N=N, K=len(G), P_terms=0, full_seed_energy=str(E0))
    AP, RP = (R.mul(A, P), R.mul(residual, P))
    beta = dot(A, AP) + dot(residual, RP)
    gamma = R.norm(AP) + R.norm(RP)
    alpha = beta / gamma
    k = {(0, Q(1)): Q(1), **{m: -alpha * z for m, z in P.items()}}
    h, hZ = (R.mul(A, k), R.mul(residual, k))
    require(hZ == R.mul(h, Z), 'exact mathematical obligation')
    require(h.get((0, Q(1))) == 1, 'exact mathematical obligation')
    require(all((t > 0 or (t, r) == (0, 1) for t, r in h)), 'exact mathematical obligation')
    energy = R.norm(h) + R.norm(hZ)
    require(energy == E0 - beta * beta / gamma, 'exact mathematical obligation')
    GP = R.mul(G, P)
    bg = dot(G, GP)
    gg = R.norm(P) + R.norm(GP)
    ag = bg / gg
    hg = {(0, Q(1)): Q(1), **{m: -ag * z for m, z in P.items()}}
    Eg = R.norm(hg) + R.norm(R.mul(hg, G))
    EZg = R.norm(hg) + R.norm(R.mul(hg, Z))
    return dict(n=str(n), a=a, c=c, N=N, K=len(G), P_terms=len(P), full_seed_energy=str(E0), beta=str(beta), alpha=str(alpha), full_energy=str(energy), full_multiplier_norm=str(R.norm(h)), full_product_norm=str(R.norm(hZ)), terminal_time=max((t for t, _ in hZ)), stripped_optimal_ray_energy=str(Eg), same_stripped_trial_full_energy=str(EZg))

def exit_completion(n, a=3, c=1, cap=120):
    xs = R.orbit(n, a, c, cap)
    even = [i for i, x in enumerate(xs[:cap]) if x % 2 == 0]
    cuts = sorted(set([i + 1 for i in even[:5]] + [i + 1 for i in even[-2:]]))
    for N in cuts:
        actual = {(t, Q((a - 2) * xs[t] + c)): Q(1) for t in range(N)}
        reconstructed = defaultdict(Q)
        start = 0
        for e in [t for t in even if t < N]:
            v = (a - 2) * xs[e] + c
            for j in range(e - start + 1):
                reconstructed[e - j, Q(v) * Q(2, a) ** j] += 1
            start = e + 1
        require(dict(reconstructed) == actual, 'exact mathematical obligation')
    return dict(n=str(n), a=a, c=c, cuts=cuts)

def controls():
    out = []
    for a, c, n, p in ((3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 13, 7)):
        for N in (p, 3 * p + 1, 10 * p):
            xs = R.orbit(n, a, c, N)
            vs = [(a - 2) * x + c for x in xs]
            G = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1]) if xs[t] % 2 == 0}
            h = {(0, Q(1)): Q(1), (p, Q(1)): Q(-1)}
            energy = R.norm(h) + R.norm(R.mul(h, G))
            require(energy <= 2 + 2 * p, 'exact mathematical obligation')
            out.append(dict(n=n, a=a, c=c, p=p, N=N, energy=str(energy)))
    return out

def main():
    data = dict(censuses=[census(n) for n in (27, 2 ** 20 - 1, 2 ** 30 - 1, 837799)], completion=[exit_completion(n) for n in (27, 41, 2 ** 20 - 1, 2 ** 30 - 1)] + [exit_completion(5, 3, -1, 30), exit_completion(13, 5, 1, 35)], controls=controls(), corrections=[correction(n, N) for n, N in ((27, 32), (27, 64), (27, 68), (41, 2), (41, 8), (41, 10), (2 ** 20 - 1, 21), (2 ** 20 - 1, 60), (2 ** 20 - 1, 100), (2 ** 30 - 1, 31), (2 ** 30 - 1, 80))])
    (OUT / 'exit_tests.json').write_text(json.dumps(data, indent=2) + '\n')
    for r in data['censuses']:
        print('rank', {k: r[k] for k in ('n', 'N', 'even_rows', 'absolute_rank', 'timed_rank', 'relative_timed_rank')})
    for r in data['corrections']:
        print('correction', r)
    return data
if __name__ == '__main__':
    main()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
