"""Full-content normal minors after exact variable-multiplier transport."""

from checks import require
import json
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat, fmpq_mat, fmpq
from lattice import kernel_lattice, dot, maxminor_gcd
from variable_transport import path


def test(y0, g, sign):
    ys, par, e, O = path(y0, g, sign, 40)
    Y = [F(2**n * ys[n], g ** O[n]) for n in range(len(ys))]
    output = []
    for h in range(1, 15):
        n = h + 1
        t = [n - i for i in range(n)]
        s = [ys[j] for j in t]
        W = [1] * n
        D = []
        for j in range(h):
            W = [w * (1 if par[k + j] else g) for w, k in zip(W, t)]
            D.append([w * e[k + j] for w, k in zip(W, t)])
        det = int(fmpz_mat([s] + D).det())
        H = fmpq_mat(
            [
                [
                    fmpq(Y[i + j + 1].numerator, Y[i + j + 1].denominator)
                    for j in range(n)
                ]
                for i in range(n)
            ]
        )
        z = H.det()
        hdet = F(int(z.p), int(z.q))
        factor = F(
            (-1) ** (h * (h + 1) // 2) * g ** (h * (h + 1) // 2 + sum(O[1 : h + 2])),
            2 ** (h * h + h + 1),
        )
        require("det == factor * hdet", det == factor * hdet)
        if not det:
            continue
        L = kernel_lattice(D, n)
        require("len(L) == 1", len(L) == 1)
        beta = L[0]
        require("gcd(*beta) == 1", gcd(*beta) == 1)
        content = maxminor_gcd(D)
        source = dot(beta, s)
        require(
            "abs(source) == abs(det) // content and abs(det) % content == 0 and (source % 2 ** h == 0)",
            abs(source) == abs(det) // content
            and abs(det) % content == 0
            and (source % 2**h == 0),
        )
        v = [g ** O[k] * 2**i for i, k in enumerate(t)]
        centers = [Y[k + h] for k in t]
        center = (min(centers) + max(centers)) / 2
        radius = (max(centers) - min(centers)) / 2
        q = dot(v, beta)
        price = (
            abs(center * q) + radius * sum((abs(z) * w for z, w in zip(beta, v)))
        ) / 2 ** (2 * h + 1)
        require("price >= F(abs(source), 2 ** h)", price >= F(abs(source), 2**h))
        output.append(
            dict(
                h=h,
                complete_content=content,
                charge=source // 2**h,
                price=str(price),
                beta=beta,
            )
        )
    print(
        json.dumps(
            dict(source=y0, g=g, sign=sign, determinant_checks=14, normal_rows=output)
        ),
        flush=True,
    )


def main():
    for args in (
        (3, 3, 1),
        (7, 3, 1),
        (27, 3, 1),
        (77031, 3, 1),
        (1, 3, 1),
        (5, 3, -1),
        (1, 5, 1),
        (14743768, 5, 1),
    ):
        test(*args)


if __name__ == "__main__":
    main()
