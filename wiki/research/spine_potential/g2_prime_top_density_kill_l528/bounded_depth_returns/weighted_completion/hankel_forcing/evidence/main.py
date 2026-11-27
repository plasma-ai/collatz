"""Exact finite evidence for L9444--L9445 and the scoped filter repairs.

Run from the repository root with uv run --no-sync python -O <this file>.
Default and --quick run the same suite, normally within a minute. Integer
and rational arithmetic only; SymPy and python-flint are project dependencies.
The sole external fixture is integer_defects/evidence/assets/first_carry.json,
resolved from this file. Written proofs carry the universal conclusions.
"""

from __future__ import annotations

import itertools
import json
import random
import sys
from functools import reduce
from math import gcd
from pathlib import Path

from flint import fmpz_mat
from sympy import Matrix

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
P, Q, D = 243, 128, 115
CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def kernel(rows, n):
    if not rows:
        return Matrix.eye(n)
    mat = fmpz_mat([[row[j] for row in rows] for j in range(n)])
    _, transform = mat.hnf(transform=True)
    rank = mat.rank()
    out = Matrix([[int(transform[i, j]) for j in range(n)] for i in range(rank, n)])
    if out.rows:
        need(Matrix(rows)*out.T == Matrix.zeros(len(rows), out.rows),
             "integral HNF kernel annihilates every row")
    return out


def original(bits, prescribed=None):
    n = len(bits)
    modulus = Q**n
    deposit = D*sum(s*Q**i*P**(n-1-i) for i, s in enumerate(bits))
    residue = deposit*pow(P**n, -1, modulus) % modulus
    y0 = residue+modulus*((107-residue)*pow(modulus, -1, D) % D)
    if y0 < 107:
        y0 += D*modulus
    if prescribed is not None:
        need(y0 == prescribed, "original CRT source equals retained source")
    ys = [y0]
    for s in bits:
        y = ys[-1]
        need(y >= 107 and y % D == 107 and y % Q == s,
             "positive original binary residue")
        x = (36*y-172)//D-1
        for bit in ((1, 1, 0, 1, 1, 1, 0), (1, 1, 1, 0, 1, 1, 0))[s]:
            need(x % 2 == bit, "literal shortcut branch")
            x = (3*x+1)//2 if bit else x//2
        ys.append((P*y-D*s)//Q)
        need(x+1 == (36*ys[-1]-172)//D, "literal original endpoint")
    return ys


def lattice_checks():
    asset = HERE.parents[1]/"integer_defects/evidence/assets/first_carry.json"
    data = json.loads(asset.read_text())
    bits = list(map(int, data["word"]))
    ys = original(bits, int(data["y0"]))
    out = []
    for w, L in ((2, 2), (4, 4), (4, 8), (6, 12), (6, 24)):
        rows = [[bits[k+i] for i in range(L+1)] for k in range(w)]
        mat = Matrix(rows)
        B = kernel(rows, L+1)
        values = B*Matrix(ys[:L+1])
        g = reduce(gcd, map(int, values), 0)
        need(g != 0 and g % Q**w == 0, "whole image has the required divisor")
        C = kernel([list(map(int, values))], B.rows)
        if B.rows == 1:
            prime_det2 = 1
        else:
            Bprime = C*B
            prime_det2 = (Bprime*Bprime.T).det()
        gram = B*B.T
        projected_norm2 = (values.T*gram.inv()*values)[0]
        need(gram.det()*projected_norm2 == prime_det2*g*g,
             "exact image-covolume identity")
        need(prime_det2 >= 1 and prime_det2 == int(prime_det2),
             "zero-evaluation kernel has positive integral Gram determinant")
        if mat.rank() == w:
            need(4**w*(mat*mat.T).det() <= (L+2)**(w+1),
                 "bordered binary determinant bound")
        out.append({"w": w, "L": L, "kernel_rank": B.rows,
                    "image_gcd": str(abs(g)), "kernel_gram_det": str(gram.det())})
    need(any(r["kernel_rank"] == 1 for r in out), "rank-one kernel case included")
    return out


def hankel_det(bits, n):
    return Matrix([[bits[i+j] for j in range(n)] for i in range(n)]).det()


def normal_order_checks():
    rng = random.Random(15000)
    checked = 0
    for _ in range(80):
        bits = [rng.randrange(2) for _ in range(24)]
        for h in range(1, 6):
            H = Matrix([[bits[i+j] for j in range(h)] for i in range(h)])
            Dh = H.det()
            if not Dh:
                continue
            coefficients = H.inv()*Matrix(bits[h:2*h])
            for j in range(h, len(bits)-h):
                e = bits[j+h]-sum(coefficients[k]*bits[j+k] for k in range(h))
                if not e:
                    continue
                if 2*j+1 <= len(bits):
                    need(all(hankel_det(bits, k) == 0 for k in range(h+1, j+1)),
                         "no normal order before the first residual")
                    predicted = (-1)**((j-h)*(j-h+1)//2)*Dh*e**(j-h+1)
                    need(hankel_det(bits, j+1) == predicted,
                         "first residual gives the normal-order determinant")
                    checked += 1
                break
    need(checked == 234, "fixed normal-order sample retains its exact coverage")
    return checked


def constants_and_controls():
    endpoints = []
    for w in (1000, 15000):
        lhs = 4**w*Q**(4*w+2)
        rhs = (w+3)**(w+1)*(w+2)*2**4000*P**(2*w+2)
        need(lhs > rhs, "exact binary forcing endpoint")
        endpoints.append({"w": w, "squared_margin_bits_lower":
                          lhs.bit_length()-rhs.bit_length()-1})
        need(4**w*2**(4*w+2) < (w+3)**(w+1)*(w+2)*4**2*3**(2*w+2),
             "denominator-two infinite-orbit control fails this forcing band")
        need(lhs < (w+3)**(w+1)*(w+2)*2**4000*3125**(2*w+2),
             "changed quinary multiplier fails the ternary forcing band")
    need(P**10 > 2**79, "rational multiplier exceeds the stated fractional power")
    need(1000**500 < 2**5000 and 1001 < 2**10, "Cramer coefficient envelope")
    need(7*15000 > 2000+1000+5010, "zero initial evaluation forced")
    need(9*15000//10-7*1000 > 5010, "same-window real contradiction margin")
    need(7*286 > 2000, "a first nonzero digit occurs before index 286")
    for w in (1, 1000, 15000):
        need((w+5)*(w+2)**2-(w+3)**2 == w**3+8*w**2+18*w+11,
             "concavity polynomial")
    for seed in (0, 1):
        need(Q*seed == P*seed-D*seed and seed-seed == 0,
             "binary fixed points have zero geometric component")
    states, digits = [4], []
    for _ in range(2):
        digits.append(-P*states[-1] % Q)
        states.append((P*states[-1]+digits[-1])//Q)
    gamma = (P, -P-Q, Q)
    source = sum(a*P**i*Q**(2-i) for i, a in enumerate(gamma))
    constant = Q**2*(digits[1]-digits[0])
    content = gcd(source, constant)
    need(source == 0 and content != 0 and abs(constant)//content == 1,
         "source-null full-digit filter loses every primitive precision bit")
    need(any(s not in (0, 1) for s in digits), "full-digit control is outside binary alphabet")
    for seed, period in ((5, 3), (17, 11)):
        x, signed = seed, -seed
        for _ in range(period):
            x = (3*x-1)//2 if x % 2 else x//2
            signed = (3*signed+1)//2 if signed % 2 else signed//2
            need(signed == -x, "signed control transport")
        need(x == seed and signed < 0, "signed positive cycle does not give positive expanding source")
    return endpoints


def recurrence_mass_and_quadratic():
    bits = list(map(int, "100110010100001010011010"))
    a = [60, -42, 1, -107, 117, 57, -62, -25, 168, -45, -19, -73, 9]
    mat = Matrix([[bits[k+i] for i in range(13)] for k in range(12)])
    need(mat.rank() == 12 and mat*Matrix(a) == Matrix.zeros(12, 1),
         "unique finite recurrence witness")
    need(reduce(gcd, a) == 1 and sum(map(abs, a)) == 785 and a[-1] != 0,
         "primitive finite recurrence exceeds the propagation mass")
    original(bits, 20368842426360486465958333843167301071847533376168577)
    ranks = []
    for r in range(6):
        n = 2**r
        rows = []
        for word in itertools.product((0, 1), repeat=r+1):
            first = sum(word[i] << (r-1-i) for i in range(r))
            last = sum(word[i+1] << (r-1-i) for i in range(r))
            row = [0]*(2*n)
            row[last] += 1
            row[first] -= 1
            rows.append(row)
            row = [0]*(2*n)
            row[n+last] += Q
            row[n+first] -= P
            row[last] -= 2*D*word[0]
            rows.append(row)
        rank = Matrix(rows).rank()
        need(rank == 2*n, "universal quadratic source coefficients vanish")
        ranks.append(rank)
    return {"mass": sum(map(abs, a)), "quadratic_ranks": ranks}


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    data = {"lattices": lattice_checks(), "normal_order_identities": normal_order_checks(),
            "forcing_endpoints": constants_and_controls(),
            "scoped_repairs": recurrence_mass_and_quadratic()}
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir/"hankel_forcing.json").write_text(json.dumps(data, indent=2)+"\n")
    return CHECK.finish()


if __name__ == "__main__":
    sys.exit(main())
