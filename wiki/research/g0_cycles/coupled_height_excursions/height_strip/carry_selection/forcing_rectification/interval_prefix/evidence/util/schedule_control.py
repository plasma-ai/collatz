"""Exact scheduled source reconstruction and full half-word enumeration."""
from itertools import combinations
from math import prod


def need(ok, what):
    if not ok:
        raise SystemExit("check failed: " + what)


def comps(total, parts):
    for cuts in combinations(range(1, total), parts - 1):
        b = (0,) + cuts + (total,)
        yield tuple(b[i + 1] - b[i] for i in range(parts))


def numer(ms, w):
    r, E = 0, 0
    for j, wj in enumerate(w):
        r = ms[j % len(ms)] * r + (1 << E)
        E += wj
    return r


def orbit(ms, e, x0):
    xs = [x0]
    for i, ei in enumerate(e):
        y = ms[i % len(ms)] * xs[-1] + 1
        need(y % (1 << ei) == 0 and (y >> ei) % 2 == 1, 'y % (1 << ei) == 0 and (y >> ei) % 2 == 1')
        xs.append(y >> ei)
    need(xs[-1] == x0, 'xs[-1] == x0')
    return xs[:-1]


def joint_modes(ms, e, xs, a):
    t = len(ms)
    h = [sum(e[i + j] for j in range(t)) - a for i in range(t)]
    h = h + [-v for v in h]
    ell = [max(-v, 0) for v in h]
    r = [max(v, 0) for v in h]
    P = [(1 << ell[i]) * xs[i] for i in range(2 * t)]
    Q = [(1 << r[i]) * xs[(i + t) % (2 * t)] for i in range(2 * t)]
    S = [P[i] + Q[i] for i in range(2 * t)]
    U = [P[i] - Q[i] for i in range(2 * t)]
    need(all(S[i] == S[i + t] and U[i] == -U[i + t] for i in range(t)), 'all(S[i] == S[i + t] and U[i] == -U[i + t] for i in range(t))')
    alpha = [e[i] + ell[i] - ell[i + 1] for i in range(t)]
    need(all(v >= 1 for v in alpha) and sum(alpha) == a, 'all(v >= 1 for v in alpha) and sum(alpha) == a')
    # c_j = (prod_{k>j} m_k) 2^{A_j}; full D and full M congruences
    A = [sum(alpha[:j]) for j in range(t)]
    c = [prod(ms[j + 1:]) * (1 << A[j]) for j in range(t)]
    D, M = (1 << a) - prod(ms), (1 << a) + prod(ms)
    N = lambda q: sum(c[j] << q[j] for j in range(t))
    need(D * S[0] == N(ell[:t]) + N(r[:t]), 'D * S[0] == N(ell[:t]) + N(r[:t])')
    need(M * U[0] == N(r[:t]) - N(ell[:t]), 'M * U[0] == N(r[:t]) - N(ell[:t])')
    # signed multiplier -m row V_i = (-1)^i U_i is t-periodic (t odd)
    V = [(-1) ** i * U[i] for i in range(2 * t)]
    need(all(V[i] == V[i + t] for i in range(t)), 'all(V[i] == V[i + t] for i in range(t))')
    return h[:t], S[:t], U[:t]


def targets(ms, a):
    D = (1 << a) - prod(ms)
    return [v for v in comps(a, len(ms)) if numer(ms, v) % D == 0]


def check_witness(ms, e):
    t, a = len(ms), sum(e) // 2
    need(sum(e) == 2 * a and len(e) == 2 * t and t % 2 == 1, 'sum(e) == 2 * a and len(e) == 2 * t and t % 2 == 1')
    D, M = (1 << a) - prod(ms), (1 << a) + prod(ms)
    need(D > 0, 'D > 0')
    n = numer(ms, list(e))
    need(n % (D * M) == 0, 'n % (D * M) == 0')
    xs = orbit(ms, e, n // (D * M))
    n2 = 2 * t
    need(all(any(xs[i] != xs[(i + p) % n2] for i in range(n2))
             for p in range(1, n2) if n2 % p == 0), 'primitive value period 2t')
    h, S, U = joint_modes(ms, e, xs, a)
    need(len(set(abs(v) for v in h)) > 1, 'nonconstant absolute height')
    return dict(m=ms, e=e, x=xs, a=a, D=D, M=M, h=h, S=S, U=U,
                targets=targets(ms, a))
