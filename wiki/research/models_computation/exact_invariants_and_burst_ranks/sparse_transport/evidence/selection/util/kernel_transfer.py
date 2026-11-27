"""Saturated integral-kernel first test of the difference-series repair.

Tests exact transfer of Padé forms on the same complete original. It does
not assert uniform nonvanishing. In particular the source target persists.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import random
import sys

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
UTIL = ROOT / "wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/util"
sys.path.insert(0, str(UTIL))
import balanced as b


A, B, D, C = b.A, b.B, b.D, b.C
H = A-B


def shift(poly):
    return [0]+poly


def sub(a, c):
    return [(a[i] if i < len(a) else 0)-(c[i] if i < len(c) else 0)
            for i in range(max(len(a), len(c)))]


def conv(a, c):
    result = [0]*(len(a)+len(c)-1)
    for i, aa in enumerate(a):
        for j, cc in enumerate(c):
            result[i+j] += aa*cc
    return result


def main():
    rng = random.Random(126513)
    rows = []
    for r in (1, 2, 4, 8, 12):
        degree = 2*r
        bits = [rng.randrange(2) for _ in range(3*r+12)]
        reserves = [9]+[v for bit in bits for v in ((9, 10) if bit else (10, 9))]+[9]
        src = b.m.make_source(reserves, ["A"]*(len(reserves)-1))
        section_z = [8**rr*(tt//3) for rr, tt in zip(reserves[1:], src["ts"][1:])]
        y = [z//2**27 for z in section_z[::2]]
        W, rem = divmod(y[2]-y[1], D)
        b.m.require(rem == 0 and W > 0, "source difference is a positive integer")
        tail = bits[1:]
        beta = F(-A*(H*y[1]+C), D*H)
        target = -A*W
        b.m.require(((1-b.Q)*beta-tail[0])/b.Q == target,
                    "difference target retains the actual source W")
        b.m.require(H % beta.denominator == 0, "odd source denominator divides H")
        # Coefficient of x^(L-1) includes the finite tail ending at zero.
        delta = sub(tail, shift(tail))[1:]
        matrix = [[tail[j-k] for k in range(degree+1)]
                  for j in range(degree+1, 3*r+1)]
        basis = b.full_integer_basis(matrix)
        count = 0
        nonzero = 0
        for qe in basis:
            coeff = conv(qe, tail)
            pe = coeff[:degree+1]
            b.m.require(all(x == 0 for x in coeff[degree+1:3*r+1]), "saturated-kernel contact")
            qf = shift(qe)
            pf = sub(sub(pe, shift(pe)), [tail[0]*c for c in qe])
            error_e = sub(conv(qe, tail), pe)
            error_f = sub(conv(qf, delta), pf)
            b.m.require(error_f == sub(error_e, shift(error_e)), "formal forward form transfer")
            ve = b.polynomial_value(qe, b.Q)*beta-b.polynomial_value(pe, b.Q)
            vf = b.polynomial_value(qf, b.Q)*target-b.polynomial_value(pf, b.Q)
            b.m.require(vf == (1-b.Q)*ve, "evaluated escape equivalent")
            ie = beta.denominator*A**degree*ve
            jf = A**(degree+1)*vf
            b.m.require(ie.denominator == jf.denominator == 1, "cleared forms integral")
            b.m.require(jf == (H//beta.denominator)*ie,
                        "cleared forms differ only by an odd constant factor")
            qback = sub(qf, shift(qf))
            pback = sub(shift(pf), [-tail[0]*c for c in qf])
            vb = b.polynomial_value(qback, b.Q)*beta-b.polynomial_value(pback, b.Q)
            b.m.require(vb == b.Q*vf, "converse form transfer")
            count += 1
            nonzero += ve != 0
        rows.append(dict(r=r, kernel_dimension=count, nonzero_forms=nonzero,
                         R=str(src["R"]), companion=str(src["m"]),
                         W=str(W), beta_denominator=str(beta.denominator),
                         odd_transfer_factor=str(H//beta.denominator)))
    (OUTPUT / "kernel_transfer.json").write_text(json.dumps(dict(rows=rows, checks=b.m.CHECKS), indent=2)+"\n")
    print([dict(r=row["r"], dimension=row["kernel_dimension"], nonzero=row["nonzero_forms"])
           for row in rows])
    print("checks", b.m.CHECKS)


if __name__ == "__main__":
    main()
