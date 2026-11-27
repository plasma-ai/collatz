"""Actual endpoint relations surviving the interior-kernel quotient."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat

from util import scalar_common as Q
from util.asymmetric_transfer import connection, scale

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def local(h, a, d, verify):
    m = 18 * h // 5
    cs, _ = connection(h, m, d, a)
    # Relative safe scales avoid introducing the common quadratic normalizer.
    base = scale(h, m, d, a)
    cs = [c * base / scale(h, m, d + j, a) for j, c in enumerate(cs)]
    den = math.lcm(*(int(c.q) for z in cs for c in Q.coords(z)))
    iv = [int(c * den) for z in cs for c in Q.coords(z)]
    gg = math.gcd(*iv)
    iv = [v // gg for v in iv]
    zs = [
        sum((Q.monomial(e) * iv[20 * j + e] for e in range(20)), Q.ZERO)
        for j in range(4)
    ]
    need(zs[0] and zs[3], 'both endpoint coefficients nonzero')
    if verify:
        fs = [Q.forms(h, m, d + j, a) for j in range(4)]
        for comp in range(4):
            total = Q.ZERO
            for j, z in enumerate(zs):
                f = fs[j]
                value = (f[0], f[1], f[2][0], f[2][1])[comp] * scale(h, m, d + j, a)
                total += Q.mul(z, value)
            need(total == Q.ZERO, 'complete source-null identity')
    powers = [
        [int(c) for z in zs for c in Q.coords(Q.mul(Q.monomial(e), z))]
        for e in range(20)
    ]
    need(fmpz_mat(powers).rank() == 20, 'twenty independent rational relations')
    return dict(
        h=h,
        a=a,
        delta=d,
        primitive_bits=max(abs(v).bit_length() for v in iv),
        relation_hex=[hex(v) for v in iv],
        four_components_checked=verify,
    )


def run(checker):
    held = json.loads((ASSETS / 'endpoint_relations.json').read_text())
    domain = [
        (h, a, d)
        for h, a in ((12, 3), (18, 3), (12, 5), (312, 3))
        for d in (-h // 6, h // 6 - 2)
    ]
    need([(r['h'], r['a'], r['delta']) for r in held] == domain, 'endpoint test domain')
    for record in held:
        h, a, d = record['h'], record['a'], record['delta']
        need(local(h, a, d, h <= 18) == record, 'complete endpoint relation and rank')
        checker.check(
            f'h={h}, a={a}, left={d}: twenty independent endpoint relations', True
        )
    nu = Fraction(111761, 9000)
    gap = (Fraction(2549, 300) * Fraction(3, 2) - nu) / 94
    need(gap == Fraction(184, 52875) and gap > 0, 'rational threshold separation')
    need(3**2 > 2**3, 'strict elementary lower bound for log2(3)')
    checker.check('rank-95 threshold strictly exceeds the endpoint-null rate', True)
