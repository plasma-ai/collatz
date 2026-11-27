"""Exact scalar vertical gcd from individually descended actual windows."""

from __future__ import annotations

import json
import math
import time

from util.scalar_profiles import Q, fmpz_mat, kernel, nzhnf, rows, scale


def examine(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    vs = []
    images = []
    fields = []
    for delta in range(-D, D + 2):
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        A *= sc
        C *= sc
        AA = [Q.mul(Q.monomial(j), A) for j in range(20)]
        CC = [Q.mul(Q.monomial(j), C) for j in range(20)]
        fields.extend(
            [[int(c) for z in (x, y) for c in Q.coords(z)] for x, y in zip(AA, CC)]
        )
        con = fmpz_mat(
            [
                [
                    int(Q.project(Q.mul(x, Q.monomial(e))) - w * Q.project(x))
                    for e, w in zip([3, 8, 11, 15, 16], [1, 2, 2, 2, 2])
                ]
                for x in AA
            ]
        )
        out = fmpz_mat([[int(Q.project(x)), int(Q.project(y))] for x, y in zip(AA, CC)])
        K = kernel(con)
        if not K.nrows() == 15:
            raise ValueError('exact scalar obligation: K.nrows() == 15')
        image = nzhnf(K * out)
        if not image.nrows() == 2:
            raise ValueError('exact scalar obligation: image.nrows() == 2')
        images.extend(rows(image))
        si = abs(int(image[1, 1]))
        v2 = Q.vp_int(si, 2)
        va = Q.vp_int(si, a)
        vs.append(si)
        print(
            json.dumps(
                dict(
                    h=h,
                    a=a,
                    delta=delta,
                    vertical_v2=v2,
                    vertical_va=va,
                    odd_other_bits=(si // 2**v2 // a**va).bit_length(),
                    odd_other=str(si // 2**v2 // a**va),
                    scalarA_va=Q.vp_int(int(image[0, 0]), a),
                )
            ),
            flush=True,
        )
    s = math.gcd(*vs)
    v2 = Q.vp_int(s, 2)
    va = Q.vp_int(s, a)
    full = nzhnf(fmpz_mat(images))
    fs = abs(int(full[1, 1]))
    fv = Q.vp_int(fs, 2)
    bf = nzhnf(fmpz_mat(fields))
    if not bf.nrows() == 40:
        raise ValueError('exact scalar obligation: bf.nrows() == 40')

    def element(rr):
        return sum((Q.fmpq(rr[j]) * Q.monomial(j) for j in range(20)), Q.ZERO)

    ars = [element(rr) for rr in rows(bf)]
    crs = [element(rr[20:]) for rr in rows(bf)]
    con = fmpz_mat(
        [
            [
                int(Q.project(Q.mul(x, Q.monomial(e))) - w * Q.project(x))
                for e, w in zip([3, 8, 11, 15, 16], [1, 2, 2, 2, 2])
            ]
            for x in ars
        ]
    )
    out = fmpz_mat([[int(Q.project(x)), int(Q.project(y))] for x, y in zip(ars, crs)])
    hout = nzhnf(kernel(con) * out)
    ss = abs(int(hout[1, 1]))
    sv = Q.vp_int(ss, 2)
    gg = abs(int(hout[0, 0]))
    ga = Q.vp_int(gg, a)
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                summary=True,
                vertical_v2=v2,
                vertical_va=va,
                vertical_residual=str(s // 2**v2 // a**va),
                separate_sum_v2=fv,
                separate_sum_residual=str(fs // 2**fv),
                complete_v2=sv,
                complete_residual=str(ss // 2**sv),
                complete_A_va=ga,
                complete_A_residual=str(gg // a**ga),
                seconds=time.monotonic() - start,
            )
        ),
        flush=True,
    )
    return hout
