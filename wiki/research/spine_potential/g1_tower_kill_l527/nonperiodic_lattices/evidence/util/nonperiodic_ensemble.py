"""Finite test of aligned convex-clock polynomials on the recursive H1 word."""

import json
from math import gcd

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from . import nonperiodic_content as core


def run():
    beta = core.build_beta(180)
    bits, depths, S, T, E = core.coordinates(beta)
    reports = []
    for n in (3, 4, 5, 6, 8):
        rows, precisions, heights = [], [], []
        for r in range(1, n+2):
            f = [r*j*(j-1)-bits[j] for j in range(2*n-1)]
            aa = [fmpq(3**S[j])*fmpq(2)**(f[j]-S[j]) for j in range(2*n-1)]
            bb = [fmpq(E[j])*fmpq(2)**(f[j]-S[j]) for j in range(2*n-1)]
            _, cs, den, content = core.polynomial(aa, bb, n)
            W = r*(n-1)*(n-1)+(5-r)*(n-1)
            V = n*W+core.vp(den, 2)-core.vp(content, 2)
            precisions.append(V)
            heights.append(sum(abs(c) for c in cs).bit_length())
            rows.append(cs+[0]*(n+1-len(cs)))
        Vstar = max(precisions)
        matrix = fmpz_mat([[x << (Vstar-v) for x in row]
                          for row, v in zip(rows, precisions)])
        rank = fmpq_mat(matrix).rank()
        reduced, trans = matrix.lll(transform=True)
        core.ck(trans*matrix == reduced and abs(int(trans.det())) == 1,
                "exact ensemble unimodular transform")
        vectors = [[int(reduced[i,j]) for j in range(n+1)] for i in range(n+1)]
        nonzero = [v for v in vectors if any(v)]
        nonzero.sort(key=lambda v: sum(abs(x) for x in v))
        precision = max(Vstar+50, 100)
        rho = core.seed_mod(S, T, precision)
        losses = []
        for row in nonzero:
            val = core.evaluate(row, rho, 1 << precision)
            core.ck(val == 0 or core.vp(val, 2) >= Vstar, "aligned value precision")
            deriv = [j*row[j] for j in range(1, n+1)]
            value = core.evaluate(deriv, rho, 1 << precision)
            lower = Vstar-T[2*n-2]
            core.ck(value == 0 or core.vp(value, 2) >= lower,
                    "uniform original-prefix first-jet bound")
            losses.append(None if not value else Vstar-core.vp(value, 2))
        Hshort = [sum(abs(x) for x in row).bit_length() for row in nonzero[:2]]
        pgcd = fmpq_poly(nonzero[0]).gcd(fmpq_poly(nonzero[1]))
        report = dict(n=n, rank=rank, Vstar=Vstar, prefix_jet_loss=T[2*n-2],
                      input_heights=heights, input_precisions=precisions,
                      determinant_bits=abs(int(matrix.det())).bit_length(),
                      short_heights=Hshort, common_gcd_degree=pgcd.degree(),
                      actual_jet_losses=losses,
                      jet_adjusted_short_margins=[Vstar-T[2*n-2]-h for h in Hshort])
        reports.append(report)
        print(json.dumps(report), flush=True)
    return dict(checks=core.CHECKS, results=reports)
