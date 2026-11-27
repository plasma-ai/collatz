"""Primitive image axes retain the full preimage cost; no negative minimum search."""

from __future__ import annotations
import contextlib
import io
import json
import math

from model import Pricer, fmpz_mat, l1, word_bits
from eliminate import eliminate
from model import credit
from core import require


def check(n, t):
    bits = word_bits(n)
    with contextlib.redirect_stdout(io.StringIO()):
        info, rows = eliminate(n, bits, t)
    pr = Pricer(n, t, bits)
    M = fmpz_mat([list(pr.profile_pair(R)) for R in rows])
    require(M.rank() == 2, "full original image")
    HM, U = M.hnf(transform=True)
    require(U * M == HM, "exact full-image HNF transform")
    require(abs(int(U.det())) == 1, "unimodular complete image transformation")
    axis = [i for i in range(HM.nrows()) if HM[i, 0] == 0 and HM[i, 1] != 0]
    require(len(axis) == 1, "one nonzero primitive vertical image generator")
    i = axis[0]
    R = [
        sum((int(U[i, j]) * rows[j][k] for j in range(len(rows))), start=rows[0][k] * 0)
        for k in range(2 * n + 1)
    ]
    require(
        pr.profile_pair(R) == (0, int(HM[i, 1])), "full integral primitive-axis lift"
    )
    E, V, *_ = pr.cols[3]
    W = V + 3 * n * (n - 1) // 2
    B = int(HM[i, 1])
    require(B % (2**W) == 0, "vertical original image precision divisor")
    # The profile height inequality gives a certified lower bound on EVERY lift
    # of this nonzero axis, stronger if its actual generator is larger than 2^W.
    lower = (
        math.log2(abs(B))
        - math.log2(5)
        - (E + 2 * t) * math.log2(3)
        - n * n * math.log2(8 / 9)
    )
    require(
        abs(B) >= 2**W, "every nonzero axis exceeds the positive-surplus height limit"
    )
    print(
        json.dumps(
            dict(
                n=n,
                t=t,
                dimension=len(rows),
                precision=W,
                vertical_bits=abs(B).bit_length(),
                every_lift_log2H_lower=lower,
                positive_surplus_height_limit=credit(n, t),
                HNF_lift_log2H=math.log2(l1(R)),
                HNF_pair_strict=W - abs(B).bit_length(),
            )
        ),
        flush=True,
    )
