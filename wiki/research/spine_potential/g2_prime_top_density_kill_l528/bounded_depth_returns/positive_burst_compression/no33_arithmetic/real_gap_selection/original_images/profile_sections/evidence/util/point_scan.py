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

from weighted_points import point_matrix
from point_geometry import geometry


def census(n, count):
    seen = {}
    worst = (0, None)
    shifts = []
    records = []
    for mask in range(count):
        bits = bits_for(n, f"mask{mask}")
        A, o, s = point_matrix(n, bits)
        even_minor = fmpz_mat([[A[i, 2 * (j + 1)] for j in range(n)] for i in range(n)])
        top_minor = fmpz_mat([[A[i, 2 * j] for j in range(n)] for i in range(n)])
        require(int(even_minor.det()) % 2 == 1, "Strict Monge bottom minor is odd")
        require(
            int(top_minor.det()) % 3 != 0, "Strict Monge top minor is a native unit"
        )
        H, U = A.transpose().hnf(transform=True)
        require(U * A.transpose() == H and abs(U.det()) == 1, "Complete kernel chart")
        null = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(n))]
        require(len(null) == n + 1, "Full point dimension")
        ends = tuple(math.gcd(*(int(U[i, k]) for i in null)) for k in (0, 2 * n))
        seen[ends] = seen.get(ends, 0) + 1
        if max(ends) > worst[0]:
            worst = (max(ends), mask)
        ph = __import__("weighted_points").phi_bits(n, bits)
        m = [min(o[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
        g = [max(s[k] + ph[i - k] for k in range(2 * n + 1)) for i in range(1, n + 1)]
        shift = sum(g) - sum(m) - sum(s[k] - o[k] for k in range(2 * n + 1))
        shifts.append(shift)
        records.append(dict(mask=mask, ends=ends, sigma=shift))
    rec = dict(
        n=n,
        count=count,
        endpoint_cases=[
            dict(ends=key, count=value) for key, value in sorted(seen.items())
        ],
        largest_endpoint=worst[0],
        worst_mask=worst[1],
        sigma_range=[min(shifts), max(shifts)],
    )
    (OUTPUT / f"point_census_{n}.json").write_text(
        json.dumps(dict(summary=rec, cases=records))
    )
    print(json.dumps(rec), flush=True)
    row = geometry(f"mask{worst[1]}", n, keep=True)
    (OUTPUT / f"geometry_mask{worst[1]}_{n}.json").write_text(json.dumps(row))
    print(
        json.dumps({k: v for k, v in row.items() if k not in ("point_rows", "prefix")}),
        flush=True,
    )


if __name__ == "__main__":
    census(int(sys.argv[1]), int(sys.argv[2]))
