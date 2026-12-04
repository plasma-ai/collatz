"""Signed reconstruction candidates; uniform mixed-word solvency is open."""

from fractions import Fraction as F

from source_clock_checks import need
from mixed_lattice import native_replay


def candidates(Y, M):
    # All principal Euclidean vectors plus the two nearest odd-denominator
    # semiconvergents at each end of each partial-quotient interval.
    r0, d0, r1, d1 = M, 0, Y % M, 1
    yield r1, d1
    while r1:
        q = r0 // r1
        js = {1, 2, q-1, q}
        for j in sorted(js):
            if not 1 <= j <= q:
                continue
            a, d = r0-j*r1, d0-j*d1
            if d < 0:
                a, d = -a, -d
            if d:
                need((Y*d-a)%M == 0, "Euclidean lattice vector")
                yield a, d
        r0, r1 = r1, r0-q*r1
        d0, d1 = d1, d0-q*d1


def certificate(Y, M, h, allow_even=False):
    # Deliberately predetermined cap. No adjustment to a failed word.
    height = 2*4**h
    best = F(0)
    witness = None
    integer_vectors = []
    count = 0
    for a, d in candidates(Y, M):
        if (d % 2 == 0 and not allow_even) or max(abs(a), d) > height:
            continue
        count += 1
        need(abs(a) < M, "small signed numerator")
        if a % d == 0 and a//d > 5 and (a//d-Y)%M == 0:
            integer_vectors.append({"a":a,"d":d,"integer":a//d})
            continue
        # d*Y-a > -M and is nonzero: positive integral dividend.
        need((d*Y-a)%M == 0 and d*Y-a > 0, "signed positive dividend")
        raw_lower = F(M+a,d)
        # Y is an even integer, so a half-open last unit is paid exactly.
        lower = F(2*((raw_lower.numerator+2*raw_lower.denominator-1)//
                     (2*raw_lower.denominator)))
        need(lower <= Y, "signed reconstruction lower bound")
        if lower > best:
            best, witness = lower, {"a":a,"d":d,"rho":str(F(a,d)),
                                    "raw_lower":str(raw_lower),"even_lower":str(lower)}
    return best,witness,integer_vectors,count
