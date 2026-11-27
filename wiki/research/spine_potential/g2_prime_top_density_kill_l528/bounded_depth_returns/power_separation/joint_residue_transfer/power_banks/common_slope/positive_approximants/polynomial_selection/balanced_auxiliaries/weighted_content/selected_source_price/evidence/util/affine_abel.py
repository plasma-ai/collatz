"""Restore q!=0: exact affine image and complete paid Abel lifting.

The source is fixed in every reported price. A prescribed seed translation
is checked only as an affine identity, never chosen to optimize a price.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import gcd, lcm
from flint import fmpz_mat
from arithmetic import dot, rows
from arithmetic import kernel_lattice
from arithmetic import path
from word_charge import data


def run(n, g, sign, h, K):
    N = h + K + 1
    ys, par, eps, O = path(n, g, sign, N + 2)
    times, v, D = data(par, h, K, g, sign)
    primitive = [[x // gcd(*r) for x in r] if any(r) else r for r in D]
    L = rows(fmpz_mat(kernel_lattice(primitive, h + 1)).lll())
    s = [ys[t] for t in times]
    qs = [dot(z, v) for z in L]
    us = []
    for z in L:
        S = dot(z, s)
        require("S % 2 ** K == 0", S % 2**K == 0)
        us.append(S // 2**K)
        require("all((dot(z, r) == 0 for r in D))", all((dot(z, r) == 0 for r in D)))
    im = fmpz_mat([[q, u] for q, u in zip(qs, us)])
    H, T = im.hnf(transform=True)
    require(
        "H == T * im and abs(int(T.det())) == 1", H == T * im and abs(int(T.det())) == 1
    )
    lifts = rows(T * fmpz_mat(L))
    image = [r for r in rows(H) if any(r)]
    require(
        "all(([dot(z, v), dot(z, s) // 2 ** K] == row for z, row in zip(lifts, rows(H))))",
        all(([dot(z, v), dot(z, s) // 2**K] == row for z, row in zip(lifts, rows(H)))),
    )
    Qg = gcd(*qs)
    coeff0 = kernel_lattice([qs], len(L))
    delta = gcd(*(dot(z, us) for z in coeff0)) if coeff0 else 0
    minors = [qs[i] * us[j] - qs[j] * us[i] for i in range(len(L)) for j in range(i)]
    image_content = gcd(*minors) if minors else 0
    if len(image) == 2:
        require(
            "image[0][0] == Qg and image[1][0] == 0 and (image[1][1] == delta)",
            image[0][0] == Qg and image[1][0] == 0 and (image[1][1] == delta),
        )
        require("image_content == Qg * delta", image_content == Qg * delta)
        rho = image[0][1]
        require(
            "all(((u - rho * (q // Qg)) % delta == 0 for q, u in zip(qs, us)))",
            all(((u - rho * (q // Qg)) % delta == 0 for q, u in zip(qs, us))),
        )
    else:
        rho = None
    translated, pt, _, _ = path(n + 2**N, g, sign, N)
    require("pt == par[:N]", pt == par[:N])
    st = [translated[t] for t in times]
    require(
        "all((dot(z, st) // 2 ** K == u + q for z, u, q in zip(L, us, qs)))",
        all((dot(z, st) // 2**K == u + q for z, u, q in zip(L, us, qs))),
    )
    X = [Q(2**t * y, g ** O[t]) for t, y in enumerate(ys)]
    endpoints = [X[K + t] for t in range(1, h + 2)]
    anchor = min(range(h + 1), key=lambda j: endpoints[j])
    inc = [endpoints[j + 1] - endpoints[j] for j in range(h)]
    denom = 2 ** (h + K + 1)

    def embedded(z):
        gamma = list(reversed([x * w for x, w in zip(z, v)]))
        q = sum(gamma)
        R = [sum(gamma[t:]) for t in range(1, h + 1)]
        R = [x - q * int(t < anchor + 1) for t, x in enumerate(R, 1)]
        terms = [q * endpoints[anchor] / denom] + [
            x * d / denom for x, d in zip(R, inc)
        ]
        require("sum(terms) == Q(dot(z, s), 2 ** K)", sum(terms) == Q(dot(z, s), 2**K))
        return terms

    raw = [embedded(z) for z in L]
    scale = lcm(*(x.denominator for row in raw for x in row))
    lifted = fmpz_mat([[int(scale * x) for x in row] for row in raw])
    reduced, U = lifted.lll(transform=True)
    require(
        "reduced == U * lifted and abs(int(U.det())) == 1",
        reduced == U * lifted and abs(int(U.det())) == 1,
    )
    paid_basis = rows(U * fmpz_mat(L))
    require(
        "all((embedded(z) == [Q(x, scale) for x in row] for z, row in zip(paid_basis, rows(reduced))))",
        all(
            (
                embedded(z) == [Q(x, scale) for x in row]
                for z, row in zip(paid_basis, rows(reduced))
            )
        ),
    )
    candidates = paid_basis[:]
    for i, z in enumerate(paid_basis):
        for w in paid_basis[:i]:
            for sg in (-1, 1):
                candidates.append([x + sg * y for x, y in zip(z, w)])
    best = {}
    for z in candidates:
        content = gcd(*z)
        if not content:
            continue
        z = [x // content for x in z]
        q = dot(z, v)
        S = dot(z, s)
        require("S % 2 ** K == 0", S % 2**K == 0)
        u = S // 2**K
        terms = embedded(z)
        price = sum(map(abs, terms))
        require("price >= abs(u)", price >= abs(u))
        old = (
            abs((max(endpoints) + min(endpoints)) * q)
            + (max(endpoints) - min(endpoints))
            * sum((abs(x) * w for x, w in zip(z, v)))
        ) / (2 * denom)
        require("price <= old", price <= old)
        key = ("nonzero" if u else "zero") + ("_q0" if q == 0 else "_q_nonzero")
        if key not in best or price < Q(best[key]["price"]):
            best[key] = dict(
                charge=u,
                q=str(q),
                price=str(price),
                old_price=str(old),
                beta=z,
                complete_coefficient_content=content,
                exact_excess=str(price - abs(u)),
            )
    return dict(
        source=n,
        g=g,
        sign=sign,
        h=h,
        K=K,
        contact_rank=h + 1 - len(L),
        kernel_rank=len(L),
        image_rank=len(image),
        image=image,
        q_image=Qg,
        q0_charge_image=delta,
        joint_index=image_content,
        original_source_phase=rho,
        primitive_row_contents=[gcd(*r) for r in D],
        minimum_endpoint_index=anchor + 1,
        weighted_zero_image_rows=sum((not any(row) for row in rows(reduced))),
        best=best,
    )


if __name__ == "__main__":
    fixtures = (
        (3, 3, 1, 4, 3),
        (7, 3, 1, 3, 2),
        (27, 3, 1, 4, 2),
        (27, 3, 1, 20, 12),
        (77031, 3, 1, 40, 30),
        (1, 3, 1, 12, 6),
        (5, 3, -1, 12, 6),
        (1, 5, 1, 12, 6),
        (14743768, 5, 1, 24, 12),
    )
    for arg in fixtures:
        print(json.dumps(run(*arg)), flush=True)
    for n, g, s in ((27, 3, 1), (1, 3, 1), (5, 3, -1), (1, 5, 1)):
        for h in (2, 5, 8, 12):
            print(json.dumps(run(n, g, s, h, h)), flush=True)
        for h in (5, 8, 12):
            print(json.dumps(run(n, g, s, h, h - 1)), flush=True)
