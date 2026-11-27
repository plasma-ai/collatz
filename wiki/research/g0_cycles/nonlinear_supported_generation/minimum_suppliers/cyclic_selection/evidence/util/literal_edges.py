"""Extract functional edges from actual-source cyclic witnesses."""

from fractions import Fraction as F
from itertools import product
from affine_checks import affine, compose, decode, carry, cycle, fixed


def prime_charge(ratio):
    k = h = 0
    while ratio.numerator % 3 == 0:
        ratio /= 3
        k += 1
    while ratio.denominator % 3 == 0:
        ratio *= 3
        k -= 1
    while ratio.numerator % 2 == 0:
        ratio /= 2
        h -= 1
    while ratio.denominator % 2 == 0:
        ratio *= 2
        h += 1
    if not ratio == 1:
        raise RuntimeError("Failed obligation: ratio == 1")
    return (k, h)


def edge(u, H, G):
    k, h = prime_charge(G[0] / H[0])
    n, A = (len(u) + k, sum(u) + h)
    if n < 1 or A < n:
        return None
    c = 2**A * (G[0] * affine(u)[1] + G[1]) - 3**n * H[1]
    v = decode(c, n, A)
    if v:
        if not compose(affine(v), H) == compose(G, affine(u)):
            raise RuntimeError(
                "Failed obligation: compose(affine(v), H) == compose(G, affine(u))"
            )
    return v


def main():
    P = (1,) * 4 + (2,) * 4
    Q = (1,) * 3 + (2,) * 6
    H = [(F(8, 9), F(-17, 9)), (F(8), F(-13)), (F(16, 3), F(-67, 3))]
    for s, t in product(range(len(H)), repeat=2):
        print(
            "unit states",
            s,
            t,
            [(name, edge(u, H[s], H[t])) for name, u in [("P", P), ("Q", Q)]],
        )
    for s, t in product(range(len(H)), repeat=2):
        prof = []
        for a in range(1, 11):
            for b in range(1, 9):
                u = (1,) * b + (2,) * a
                v = edge(u, H[s], H[t])
                if v:
                    prof.append((a, b, v))
        print("variable runs", s, t, prof)
    for r in range(1, 7):
        u = P * r + Q
        print(
            "macro r",
            r,
            "slope",
            affine(u)[0],
            "q",
            fixed(u),
            "H0self",
            edge(u, H[0], H[0]),
            "H0H1",
            edge(u, H[0], H[1]),
            "H1H0",
            edge(u, H[1], H[0]),
        )
    other = [(F(11, 48), F(1147, 48)), (F(11, 24), F(1891, 24))]
    for s, t in product(range(2), repeat=2):
        print(
            "11 states",
            s,
            t,
            [(name, edge(u, other[s], other[t])) for name, u in [("P", P), ("Q", Q)]],
        )
    print("P affine", affine(P), "Q affine", affine(Q), "R1 fixed", fixed(P + Q))


if __name__ == "__main__":
    main()
