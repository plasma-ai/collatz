"""Exact variable-multiplier transport and a paid finite endpoint consumer."""

from checks import require
import json
from fractions import Fraction as F
from math import gcd, log2
from flint import fmpz_mat
from lattice import kernel_lattice, rows, dot


def path(y0, g, sign, length):
    y = y0
    ys = [y]
    par = []
    es = []
    O = [0]
    for j in range(length):
        odd = y % 2
        par.append(odd)
        e = sign * odd
        es.append(e)
        y = (g * y + sign) // 2 if odd else y // 2
        require("y > 0", y > 0)
        ys.append(y)
        O.append(O[-1] + odd)
    return (ys, par, es, O)


def ledger(y0, g, sign, h, K):
    ys, par, e, O = path(y0, g, sign, h + K + 5)
    t = [h + 1 - i for i in range(h + 1)]
    W = [[1] * (h + 1)]
    D = []
    for j in range(K + 1):
        nxt = [z * (1 if par[n + j] else g) for z, n in zip(W[-1], t)]
        D.append([z * e[n + j] for z, n in zip(nxt, t)])
        W.append(nxt)
    contact = D[:K]
    f = D[K]
    s = [ys[n] for n in t]
    L = rows(fmpz_mat(kernel_lattice(contact, h + 1)).lll())
    R = kernel_lattice(contact + [s], h + 1)
    image = gcd(*(dot(z, f) for z in R)) if R else 0
    require("image % 2 == 0", image % 2 == 0)
    primitive_spreads = []
    for row in D:
        content = gcd(*row)
        if not content:
            primitive_spreads.append(None)
            continue
        largest = max(map(abs, row)) // content
        spread = 0
        while largest > 1:
            require("largest % g == 0", largest % g == 0)
            largest //= g
            spread += 1
        require("spread <= h", spread <= h)
        primitive_spreads.append(spread)
    next_content = gcd(*f)
    if next_content:
        require(
            "image % next_content == 0 and image // next_content % 2 == 0",
            image % next_content == 0 and image // next_content % 2 == 0,
        )
    primitive = [[v // gcd(*row) for v in row] if any(row) else row for row in contact]
    for z in kernel_lattice(primitive, h + 1):
        require(
            "all((dot(row, z) == 0 for row in contact))",
            all((dot(row, z) == 0 for row in contact)),
        )
    weights = [g ** O[n] * 2**i for i, n in enumerate(t)]
    centers = [F(2 ** (n + K) * ys[n + K], g ** O[n + K]) for n in t]
    lo, hi = (min(centers), max(centers))
    center = (lo + hi) / 2
    radius = (hi - lo) / 2
    charges = []
    best = None
    for z in L:
        S = [
            sum((beta * w * ys[n + j] for beta, w, n in zip(z, W[j], t)))
            for j in range(K + 2)
        ]
        require(
            "all((2 * S[j + 1] == g * S[j] + dot(z, D[j]) for j in range(K + 1)))",
            all((2 * S[j + 1] == g * S[j] + dot(z, D[j]) for j in range(K + 1))),
        )
        require(
            "S[0] % 2 ** K == 0 and S[K] % g ** K == 0",
            S[0] % 2**K == 0 and S[K] % g**K == 0,
        )
        u = F(S[0], 2**K)
        require("u == F(S[K], g ** K)", u == F(S[K], g**K))
        q = dot(z, weights)
        require(
            "u == sum((F(beta * v) * x for beta, v, x in zip(z, weights, centers))) / 2 ** (h + K + 1)",
            u
            == sum((F(beta * v) * x for beta, v, x in zip(z, weights, centers)))
            / 2 ** (h + K + 1),
        )
        price = (
            abs(center * q)
            + radius * sum((abs(beta) * v for beta, v in zip(z, weights)))
        ) / 2 ** (h + K + 1)
        require("price >= abs(u)", price >= abs(u))
        if u:
            charges.append(abs(int(u)))
            if best is None or price < best[0]:
                best = (price, z, u, q)
    record = dict(
        source=y0,
        g=g,
        sign=sign,
        h=h,
        K=K,
        rank_L=len(L),
        rank_R=len(R),
        normalized_source_image=gcd(*charges) if charges else 0,
        next_source_zero_defect=image,
        row_contents=[gcd(*row) for row in D],
        max_weight=max(W[K]),
        primitive_row_spreads=primitive_spreads,
        primitive_next_defect=image // next_content if next_content else 0,
        endpoint_center=str(center),
        endpoint_radius=str(radius),
    )
    if best:
        record.update(
            beta=best[1],
            charge=str(best[2]),
            q=best[3],
            price=str(best[0]),
            price_log2=log2(best[0].numerator) - log2(best[0].denominator),
        )
    if (y0, g, sign, h, K) == (3, 3, 1, 4, 3):
        old = [1, 0, -1, 1, -1]
        record["old_filter_new_contacts"] = [dot(row, old) for row in contact]
        require(
            "any(record['old_filter_new_contacts'])",
            any(record["old_filter_new_contacts"]),
        )
    print(json.dumps(record), flush=True)


def main():
    for args in (
        (3, 3, 1, 4, 3),
        (7, 3, 1, 3, 2),
        (27, 3, 1, 4, 2),
        (27, 3, 1, 20, 12),
        (77031, 3, 1, 40, 30),
        (1, 3, 1, 12, 6),
        (5, 3, -1, 12, 6),
        (1, 5, 1, 12, 6),
        (14743768, 5, 1, 24, 12),
    ):
        ledger(*args)


if __name__ == "__main__":
    main()
