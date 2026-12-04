"""Independent exact bivariate cofactor reduction for every declared word."""
from itertools import combinations

def words(p, k):
    for c in combinations(range(p), k):
        yield c


def S_poly(pos, k):
    # dict (xdeg -> dict(ydeg -> coeff)); rank j at position s_j has Y^(k-1-j) X^(s_j)
    out = {}
    for j, s in enumerate(pos):
        out.setdefault(s, {})
        out[s][k - 1 - j] = out[s].get(k - 1 - j, 0) + 1
    return out


def reduce_psi(poly, p, k, m):
    """Reduce poly (X-degree dict of Y-dicts) modulo Psi_m(X^p,Y^k), monic in X."""
    deg = (m - 1) * p
    # Psi = sum_{i=0}^{m-1} X^{ip} Y^{(m-1-i)k};  X^{deg} = -sum_{i<m-1} X^{ip} Y^{(m-1-i)k}
    poly = {a: dict(c) for a, c in poly.items()}
    # repeat until fully reduced
    while any(a >= deg and any(poly[a].values()) for a in poly):
        a = max(b for b in poly if b >= deg and any(poly[b].values()))
        c = poly.pop(a)
        shift = a - deg
        for i in range(m - 1):
            d = poly.setdefault(shift + i * p, {})
            for e, v in c.items():
                d[e + (m - 1 - i) * k] = d.get(e + (m - 1 - i) * k, 0) - v
    return {a: {e: v for e, v in c.items() if v} for a, c in poly.items() if any(c.values())}


def is_power(pos, P, m):
    L = P // m
    st = set(pos)
    return all(((s + L) % P in st) for s in pos)


def power_mode(cases):
    for p, k, m in cases:
        P, K = m * p, m * k
        n = zero = powers = 0
        for pos in words(P, K):
            n += 1
            red = reduce_psi(S_poly(pos, K), p, k, m)
            z = not red
            pw = is_power(pos, P, m)
            if z != pw:
                print("COUNTEREXAMPLE", p, k, m, pos)
                return 1
            zero += z
            powers += pw
        print(f"power (p,k,m)=({p},{k},{m}): {n} words of type ({P},{K}); "
              f"formal cofactor zero={zero}, m-th powers={powers}: equal")
    return 0
