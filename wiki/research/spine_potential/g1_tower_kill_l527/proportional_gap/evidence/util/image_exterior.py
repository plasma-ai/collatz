"""Source volumes and image indices using only matrices with at most seven columns."""

from __future__ import annotations

import json
import math
import time

from flint import fmpz_mat

from .core import vp
from .exact import require
from .field_descent import monomial, mul, project
from .weighted_source import PI, E, field_data


def lattice_index(mat):
    H = mat.hnf()
    nonzero = [
        [int(H[i, j]) for j in range(H.ncols())]
        for i in range(H.nrows())
        if any(H[i, j] for j in range(H.ncols()))
    ]
    require(len(nonzero) == H.ncols(), 'len(nonzero) == H.ncols()')
    return abs(int(fmpz_mat(nonzero).det()))


def data(h, a=3, eta=1, raw=False):
    start = time.monotonic()
    fd = field_data(h, 2, 4 * h + 4, a, eta)
    eq = [[] for _ in range(5)]
    outs = []
    for A, C in fd:
        for e in range(20):
            ae = mul(monomial(e), A)
            ce = mul(monomial(e), C)
            for j, f in enumerate(E[1:]):
                eq[j].append(project(mul(monomial(f), ae)) - PI[f] * project(ae))
            outs.append([project(ae), -project(ce)])
    ieq = []
    for row in eq:
        den = math.lcm(*(int(x.q) for x in row))
        vals = [int(x * den) for x in row]
        g = math.gcd(*vals)
        ieq.append([x // g for x in vals])
    D = math.lcm(*(int(x.q) for row in outs for x in row))
    canonical_d = (234 * h * h + 804 * h + 78 + 19) // 20
    canonical_D = 2**canonical_d * a ** (28 * h + 60)
    require(canonical_D % D == 0, 'canonical denominator clears the image')
    scale = canonical_D // D
    require(
        scale > 0 and scale & (scale - 1) == 0,
        'tested normalization saves only a power of two',
    )
    outs = [[int(x * D) for x in row] for row in outs]
    G = fmpz_mat([[ieq[j][i] for j in range(5)] + outs[i] for i in range(60)])
    G5 = fmpz_mat([[G[i, j] for j in range(5)] for i in range(60)])
    G6 = fmpz_mat([[G[i, j] for j in range(6)] for i in range(60)])
    i5 = lattice_index(G5)
    i6 = lattice_index(G6)
    i7 = lattice_index(G)
    require(i7 % i5 == 0, 'i7 % i5 == 0')
    require(i6 % i5 == 0, 'i6 % i5 == 0')
    idx = i7 // i5
    lead = i6 // i5
    H = G.hnf()
    image_rows = [
        [int(H[i, j]) for j in range(5, 7)]
        for i in range(60)
        if not any(H[i, j] for j in range(5))
    ]
    content = math.gcd(*(x for row in image_rows for x in row))
    require(content > 0 and lead % content == 0, 'content > 0 and lead % content == 0')
    escape_modulus = lead // content
    other_lead = escape_modulus // a ** vp(escape_modulus, a)
    gd5 = int((G5.transpose() * G5).det())
    gd6 = int((G6.transpose() * G6).det())
    gd7 = int((G.transpose() * G).det())
    p = 13 * h * h + 80 * h
    e = 2 * h * h + 29 * h + 60
    meanS = (math.log2(gd5) / 2 - math.log2(i5)) / 55
    meanZ = (math.log2(gd7) / 2 - math.log2(i7)) / 53
    meanN = (
        math.log2((gd5 << 2 * p) + gd6) / 2 - math.log2(i5) - p + e * math.log2(a)
    ) / 55
    index2 = vp(idx, 2)
    indexa = vp(idx, a)
    rest = idx // 2**index2 // a**indexa
    rec = dict(
        h=h,
        a=a,
        eta=eta,
        meanS=meanS,
        meanZ=meanZ,
        meanN_minus_p=meanN,
        H5_lower_from_null=meanN - meanZ - math.log2(53) / 2,
        constraint_index_bits=i5.bit_length(),
        constraint_index_v2=vp(i5, 2),
        constraint_index_va=vp(i5, a),
        constraint_index_hex=hex(i5),
        constraint_gram_log=math.log2(gd5) / 2,
        output_common_content=content,
        leading_gcd_bits=lead.bit_length(),
        escape_modulus_va=vp(escape_modulus, a),
        extra_escape_bits=other_lead.bit_length(),
        extra_escape_hex=hex(other_lead),
        image_index_v2=index2,
        image_index_va=indexa,
        image_other_bits=rest.bit_length(),
        image_other_hex=hex(rest),
        seconds=time.monotonic() - start,
    )
    if raw:
        image_rows = [row for row in image_rows if any(row)]
        require(
            len(image_rows) == 2 and abs(int(fmpz_mat(image_rows).det())) == idx,
            'len(image_rows) == 2 and abs(int(fmpz_mat(image_rows).det())) == idx',
        )
        K = vp(D, 2) + (65 * h * h + 890 * h + 622 + 19) // 20
        return (rec, image_rows, K)
    print(json.dumps(rec), flush=True)
    return rec
