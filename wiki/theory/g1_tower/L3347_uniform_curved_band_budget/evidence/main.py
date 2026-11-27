"""Exact inequalities and discrete all-phase first tests for L3347.

Recompute the symbolic constants and a compressed curved clock through depth
65536, checking eight phases in each dyadic interval. --quick stops at 4096.
The source is represented by whole filler blocks, never by a huge parity array.
Finite positive margins concern homogeneous images only; no character norm
minimum or integer exclusion is inferred. Runtime is a few seconds.
"""
import bisect
from fractions import Fraction as Q
from math import ceil

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def main():
    args = evidence_parser(__doc__).parse_args()
    minimum = Q(59225, 6241)
    for k in range(1001):
        x = 1+Q(k, 1000)
        G = (3*x**3+18*x*x+4)/36
        H = (7*x*x-3*x**3-4)/50
        check(474*x**3-981*x*x+632 == (x-Q(109, 79))**2*(474*x+327)+minimum,
              "positive cubic decomposition")
        check(H < Q(2, 85)*G, "uniform continuous oscillation bound")
    v = Q(17, 100)
    m = Q(4, 5)*(Q(17, 100)+Q(2, 85)*Q(9, 5))
    V = (Q(32, 25)-Q(2, 85))*Q(9, 5)
    check(v-m == Q(1, 8500) and m/(v-m) == 1444, "dimension constants")
    check(V == Q(4806, 2125), "precision constant")
    check(3**200 < 2**317, "three-specific logarithm bound")
    check(7**100 < 2**281, "all-multiplicity homogeneous logarithm bound")
    check(V-Q(317, 200)-Q(17, 100)-Q(1, 2) == Q(113, 17000), "character margin constant")
    check(V-Q(17, 100) < Q(9, 4) and 5**4 > 2**9, "multiplier-five budget fails")

    # A block's source is (J+t,S+d+t), 0<=t<=r. Its deviation
    # is increasing in t, so the two endpoints give exact extrema.
    cap = 4096 if args.quick else 65536
    blocks, starts, cuts = [], [], []
    S = J = 0
    low = high = Q(0)
    lam = Q(7, 25)
    for d in range(3, cap+1):
        R = 1 << (d.bit_length()-1)
        r = d*d//(4*R)
        if d >= 32 and 8*d % R == 0:
            cuts.append(S)
        blocks.append((S+d, J, r, low, high))
        starts.append(S+d)
        first = J-lam*(S+d)
        last = J+r-lam*(S+d+r)
        low, high = min(low, first), max(high, last)
        check(3*d+1-4*r >= d+1, "formal H1 clearance")
        check(1+r <= Q(d+r, 2), "source half-density bound")
        S += d+r
        J += 1+r
    positive = 0
    for cut in cuts:
        n = ceil(Q(5*cut, 9))
        N = 9*n//5
        D = ceil(Q(17*n, 200))
        b = bisect.bisect_left(starts, N)-1
        first_s, first_j, r, lo, hi = blocks[b]
        used = min(r, N-1-first_s)
        last_s, last_j = first_s+used, first_j+used
        E = last_j+1
        lo = min(lo, first_j-lam*first_s)
        hi = max(hi, last_j-lam*last_s)
        delta = hi-lo
        gamma = min(Q(0), lo, E-lam*N)
        precision = ceil(Q(32, 25)*N+gamma)
        variables = 2*D*n+ceil(Q(n, 25))
        rows_upper = ceil((N-n-1)*(2*D+delta+2))
        if variables > rows_upper:
            exponent = ceil(Q(rows_upper, variables-rows_upper))
            norm_bits = variables.bit_length()+exponent*(E+1).bit_length()
            margin = precision-Q(181, 100)*n-2*D-norm_bits-5
            if margin > 0:
                positive += 1
        # These are diagnostics of the actual source, not a fitted asymptotic law.
        check(delta <= Q(2, 85)*N+20*(1 << ((N.bit_length()+1)//2)),
              "finite global source-oscillation error")
    check(positive > 0, "finite all-phase homogeneous budget has positive examples")
    print(f"Compressed source through depth {cap}; {positive} positive homogeneous budgets among {len(cuts)} phase tests.")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
