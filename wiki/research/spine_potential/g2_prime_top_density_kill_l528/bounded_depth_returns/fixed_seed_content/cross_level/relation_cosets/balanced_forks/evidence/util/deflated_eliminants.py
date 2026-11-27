"""Exact source-root deflation and factor identification; finite data only."""

import itertools
import json
import sys
from math import gcd
from pathlib import Path
from fractions import Fraction
from sympy import Matrix, Poly, symbols, factor_list

sys.path.insert(0, sys.argv[1])
from util.cosets import image
from util.checks import require
from util.relations import v2
from coupled_shifts import setup

Z = symbols('Z')


def normalize(poly):
    coeffs = list(map(int, poly.all_coeffs()))
    g = gcd(*coeffs)
    return Poly.from_list([x // g for x in coeffs], Z)


def run(z0, ts):
    hist, C, d = setup(z0, ts, 14)
    fs = [
        k
        for k in range(1, min(12, len(hist[1]) - max(ts)))
        if any(sum(ci * hist[0][t + k] for ci, t in zip(c, ts)) for c in C)
    ]
    records = []
    for ks in list(itertools.combinations(fs[:7], len(C)))[:16]:
        forms = [[image(hist, ts, c, k) for c in C] for k in ks]
        # Common row contents are irrelevant to the primitive eliminant and
        # removing them before expansion keeps the exact calculation small.
        rows = []
        for fs0 in forms:
            g = gcd(*(x for pair in fs0 for x in pair))
            rows.append([(a * Z + b) / g for a, b in fs0])
        poly = Poly(Matrix(rows).det(method='domain-ge'), Z)
        if poly.is_zero:
            records.append(dict(shifts=ks, identically_zero=True))
            continue
        poly = normalize(poly)
        mult = 0
        while poly.eval(z0) == 0:
            poly = poly.exquo(Poly(Z - z0, Z))
            mult += 1
        coeffs = list(map(int, poly.all_coeffs()))
        val = int(poly.eval(z0))
        h = sum(map(abs, coeffs))
        q = Fraction(2 ** v2(val), h)
        require(
            q <= z0 ** poly.degree(), 'deflated_eliminants: q <= z0 ** poly.degree()'
        )
        factors = []
        for pp, exponent in factor_list(poly)[1]:
            pp = normalize(pp)
            cc = list(map(int, pp.all_coeffs()))
            ev = int(pp.eval(z0))
            item = dict(
                coefficients=cc,
                power=exponent,
                Q=str(Fraction(2 ** v2(ev), sum(map(abs, cc)))),
            )
            matches = []
            if pp.degree() == 1:
                for t in range(len(hist[2])):
                    a, b = hist[2][t], hist[3][t]
                    g = gcd(a, b)
                    if cc == [a // g, b // g] or cc == [-a // g, -b // g]:
                        matches.append(t)
            item['ordinary_prefix_matches'] = matches
            factors.append(item)
        records.append(
            dict(
                shifts=ks,
                identically_zero=False,
                removed_source_multiplicity=mult,
                remaining_degree=int(poly.degree()),
                primitive_coefficients=coeffs,
                Q=str(q),
                primitive_precision=v2(val),
                factors=factors,
            )
        )
    return dict(seed=z0, cuts=ts, rank=len(C), rows=records)


if __name__ == '__main__':
    result = [
        run(z0, ts)
        for z0, ts in [
            (704, [21, 31, 37, 41]),
            (28, [7, 11, 14, 36, 42, 59]),
            (28, [11, 14, 36, 42, 59]),
            (704, [12, 13, 14, 16]),
            (28, [0, 3, 4, 24]),
            (28, [5, 6, 7, 9, 11, 21]),
        ]
    ]
    Path(sys.argv[2]).write_text(json.dumps(result, indent=2))
    for row in result:
        rr = [r for r in row['rows'] if not r['identically_zero']]
        df = [r for r in rr if r['removed_source_multiplicity']]
        print(
            row['seed'],
            row['cuts'],
            'tested',
            len(row['rows']),
            'nonzero',
            len(rr),
            'deflated',
            len(df),
            'degrees',
            sorted({r['remaining_degree'] for r in df}),
            flush=True,
        )
        for r in df[:3]:
            print(r, flush=True)
