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

from weighted_points import point_matrix, native_credit


def log2r(num, den):
    return math.log2(abs(int(num))) - math.log2(int(den)) if num else -math.inf


def geometry(name, n, base=3, keep=False):
    bits = bits_for(n, name)
    b = base * base
    A, o, s = point_matrix(n, bits, b)
    H, U = A.transpose().hnf(transform=True)
    require(U * A.transpose() == H and abs(U.det()) == 1, "Saturated point lattice")
    nz = [i for i in range(H.nrows()) if any(H[i, j] for j in range(H.ncols()))]
    zz = [i for i in range(H.nrows()) if i not in nz]
    require(len(nz) == n and len(zz) == n + 1, "Full point ranks")
    index = abs(int(fmpz_mat([[H[i, j] for j in range(n)] for i in nz]).det()))
    K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in zz])
    widths = [s[k] - o[k] for k in range(2 * n + 1)]
    top = max(widths)
    scales = [b ** (top - w) for w in widths]
    L = fmpz_mat(
        [[K[i, k] * scales[k] for k in range(2 * n + 1)] for i in range(n + 1)]
    )
    L, T = L.lll(transform=True)
    require(abs(T.det()) == 1, "Full reduced basis")
    Z = T * K
    require(A * Z.transpose() == fmpz_mat(n, n + 1), "Every point equation")
    require(
        all(
            L[i, k] == Z[i, k] * scales[k]
            for i in range(n + 1)
            for k in range(2 * n + 1)
        ),
        "All weighted columns retained",
    )
    gram = L * L.transpose()
    detgram = int(gram.det())
    covol_bits = math.log2(detgram) / 2 - (n + 1) * top * math.log2(b)
    ph = phi_bits(n, bits)
    lows = [min(o[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
    highs = [max(s[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
    require(
        all(lows[i - 1] == o[2 * i] + ph[-i] for i in range(1, n + 1)),
        "Uniform bottom extremum",
    )
    require(
        all(
            highs[i - 1] == s[2 * (n - i)] + ph[3 * i - 2 * n] for i in range(1, n + 1)
        ),
        "Uniform top extremum",
    )
    sigma = sum(highs) - sum(lows) - sum(widths)
    C = [0]
    for digit in bits:
        C.append(C[-1] + digit)
    require(
        sigma == sum(C[6 * n + 3 * i] - C[8 * n - i] for i in range(1, n + 1)),
        "Exact volume exponent",
    )
    require(
        -((n - 2) ** 2 // 4) <= sigma <= (n + 2) ** 2 // 4,
        "Quadratic volume exponent bounds",
    )
    q = Fraction(8, b)
    row_bound = 3 + 2 / (1 - q * q)
    for i in range(1, n + 1):
        for k in range(2 * n + 1):
            gap = o[k] + ph[i - k] - lows[i - 1]
            require(gap >= ((abs(k - 2 * i) - 1) ** 2) // 4, "Gaussian row decay")
        require(
            sum(q ** (2 * (o[k] + ph[i - k] - lows[i - 1])) for k in range(2 * n + 1))
            <= row_bound,
            "Uniform rational row norm bound",
        )
    CA = fmpz_mat(
        [[A[i, k] * b ** widths[k] for k in range(2 * n + 1)] for i in range(n)]
    )
    require(
        detgram * index**2 * b ** (2 * sum(widths))
        == int((CA * CA.transpose()).det()) * b ** (2 * (n + 1) * top),
        "Exact coarea identity",
    )
    covol_sq = Fraction(detgram, b ** (2 * (n + 1) * top))
    bound_sq = row_bound**n * Fraction(b) ** (2 * sigma) / index**2
    require(covol_sq <= bound_sq, "Uniform quadratic covolume bound")
    minimum = maxv = None
    norms = []
    for i in range(n + 1):
        norms.append(max(abs(int(L[i, k])) for k in range(2 * n + 1)))
    ends = [math.gcd(*(int(Z[i, k]) for i in range(n + 1))) for k in (0, 2 * n)]
    if base == 3 and name == "edgeR" and n in (4, 16):
        bound = {4: 14, 16: 3392}[n]
        require(covol_sq < Fraction(1, 2**bound), "Exact small-covolume fixture")
        require(
            ends[0] == 33201 if n == 4 else ends[0] > 2**368,
            "Exact expensive endpoint ideal",
        )
    rec = dict(
        name=name,
        n=n,
        base=base,
        index=index,
        index_bits=math.log2(index),
        sigma=sigma,
        covol_bits=covol_bits,
        endpoint_contents=ends,
        uniform_covol_upper=n * math.log2(float(row_bound)) / 2
        + ((n + 2) ** 2 // 4) * math.log2(b)
        - math.log2(index),
        basis_norm_bits=[log2r(x, b**top) for x in sorted(norms)],
        full_last_upper=log2r(max(norms), b**top),
        full_last_endpoint_lower=math.log2(max(ends)),
        coarse_last_upper=covol_bits
        + sum(sorted(widths, reverse=True)[:n]) * math.log2(b)
        + (n + 1) * math.log2(n + 1) / 2,
        profile_credit=__import__("weighted_points").native_credit(n, 0, base),
    )
    if keep:
        rec.update(
            prefix=bits,
            point_rows=[[int(Z[i, k]) for k in range(2 * n + 1)] for i in range(n + 1)],
        )
    return rec


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        name, ns = spec.split(":")
        for n in map(int, ns.split(",")):
            rec = geometry(name, n, keep=True)
            (OUTPUT / f"geometry_{name}_{n}.json").write_text(json.dumps(rec))
            print(
                json.dumps(
                    {k: v for k, v in rec.items() if k not in ("point_rows", "prefix")}
                ),
                flush=True,
            )
