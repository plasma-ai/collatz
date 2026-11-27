"""Exact integer and odd-rational windows, including every future horizon."""
from bisect import bisect_right
from fractions import Fraction
from .checks import require

def v2(x):
    return (x & -x).bit_length() - 1

def step(n, mult=3, add=1):
    z = mult * n + add
    if isinstance(z, Fraction):
        a = v2(z.numerator) - v2(z.denominator)
        require(a >= 1, 'a >= 1')
        return (z / (1 << a), a)
    a = v2(z)
    return (z >> a, a)

def H(n, c):
    if isinstance(n, Fraction):
        p, q = (n.numerator ** c, n.denominator ** c)
        h = p.bit_length() - q.bit_length()
        require(h >= 0, 'h >= 0')
        if p < q << h:
            h -= 1
        require(q << h <= p < q << h + 1, 'q << h <= p < q << h + 1')
        return h
    return (n ** c).bit_length() - 1

def analyse(m, c=16, mult=3, add=1, detail=False):
    ns, As, ws, carries = ([m], [0], [0], [0])

    def extend(budget):
        while As[-1] <= budget:
            n, a = step(ns[-1], mult, add)
            carries.append(mult * carries[-1] + add * (1 << As[-1]))
            ns.append(n)
            As.append(As[-1] + a)
            ws.append(ws[-1] + 19 - 10 * a)
    s, a0 = step(m, mult, add)
    h0, h1 = (H(m, c), a0 + H(s, c))
    extend(max(h0, h1))
    j0, T = (bisect_right(As, h0) - 1, bisect_right(As, h1) - 1)
    require(T >= 1, 'T >= 1')
    Ks = [As[t] + H(ns[t], c) for t in range(T + 1)]
    extend(max(Ks))
    js = [bisect_right(As, k) - 1 for k in Ks]
    rs = [max(range(t, js[t] + 1), key=lambda j: ws[j]) for t in range(T + 1)]
    mus = [ws[r] for r in rs]
    ls = [mus[t] - ws[t] for t in range(T + 1)]
    ranks = [ns[t] ** 10 * (1 << ls[t]) for t in range(T + 1)]
    first = next((t for t in range(1, T + 1) if ranks[t] < ranks[0]), None)
    no_drop = []
    for t in range(T + 1):
        require(ns[t] * (1 << As[t]) == mult ** t * m + carries[t], 'ns[t] * (1 << As[t]) == mult ** t * m + carries[t]')
        rhs_exponent = 19 * t + mus[0] - mus[t]
        lhs, rhs = ((mult ** t * m + carries[t]) ** 10, m ** 10)
        if rhs_exponent >= 0:
            rhs *= 1 << rhs_exponent
        else:
            lhs *= 1 << -rhs_exponent
        require((lhs >= rhs) == (ranks[t] >= ranks[0]), '(lhs >= rhs) == (ranks[t] >= ranks[0])')
        if t and (first is None or t < first) and (mult == 3) and (add == 1):
            if min(ns[:t]) >= 3:
                require(7 * (mus[t] - mus[0]) > 10 * t, '7 * (mus[t] - mus[0]) > 10 * t')
                require(rs[t] > j0, 'rs[t] > j0')
                require(Ks[t] >= As[j0 + 1], 'Ks[t] >= As[j0 + 1]')
                no_drop.append([t, mus[t] - mus[0], rs[t], Ks[t]])
    X = max(0, mus[1] - mus[0])
    out = dict(m=str(m), c=c, H0=h0, K1=h1, J0=j0, T=T, A_T=As[T], endpoint=str(ns[T]), minimum=str(min(ns[:T + 1])), lambda0=ls[0], lambdaT=ls[T], mu_gain=mus[T] - mus[0], X_scaled=X, first_rank_drop=first, Q=ranks[T] < ranks[0], G=mus[T] - mus[0] <= 3 * T, T_extension=T - j0, budget_extension=h1 - h0, endpoint_arg=rs[T] - T, endpoint_arg_A=As[rs[T]] - As[T], full_address_bits=max(Ks) + 1, nondrop_prefix_checks=len(no_drop))
    if detail:
        out.update(ns=list(map(str, ns)), As=As, ws=ws, carries=list(map(str, carries)), windows=js, argmax=rs, mus=mus, no_drop=no_drop)
    return out

def cycle_from_word(word):
    A = C = 0
    for a in word:
        C = 3 * C + (1 << A)
        A += a
    den = (1 << A) - 3 ** len(word)
    require(den > 0, 'den > 0')
    x = start = Fraction(C, den)
    cycle = []
    for a in word:
        cycle.append(x)
        x, got = step(x)
        require(got == a, 'got == a')
    require(x == start, 'x == start')
    return cycle
