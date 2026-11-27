"""Exact rational column programs for finite, explicitly bounded ordinary fixtures."""

def need(ok, message):
    if not ok:
        raise ValueError(message)
import json, sys, time
from fractions import Fraction as F
from itertools import combinations
from math import gcd

def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1

def v3(x):
    x = abs(x)
    c = 0
    while x and x % 3 == 0:
        x //= 3
        c += 1
    return c

def orbit(z, steps):
    zs = [z]
    ps = [(1, 0)]
    for t in range(steps):
        y = zs[-1]
        a, E = ps[-1]
        if y % 2 == 0:
            zs.append(3 * y // 2)
            ps.append((3 * a, 3 * E))
        else:
            zs.append((y + 1) // 2)
            ps.append((a, E + 2 ** t))
        need(ps[-1][0] * z + ps[-1][1] == 2 ** (t + 1) * zs[-1], 'literal prefix or finite fixture condition')
    return (zs, ps)

def steps_to_cycle(z, max_steps=100000):
    """Stop only on the declared cycle; exhaustion is a failed finite test."""
    y = z
    for s in range(max_steps + 1):
        if y in (2, 3):
            return s
        y = 3 * y // 2 if y % 2 == 0 else (y + 1) // 2
    raise ValueError(f'fixture exceeds cycle-check limit {max_steps}')

def pd_flags(zs):
    """M_t = max_k 3 v2(z_(t+k)) - 2k, exact on an orbit ending in the 2,3 cycle."""
    n = len(zs)
    need(zs[-1] in (2, 3), 'literal prefix or finite fixture condition')
    M = [0] * n
    M[-1] = 3 if zs[-1] == 2 else 1
    for t in range(n - 2, -1, -1):
        M[t] = max(3 * v2(zs[t]), M[t + 1] - 2)
    return [M[t] == 3 * v2(zs[t]) for t in range(n)]

def det(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - b[0] * (a[1] * c[2] - a[2] * c[1]) + c[0] * (a[1] * b[2] - a[2] * b[1])

def cols(z, ps, T, U):
    return {t: (ps[t][0] * z + ps[t][1], ps[t + 1][0], ps[t + 1][0] * z + ps[t + 1][1]) for t in range(T, U + 1)}

def Kc(ps, t):
    return ps[t + 1][0] + ps[t + 1][1]

def best_p(z, nu):
    x = F(-2 ** nu, z)
    k = x.numerator // x.denominator
    cands = [c for c in range(k - 3, k + 4) if c % 2]
    return min(cands, key=lambda p: abs(p) + abs(2 ** nu + z * p))

def lp(z, ps, T, U, target, mode):
    """Exact min over nonsingular triples. mode 'end': K_last*||x||_1; 'col': sum K_t|x_t|."""
    A = cols(z, ps, T, U)
    best = None
    for tri in combinations(range(T, U + 1), 3):
        a, b, c = (A[t] for t in tri)
        D = det(a, b, c)
        if not D:
            continue
        xs = [F(det(target, b, c), D), F(det(a, target, c), D), F(det(a, b, target), D)]
        act = [t for t, x in zip(tri, xs) if x]
        if mode == 'end':
            score = Kc(ps, max(act)) * sum((abs(x) for x in xs))
        else:
            score = sum((Kc(ps, t) * abs(x) for t, x in zip(tri, xs)))
        if best is None or score < best[0]:
            best = (score, tri, xs)
    return best

def dual_for(z, ps, T, U, target, tri, xs, mode):
    """Recover an optimal dual beta for the basis (normalized so |A_t.beta|<=cost_t)."""
    from itertools import product
    A = cols(z, ps, T, U)
    rows = [A[t] for t in tri]
    if mode == 'end':
        jl = max((t for t, x in zip(tri, xs) if x))
        w = [Kc(ps, jl)] * 3
    else:
        w = [Kc(ps, t) for t in tri]
    zero = [i for i, x in enumerate(xs) if not x]
    for sg in product([-1, 1], repeat=len(zero)):
        it = iter(sg)
        s = [(1 if x > 0 else -1) if x else next(it) for x in xs]
        rhs = [F(s[i] * w[i]) for i in range(3)]
        M = [list(r) for r in rows]
        Mt = [[M[0][0], M[1][0], M[2][0]], [M[0][1], M[1][1], M[2][1]], [M[0][2], M[1][2], M[2][2]]]
        Dt = det(*Mt)
        beta = [F(det(rhs, Mt[1], Mt[2]), Dt), F(det(Mt[0], rhs, Mt[2]), Dt), F(det(Mt[0], Mt[1], rhs), Dt)]
        jlast = max((t for t, x in zip(tri, xs) if x)) if mode == 'end' else U
        ok = True
        for t in range(T, (jlast if mode == 'end' else U) + 1):
            lim = Kc(ps, jlast) if mode == 'end' else Kc(ps, t)
            if abs(sum((u * v for u, v in zip(beta, A[t])))) > lim:
                ok = False
                break
        if ok:
            return beta
    return None

def triangle_dual(z, p, nu):
    r = 2 ** nu + z * p
    delta = 1 if p > 0 else -1
    mu = (1 if r > 0 else -1) if r else 0
    return (F(0), F(mu * z + delta), F(-mu))

def height(z, p, nu):
    return abs(p) + abs(2 ** nu + z * p)

def check_triangle(z, ps, T, H, p, nu):
    beta = triangle_dual(z, p, nu)
    A = cols(z, ps, T, H)
    worst = F(0)
    for t in range(T, H + 1):
        val = abs(sum((u * v for u, v in zip(beta, A[t]))))
        ratio = val / Kc(ps, t)
        need(ratio <= 1, (z, t))
        worst = max(worst, ratio)
    target = (0, p, -2 ** nu)
    need(sum((u * v for u, v in zip(beta, target))) == height(z, p, nu), 'literal prefix or finite fixture condition')
    return worst
