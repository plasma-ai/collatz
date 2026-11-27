"""Exact evidence for affine ternary pair agreement and sparse occupancy.

Run with uv run --no-sync python -O <this file>. Default and --quick
run the same short suite. Inputs are defined here; no cached results or
external mathematical fixtures are needed. Written proofs give the
offset reduction, large-product bound and all-order short-interval result.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def digit_code(k, base=3):
    return sum((((k//base**(2-j)) % base) % 2) << j for j in range(3))


CODES = [digit_code(k) for k in range(27)]
WEIGHTS = [CODES.count(v) for v in range(8)]
VARIANCES = [0,604,1012,2520,1996,2356,3600,2380,1828,8100,3268,2020,
             7920,7684,7684,7920,2020,3268,8100,1828,2380,3600,2356,
             1996,2520,1012,604]
SMALL_MAXIMA = [F(8,27),F(7,33),F(35,162),F(13,45),F(187,945),
                F(215,1134),F(23,126),F(217,1188)]
SMALL_COUNTS = [88,21,18,9,10,3,5,2]


def counts(n):
    out = [[0]*8 for _ in range(27)]
    for r in range(27):
        for j, c in enumerate(CODES):
            out[r][c] += ((j+1)*n-1-r)//27-(j*n-1-r)//27
    return out


def correlation(A, B, k):
    return sum(A[r][v]*B[(r+k)%27][v] for r in range(27) for v in range(8))


def pair_mass(m, n, k):
    return F(correlation(counts(n), counts(m), k), 27*m*n)


def pair_sweep(m, n, k):
    """Independent integration at all rational endpoints, without CRT counts."""
    length = 27*m*n
    boundaries = ({0,length} | set(range(n,length,n))
                  | {j*m-k for j in range((length+k)//m+2) if 0<j*m-k<length})
    bs = sorted(boundaries)
    good = 0
    for a, b in zip(bs, bs[1:]):
        v = CODES[((a+b)//(2*n)) % 27]
        w = CODES[((a+b+2*k)//(2*m)) % 27]
        if v == w:
            good += b-a
    return F(good,length)


def residue_checks():
    need(WEIGHTS == [2**(3-v.bit_count()) for v in range(8)], "ternary code weights")
    need(sum(w*w for w in WEIGHTS) == 125, "independent agreement numerator")
    arrays = [counts(b) for b in range(27)]
    nums = []
    for b, A in enumerate(arrays):
        need(all(sum(row)==b for row in A), "each residue has b representatives")
        need(all(sum(A[r][v] for r in range(27))==b*WEIGHTS[v] for v in range(8)),
             "code column counts")
        num = 27*correlation(A,A,0)-125*b*b
        nums.append(num)
        need(num == VARIANCES[b], "exact residue variance numerator")
        need(0 <= num <= 8100, "uniform residue variance bound")
    for n in range(90):
        A, b, q = counts(n), n % 27, n//27
        need(all(A[r][v] == q*WEIGHTS[v]+arrays[b][r][v]
                 for r in range(27) for v in range(8)), "quotient and residue decomposition")
    need(F(125,729)+F(100,9*90) == F(215,729) < F(8,27), "all large products covered")
    return nums


def finite_pairs():
    rows, by_m = [], []
    for m in range(1,9):
        part = []
        for n in range(m+1,90//m+1):
            if m*n > 89 or math.gcd(m,n) != 1:
                continue
            A, B = counts(n), counts(m)
            vals = [F(correlation(A,B,k),27*m*n) for k in range(27)]
            for val in vals:
                need(val <= F(8,27), "finite coprime pair and affine offset")
            need(all(vals[k] == vals[-k%27] for k in range(27)), "offset reflection check")
            row = {"m":m,"n":n,"maximum":str(max(vals)),"offset":vals.index(max(vals))}
            rows.append(row)
            part.append(max(vals))
        need(len(part) == SMALL_COUNTS[m-1], "complete small-product pair count")
        need(max(part) == SMALL_MAXIMA[m-1], "small-product maximum table")
        by_m.append({"m":m,"pairs":len(part),"maximum":str(max(part))})
    need(len(rows)==156, "all 156 small-product pairs")
    need(pair_mass(1,2,13) == F(8,27), "affine equality case")
    return {"pairs":rows,"maxima_by_m":by_m}


def independent_sweeps():
    checked = 0
    for m in range(1,9):
        for n in range(m+1,15):
            if math.gcd(m,n) != 1:
                continue
            for k in range(27):
                need(pair_mass(m,n,k) == pair_sweep(m,n,k), "CRT versus interval sweep")
                checked += 1
    need(checked == 1404, "independent sweep coverage")
    return checked


def K(s):
    k = 0
    while 3**k < 2**s:
        k += 1
    return k


def budget_checks():
    out = []
    for M in (1,4,19,84,485):
        eta = min(F(min(2**d-3**(K(d)-1),3**K(d)-2**d),2**d) for d in range(1,M+1))
        need(eta > 0, "positive exact closest-return separation")
        reciprocal = 2/eta
        Q = max(1080, (reciprocal.numerator+reciprocal.denominator-1)//reciprocal.denominator)
        h = 0
        while 3**h < 40*Q:
            h += 1
        for d in range(1,M+1):
            for r in (F(3**(K(d)-1),2**d), F(3**K(d),2**d)):
                need(F(1,Q) < abs(r-1), "both actual clock sectors avoid unit slope")
        need(F(8,27)+F(54,Q)+F(2*Q,3**h) <= F(107,270) < F(2,5),
             "complete logarithmic-weight budget")
        out.append({"M":M,"eta":str(eta),"Q":Q,"uniform_h":h})
    for r in (F(1,3),F(2,3),F(4,3),F(17,13),F(999,1000),F(1001,1000),F(3)):
        a = 2/abs(r-1)
        Q = max(1080,(a.numerator+a.denominator-1)//a.denominator)
        witness = None
        for q in range(1,Q+1):
            x = q*r
            p = (2*x.numerator+x.denominator)//(2*x.denominator)
            if abs(r-F(p,q)) <= F(1,q*Q):
                witness = (p,q)
                break
        need(witness is not None, "Dirichlet comparison witness")
        p,q = witness
        need(p>0 and p!=q and q<=Q, "comparison uses distinct positive slopes")
        need(q*abs(r-F(p,q)) <= F(1,Q), "whole-block coordinate error")
    return out


def xor_sweep(ns, offsets):
    """Offsets are integral multiples of 1/27; all endpoints are exact."""
    L = math.lcm(*ns)
    length = 27*L
    boundaries = {0,length}
    for n in ns:
        boundaries.update(range(0,length,L//n))
    bs, good, intervals = sorted(boundaries), 0, []
    for a,b in zip(bs,bs[1:]):
        value = 0
        for n,k in zip(ns,offsets):
            value ^= CODES[((a+b)*n//(2*L)+k)%27]
        if value == 0:
            good += b-a
            if intervals and intervals[-1][1] == a:
                intervals[-1][1] = b
            else:
                intervals.append([a,b])
    return F(good,length), [[str(F(a,length)),str(F(b,length))] for a,b in intervals]


def scope_and_transport():
    triple, intervals = xor_sweep((1,2,3),(0,13,13))
    four, intervals4 = xor_sweep((3,4,6,7),(0,0,0,0))
    need(triple == F(35,81) > F(2,5), "unrestricted affine triple counterexample")
    need(four == F(25,63) > F(8,27), "interior-frequency four-row counterexample")
    need(F(2,5)-four == F(1,315), "remaining four-row threshold margin")
    for m in (1,2,4,8,16,32):
        v = [3**K(s)*2**(m-s) for s in range(m+1)]
        rows = [[(2 if j==s+1 else 0)-(3**(K(s+1)-K(s)) if j==s else 0)
                 for j in range(m+1)] for s in range(m)]
        A = fmpz_mat(rows)
        need(math.gcd(*v) == 1, "primitive transport vector")
        need(A*fmpz_mat([[x] for x in v]) == fmpz_mat(m,1), "transport kernel identity")
        square = sum(x*x for x in v)
        need(int((A*A.transpose()).det()) == square, "transport maximal-minor identity")
        need((m+1)*4**m <= square <= 9*(m+1)*4**m, "critical transport cost")
    quinary = [digit_code(k,5) for k in range(125)]
    need(F(quinary.count(0),125) == F(27,125) != F(8,27), "changed quinary zero-word law")
    return {"triple_mass":str(triple),"triple_intervals":intervals,
            "four_row_mass":str(four),"four_row_intervals":intervals4,
            "quinary_zero_mass":"27/125"}


def affine_clock_first_tests():
    settings = [((1,2,4),F(8,27)),((4,5,6),F(181,810)),
                ((3,4,6),F(65,324)),((4,6,9),F(163,972)),
                ((8,12,18,9),F(11,72)),((16,24,12,18),F(161,972))]
    out = []
    for ns, expected in settings:
        grid = range(27) if len(ns)==3 else (0,6,9,12,13,14,18,21)
        best, offset = F(-1), None
        for v in itertools.product(grid,repeat=len(ns)-1):
            value, _ = xor_sweep(ns,(0,)+v)
            if value > best:
                best, offset = value, (0,)+v
        need(best == expected <= F(8,27), "specified affine-clock first-test grid")
        out.append({"frequencies":ns,"grid":list(grid),"maximum":str(best),"offset":offset})
    for j in range(3):
        args = (F(j,3)+F(4,5),2*F(j,3)+F(3,10))
        parity = sum((3*x).numerator//(3*x).denominator-3*(x.numerator//x.denominator)
                     for x in args) % 2
        need(parity == 0, "one-layer conditional bound fails on all three branches")
    return out


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    data = {"variance_numerators":residue_checks(),"finite_pairs":finite_pairs(),
            "independent_sweeps":independent_sweeps(),"rotation_budgets":budget_checks(),
            "scope_and_transport":scope_and_transport(),
            "affine_clock_first_tests":affine_clock_first_tests()}
    if args.outdir is not None:
        args.outdir.mkdir(parents=True,exist_ok=True)
        (args.outdir/"pair_occupancy.json").write_text(json.dumps(data,indent=2)+"\n")
    return CHECK.finish()


if __name__ == "__main__":
    sys.exit(main())
