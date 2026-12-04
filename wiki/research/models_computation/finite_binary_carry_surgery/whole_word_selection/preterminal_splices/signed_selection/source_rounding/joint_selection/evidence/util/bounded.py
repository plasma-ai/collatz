"""Exact count reduction, power diagnostics and an unpaid-cofactor witness."""

import json
from math import comb, gcd
from fractions import Fraction

from .core import affine, check, integral, phase


def count():
    bad = []
    a = 3
    for k in range(2, 4001):
        a *= 3
        p = a.bit_length()
        d = 2**p - a
        if comb(p - 1, k - 1) >= d:
            bad.append((k, p, comb(p - 1, k - 1), d))
    check([(k, p) for k, p, _, _ in bad] == [(3, 5), (5, 8), (17, 27)], "exceptions")
    check(3**100 < 2**159, "log2(3)<159/100")
    check(2**1840 > 1440**10 * 4000**133, "elementary analytic tail base")
    print(
        json.dumps(
            {
                "exceptions": bad,
                "last_k": 4000,
                "tail_base_tenth_power_ratio_floor": 2**1840 // (1440**10 * 4000**133),
            }
        ),
        flush=True,
    )


def local_counter():
    b, c, r = ("1101111", "001010", "1100010010010111")
    w, v = (b + r, c + r)
    aw, sw, qw = affine(w)
    av, sv, qv = affine(v)
    d = (qw - aw) // gcd(qw - aw, sw)
    src = phase(w, offset=d)
    tgt = phase(v, offset=d)
    ab, sb, qb = affine(b)
    ac, sc, qc = affine(c)
    g = gcd(qw - aw, qv - av)
    check(integral(w, offset=d), "native source")
    check(
        (ab * qc - ac * qb) % g == 0 and (sb * qc - sc * qb) % g == 0,
        "local affine collision",
    )
    check(max(tgt) < max(src) and min(tgt) > 0, "whole rational cap")
    check(not integral(v, offset=d), "unpaid cofactor")
    check((aw, sw, qw) == (4782969, 37185853, 8388608), "literal source data")
    check((av, sv, qv) == (59049, 15742172, 4194304), "literal target data")
    check(d == 45641 and g == 79, "literal native offset and shared factor")
    check((min(src), max(src)) == (107351, 6831016), "source full extrema")
    check(
        (min(tgt), max(tgt))
        == (Fraction(555040201, 52345), Fraction(9094790788, 52345)),
        "target full rational extrema",
    )
    check(
        gcd(d, qv - av) == 1 and (sv // g) % 52345 == 42233,
        "literal unpaid full cofactor",
    )
    print(
        json.dumps(
            dict(
                w=w,
                v=v,
                b=b,
                c=c,
                retained=r,
                offset=d,
                G=g,
                source_data=(aw, sw, qw),
                target_data=(av, sv, qv),
                source_min=str(min(src)),
                source_max=str(max(src)),
                target_min=str(min(tgt)),
                target_max=str(max(tgt)),
                target_N=(qv - av) // gcd(qv - av, d),
                cofactor_residue=sv // g % ((qv - av) // g),
            )
        ),
        flush=True,
    )
