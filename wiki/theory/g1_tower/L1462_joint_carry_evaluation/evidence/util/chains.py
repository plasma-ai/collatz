"""Exact reset composition, direct orbit checks, and rank-two integer lattices."""

from math import gcd
from .checks import ck


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def vp(n, p):
    n, e = abs(n), 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def out(n):
    n = abs(n)
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1 :]


def compose(ds):
    """g=1 chain with depths ds=[d_0..d_k]: terms [3^D, t_0..t_{k-1}], K."""
    k = len(ds) - 1
    D = sum(ds[:k])
    K = sum(d + 1 for d in ds[1:])
    terms = [3**D]
    for l in range(k):
        alpha = sum(ds[l + 1 : k])
        beta = sum(d + 1 for d in ds[1 : l + 1])
        terms.append(3**alpha * 2**beta)
    return terms, K


def banks(ds, M):
    ms = [M]
    for d, dn in zip(ds, ds[1:]):
        z = 3**d * ms[-1] + 1
        ck(v2(z) == dn + 1, 'exact reset valuation')
        ms.append(z >> (dn + 1))
    return ms


def check_orbit(ds, M):
    """Run the shortcut map from x=2^d0 M-1 and confirm the g=1 tape."""
    x = 2 ** ds[0] * M - 1
    for j, d in enumerate(ds):
        for _ in range(d):
            ck(x % 2 == 1 and x > 0, 'odd step')
            x = (3 * x + 1) // 2
        ck(x % 2 == 0, 'run end')
        if j < len(ds) - 1:
            x //= 2
            ck(x % 2 == 1, 'gap one')


def least_realizer(ds, shift=0):
    terms, K = compose(ds)
    mod = 2 ** (K + 1)
    M = ((2**K - sum(terms[1:])) * pow(terms[0], -1, mod)) % mod + shift * mod
    if M == 0:
        M = mod
    ms = banks(ds, M)
    check_orbit(ds, M)
    return M, ms, terms, K


def hnf2(vs):
    """Rows (x,y). Return ((h,a), q): basis (h,a),(0,q), h=gcd of x's."""
    piv, q = None, 0
    for v in vs:
        v = list(v)
        if v == [0, 0]:
            continue
        if piv is None:
            if v[0] == 0:
                q = gcd(q, v[1])
            else:
                piv = v
            continue
        a, b = piv, v
        while b[0] != 0:
            t = a[0] // b[0]
            a, b = b, [a[0] - t * b[0], a[1] - t * b[1]]
        piv = a
        q = gcd(q, b[1])
    if piv is None:
        return None, q
    if piv[0] < 0:
        piv = [-piv[0], -piv[1]]
    if q:
        piv[1] %= q
    return tuple(piv), q


def eval_coords(forms, M):
    """(U,V) -> (e,u) with e=U M+V; HNF gives evaluation ideal h, kernel q."""
    return hnf2([(U * M + V, U) for U, V in forms])


def basis_from_eval(piv, q, M):
    (h, a) = piv
    # back to (U,V): (u=a, e=h) -> (a, h-a M); (u=q, e=0) -> (q, -q M)
    return [(a, h - a * M), (q, -q * M)]


def intersect_odd(forms, M, I, R):
    """Intersect lattice spanned by forms with {UR+V=0 mod I}."""
    piv, q = eval_coords(forms, M)
    h, a = piv
    c1 = (h - a * (M - R)) % I
    c2 = (-q * (M - R)) % I
    e2 = gcd(c2, I)
    x0 = e2 // gcd(e2, c1)
    if e2 == I:
        y0 = 0
    else:
        y0 = (-(c1 * x0 // e2) * pow((c2 // e2) % (I // e2), -1, I // e2)) % (I // e2)
    gens = [(x0, y0), (0, I // e2), (I, 0)]
    out_forms = []
    b1 = (a, h - a * M)
    b2 = (q, -q * M)
    for x, y in gens:
        out_forms.append((x * b1[0] + y * b2[0], x * b1[1] + y * b2[1]))
    for U, V in out_forms:
        ck((U * R + V) % I == 0, 'odd congruence')
    return out_forms


def dyadic_image(ds):
    """Integral forms 2^{T_n}(3^{d_j-1} m_j - 3^{d_0-1} M), j=1..n (g=1)."""
    n = len(ds) - 1
    S, T, E = [0], [0], [0]
    for i in range(n):
        S.append(S[-1] + ds[i])
        T.append(T[-1] + 1 + ds[i + 1])
        E.append(3 ** ds[i] * E[-1] + 2 ** T[i])
    Tn = T[n]
    forms = []
    for j in range(1, n + 1):
        U = 3 ** (ds[j] - 1) * 3 ** S[j] * 2 ** (Tn - T[j]) - 3 ** (ds[0] - 1) * 2**Tn
        V = 3 ** (ds[j] - 1) * E[j] * 2 ** (Tn - T[j])
        forms.append((U, V))
    return forms, Tn


def group_data(terms, M, carry_group):
    y = sum(terms[1 + j] for j in carry_group)
    B = sum(terms[1 + j] for j in range(len(terms) - 1) if j not in carry_group)
    A = terms[0]
    I = out(y)
    R = (-B * pow(A, -1, I)) % I if I > 1 else 0
    g = gcd(I, M - R)
    ck(g == out(gcd(y, A * M + B)), 'g=gcd(I,M-R)')
    return I, R, g
