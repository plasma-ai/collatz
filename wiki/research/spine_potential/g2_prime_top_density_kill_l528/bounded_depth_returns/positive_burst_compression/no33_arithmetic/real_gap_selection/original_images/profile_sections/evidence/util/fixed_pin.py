"""Exact profile-lattice construction and checks; reductions are upper bounds."""

from __future__ import annotations
import contextlib
import io
import json
import math
import sys
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mat, nmod_mat
from common import (
    ASSETS,
    OUTPUT,
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    system,
    require,
    credit,
    tail_cert,
    bits_for,
    from_vector,
    reduce_affine,
    encode,
    prefix_data,
    el,
)

HERE = ASSETS

from weighted_points import point_matrix, profile_pair
from point_descent import lift, norm


def run():
    data = json.loads((HERE / "point_edgeR_4_0.json").read_text())
    n = 4
    w = 129
    bits = data["prefix"]
    Z = fmpz_mat(data["point_rows"])
    pairs = fmpz_mat(data["originals"])
    col = fmpz_mat([[pairs[i, 0] - w * pairs[i, 1]] for i in range(pairs.nrows())])
    H, U = col.hnf(transform=True)
    require(U * col == H and abs(U.det()) == 1, "Complete fixed-pin kernel")
    nz = [i for i in range(H.nrows()) if not H[i, 0]]
    require(len(nz) == n, "Correct pin rank")
    K = U * Z
    K = fmpz_mat([[K[i, k] for k in range(K.ncols())] for i in nz])
    pin_pairs = U * pairs
    image_step = math.gcd(*(int(pin_pairs[i, 1]) for i in nz))
    require(image_step > 0, "Nonzero fixed-pin image ideal")
    image_hnf = pairs.hnf()
    image_rows = [
        i for i in range(image_hnf.nrows()) if any(image_hnf[i, j] for j in range(2))
    ]
    require(len(image_rows) == 2, "Full original image lattice")
    aa, bb = [int(image_hnf[image_rows[0], j]) for j in range(2)]
    zero, cc = [int(image_hnf[image_rows[1], j]) for j in range(2)]
    require(zero == 0 and aa > 0 and cc > 0, "Canonical rank-two image chart")
    divisor = math.gcd(aa, w)
    formula = (aa // divisor) * cc // math.gcd(cc, (aa - w * bb) // divisor)
    require(formula == image_step, "Exact fixed-pin intersection formula")
    A, o, s = point_matrix(n, bits)
    widths = [s[k] - o[k] for k in range(2 * n + 1)]
    top = max(widths)
    L = fmpz_mat(
        [[K[i, k] * 9 ** (top - widths[k]) for k in range(2 * n + 1)] for i in range(n)]
    )
    LR, T = L.lll(transform=True)
    require(T * L == LR and abs(T.det()) == 1, "Full pin basis after reduction")
    K = T * K
    pr = Pricer(n, 0, bits)
    E = pr.cols[3][0]
    lower = Fraction(w * image_step * 9 ** (n * n), 5 * 3**E * 8 ** (n * n))
    require(lower > 2**1384, "Exact fixed-pin lower bound exceeds 2^1384")
    r = n + 1
    radius_power = (
        Fraction(r**r) * Fraction(213, 17) ** n * 9 ** (2 * ((n + 2) ** 2 // 4))
    )
    lower_exceeds_first = lower ** (2 * r) > radius_power
    require(
        lower_exceeds_first,
        "This fixed pin is above the proved first nonzero-original bound",
    )
    candidates = []
    for i in range(n):
        z = [int(K[i, k]) for k in range(2 * n + 1)]
        R = lift(z, n, 3)
        aa, bb = profile_pair(pr, R, 3)
        require(aa == w * bb, "Exact fixed rational pin")
        if bb:
            candidates.append((norm(z, o, s, 9), z, R, (aa, bb)))
    require(candidates, "A nonzero original on the pin exists")
    F, z, R, pair = min(candidates, key=lambda item: item[0])
    D = max(p.degree() for p in R)
    r = pr.rv(R, 3, D)
    a = 2 ** (24 * n + 7)
    c = 3 ** (16 * n + 5)
    deg = max(k for k, x in enumerate(r) if x)
    remainder = sum(r[k] * a**k * c ** (deg - k) for k in range(deg + 1))
    require(
        remainder != 0 and pair[1] != 0,
        "Q has no factor at the source evaluation point",
    )
    rec = dict(
        n=n,
        word="edgeR",
        pin=w,
        F=[F.numerator, F.denominator],
        F_bits=math.log2(F.numerator) - math.log2(F.denominator),
        nonzero_original=True,
        root_division_applicable=False,
        image_step=image_step,
        lower_F=[lower.numerator, lower.denominator],
        lower_F_bits=math.log2(lower.numerator) - math.log2(lower.denominator),
        lower_exceeds_first_bound=lower_exceeds_first,
        native3=pr.native(R, 3)[2],
    )
    (OUTPUT / "fixed_pin_control.json").write_text(
        json.dumps(dict(rec, prefix=bits, point=z, row=encode(R), originals=list(pair)))
    )
    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    run()
