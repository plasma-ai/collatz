"""Windowed rational-value margins, with the actual prefix cost paid."""

import json, math, sys, time
from flint import fmpz_mat
from .kernel import kernel, toeplitz_rank
from .batched import batched_kernel


def tape(n):
    ds = []
    gs = []
    for j in range(n):
        d = 3 + j // 4
        den = 2 if (j + 2).bit_length() % 2 == 0 else 4
        q, r = divmod(d, den)
        g = q + (2 * r > den or (2 * r == den and q % 2 == 1))
        ds.append(d)
        gs.append(max(1, g))
    return (ds, gs)


def series(ds, gs, s, n):
    cs = [0] * (n + 1)
    e = 0
    G = 0
    for j in range(s, len(ds)):
        if j > s:
            e += ds[j]
        if e > n:
            break
        cs[e] = (2 ** gs[j] - 1) * 2**G
        G += gs[j]
    return cs


def v2(a):
    return (abs(a) & -abs(a)).bit_length() - 1


def run(s, D, t, batched=False):
    L = int(t * D) + 1
    ds, gs = tape(10 * L)
    cs = series(ds, gs, s, 4 * L)
    start = time.monotonic()
    J = fmpz_mat((batched_kernel if batched else kernel)(cs, D, L)).lll()
    B = J.tolist()
    bit = max((abs(int(a)).bit_length() for row in B for a in row))
    e = 10**9
    for row in B:
        q = [int(a) for a in row[D + 1 :]]
        bound = 10**9
        for k in range(L, 4 * L - D):
            if k >= bound:
                break
            a = sum((q[j] * cs[k - j] for j in range(D + 1)))
            if a:
                bound = min(bound, k + v2(a))
        check("'tail not certified'", bound <= 4 * L - D)
        e = min(e, bound)
    nr, nn = toeplitz_rank(cs, D - 1, L)
    delta = J.nrows() - (nn - nr)
    S = sum(ds[:s])
    T = sum(gs[:s]) + sum(ds[1 : s + 1])
    E = 0
    Sp = Tp = 0
    for j in range(s):
        E = 3 ** ds[j] * E + (2 ** gs[j] - 1) * 2**Tp
        Sp += ds[j]
        Tp += gs[j] + ds[j + 1]
    check('(Sp, Tp) == (S, T)', (Sp, Tp) == (S, T))
    p_num = (3**S + E) * 3 ** ds[s]
    theta_log = math.log2(p_num) - T
    margin = e - D * math.log2(3) - bit - 0.5 * math.log2((2 * D + 2) * (D + 1))
    sup_margin = e - D * math.log2(3) - bit - math.log2(3)
    theta_plus_one_log = math.log2(p_num + 2**T) - T
    nxt = 2 ** (s + 2).bit_length() - 2
    transition = sum(ds[s + 1 : nxt + 1])
    return dict(
        s=s,
        D=D,
        L=L,
        delta=delta,
        bits=bit,
        e=e,
        batched=batched,
        first_transition_degree=transition,
        window_inside_regime=L <= transition,
        prefix_growth=round(S * math.log2(3) - T, 3),
        theta_log_M1=round(theta_log, 3),
        local_margin=round(margin, 3),
        paid_margin_M1=round(margin - theta_log, 3),
        sup_local_margin=round(sup_margin, 3),
        sup_paid_margin=round(sup_margin - theta_plus_one_log, 3),
        seconds=round(time.monotonic() - start, 2),
    )


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
