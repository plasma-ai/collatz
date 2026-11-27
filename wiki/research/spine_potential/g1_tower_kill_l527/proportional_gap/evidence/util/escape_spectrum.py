"""Exact Gram--Schmidt lower certificates for the conservative bad lattice.

An LLL row is not a shortest-vector certificate.  Ratios of consecutive
Gram determinants give an exact lower bound valid for every lattice vector.
The comparison with a Minkowski cube uses integer arithmetic only.
"""

from __future__ import annotations

import json
import math
import time

from flint import fmpq, fmpz_mat

from .core import vp
from .exact import require
from .weighted_source import build


def gram_profile(L):
    G = L * L.transpose()
    permutation, _, _, upper = G.fflu()
    require(
        permutation
        == fmpz_mat(
            [[int(i == j) for j in range(L.nrows())] for i in range(L.nrows())]
        ),
        'Exact obligation: permutation == fmpz_mat([[int(i == j) for j in range(L.nrows())] for i in range(L.nrows())])',
    )
    previous = 1
    ratios = []
    for k in range(1, L.nrows() + 1):
        current = int(upper[k - 1, k - 1])
        if k in (1, 2, L.nrows()):
            require(
                current
                == int(fmpz_mat([[G[i, j] for j in range(k)] for i in range(k)]).det()),
                'Exact obligation: current == int(fmpz_mat([[G[i, j] for j in range(k)] for i in range(k)]).det())',
            )
        require(current > 0, 'Exact obligation: current > 0')
        ratios.append(fmpq(current, previous))
        previous = current
    return (previous, ratios)


def logq(x):
    return math.log2(int(x.p)) - math.log2(int(x.q))


def run(h, a=3, eta=1):
    start = time.monotonic()
    S, Out, D, K = build(h, 4 * h + 4, a, eta)
    outputs = S * Out
    e = 2 * h * h + 29 * h + 60
    require(
        min(vp(int(outputs[i, 0]), a) for i in range(55) if outputs[i, 0]) == e,
        'Exact obligation: min((vp(int(outputs[i, 0]), a) for i in range(55) if outputs[i, 0])) == e',
    )
    require(
        min(vp(int(outputs[i, 1]), a) for i in range(55) if outputs[i, 1]) == 0,
        'Exact obligation: min((vp(int(outputs[i, 1]), a) for i in range(55) if outputs[i, 1])) == 0',
    )
    modulus = a**e
    congruence = fmpz_mat(
        [
            [int(outputs[i, 1]) % modulus] + [int(i == j) for j in range(55)]
            for i in range(55)
        ]
        + [[modulus] + [0] * 55]
    )
    H = congruence.hnf()
    B = fmpz_mat([[H[i, j + 1] for j in range(55)] for i in range(56) if H[i, 0] == 0])
    require(
        B.nrows() == 55 and abs(int(B.det())) == modulus,
        'Exact obligation: B.nrows() == 55 and abs(int(B.det())) == modulus',
    )
    p = 13 * h * h + 80 * h
    data = []
    raw = []
    for label, lattice in (('all', S), ('bad', B * S)):
        images = lattice * Out
        embedded = fmpz_mat(
            [
                [int(lattice[i, j]) << p for j in range(60)] + [int(images[i, 0])]
                for i in range(55)
            ]
        )
        reduced, transform = embedded.lll(transform=True)
        require(
            transform * embedded == reduced and abs(int(transform.det())) == 1,
            'Exact obligation: transform * embedded == reduced and abs(int(transform.det())) == 1',
        )
        determinant, squared_gs = gram_profile(reduced)
        lower2 = min(squared_gs)
        mean = math.log2(determinant) / 110
        data.append(
            dict(
                label=label,
                mean_log_length=round(mean, 6),
                gs_min_log_length=round(logq(lower2) / 2, 6),
                gs_max_log_length=round(max(map(logq, squared_gs)) / 2, 6),
                deficit=round(mean - logq(lower2) / 2, 6),
            )
        )
        raw.append((determinant, lower2))
    all_det, _ = raw[0]
    bad_det, bad_lower2 = raw[1]
    require(
        bad_det == all_det * modulus**2,
        'Exact obligation: bad_det == all_det * modulus ** 2',
    )
    certified = int(bad_lower2.p) ** 55 > int(bad_lower2.q) ** 55 * 55**55 * all_det
    radius_bits = math.ceil(math.log2(all_det) / 110 + math.log2(55) / 2)
    while 1 << 110 * radius_bits <= 55**55 * all_det:
        radius_bits += 1
    while radius_bits > 0 and 1 << 110 * (radius_bits - 1) > 55**55 * all_det:
        radius_bits -= 1
    rounded_certified = fmpq(1 << 2 * radius_bits) < bad_lower2
    B = fmpq(1 << radius_bits, 1 << p)
    tail = 240 * D * fmpq(1, a**10) * (1 + fmpq(a, 2) ** 10) * B * fmpq(9, 4) ** (2 * h)
    tail *= fmpq(5, 2 * a) ** (5 * h * (h + 1) // 2) * fmpq(2**14, a**10) ** (3 * h + 3)
    tail /= 1 - fmpq(2**14, a**10)
    height_bound = (2 * (1 << radius_bits) - -int(tail.p) // int(tail.q)).bit_length()
    rec = dict(
        h=h,
        a=a,
        eta=eta,
        K=K,
        p=p,
        e=e,
        index_mean_gain=round(e * math.log2(a) / 55, 6),
        minkowski_radius_log=round(math.log2(all_det) / 110 + math.log2(55) / 2, 6),
        certified_short_escaper=certified,
        rounded_radius_bits=radius_bits,
        rounded_radius_escaper=rounded_certified,
        source_height_bound_bits=height_bound,
        conditional_raw_margin=K - height_bound,
        profiles=data,
        seconds=round(time.monotonic() - start, 2),
    )
    print(json.dumps(rec), flush=True)
    return rec
