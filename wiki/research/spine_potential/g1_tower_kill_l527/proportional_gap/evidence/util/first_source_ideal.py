"""First tests of the pure-A dual branch and its source-sensitive local repair."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq_mat, fmpz_mat

from util.asymmetric_transfer import scale
from util.asymmetric_windows import (
    coords,
    forms,
    log2int,
    monomial,
    mul,
    require,
    vp_int,
)


def emit(**kw):
    print(json.dumps(kw), flush=True)


def main(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    ds = list(range(-D, D + 2))
    As = [forms(h, m, d, a)[0] * scale(h, m, d, a) for d in ds]
    M = fmpz_mat(
        [[int(c) for c in coords(mul(monomial(j), A))] for A in As for j in range(20)]
    )
    H = M.hnf()
    B = fmpz_mat([[H[i, j] for j in range(20)] for i in range(20)])
    inverse = fmpq_mat(B).inv()
    nI = math.lcm(*(int(inverse[0, j].q) for j in range(20)))
    image = abs(int(B.det()))
    v2, vA = vp_int(nI, 2), vp_int(nI, a)
    require(
        vA == (m - 2 * h) * (m - 2 * h + 21) // 2 + 10 and v2 <= 1,
        'exact multiplier and dyadic scalar ideal parts',
    )
    residual = nI // (2**v2 * a**vA)
    retained = {
        (3, 6): 95,
        (3, 12): 28405,
        (3, 24): 181713054352765,
        (3, 36): 5161559308890289825,
    }
    if (a, h) in retained:
        require(residual == retained[a, h], 'retained first-source scalar residual')
    # Bounded trial division; no large factorization is used.
    fac = []
    rem = residual
    for p in range(3, 10001, 2):
        if rem % p == 0:
            e = 0
            while rem % p == 0:
                rem //= p
                e += 1
            fac.append([p, e])
    if rem > 1:
        fac.append([str(rem), 'unfactored'])
    supports = []
    for p, e in fac:
        if not isinstance(p, int):
            continue
        ell0 = [
            l
            for l in range(1, 2 * h + 1)
            if pow(a, 9 * l, p) == 1 and pow(2, 117 * l, p) == 1
        ]
        ell1 = [
            l
            for l in range(1, 2 * h + 1)
            if pow(a, 15 * l, p) == 1 and pow(2, 39 * l, p) == 1
        ]
        supports.append(dict(p=p, source0=ell0[:8], source1=ell1[:8]))
    emit(
        h=h,
        a=a,
        Aideal_log=log2int(image),
        nI_log=log2int(nI),
        v2=v2,
        va=vA,
        expected_a=(m - 2 * h) * (m - 2 * h + 21) // 2 + 10,
        residual=str(residual),
        factors=fac,
        supports=supports,
        seconds=time.monotonic() - start,
    )
