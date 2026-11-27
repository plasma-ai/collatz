"""Project source means onto the full native conductor lattice, then decode.

Only source phases, source counts and forcing are inputs. All candidate
returns are checked for the original primitive rank. No transient test or
prescribed target word is used. Arithmetic and harmonic centers are separate
first tests, not a theorem that either selects an ordinary descent.
"""

from fractions import Fraction as F
from math import gcd

from .trace import decode, divisors, numerator, phases, primitive, require


def floor_odd(x):
    z = x.numerator // x.denominator
    return z if z % 2 else z-1


def project_case(name, w, m, b):
    w = tuple(w)
    xs = phases(w, m, b)
    K, A, q = len(w), sum(w), xs[0].denominator
    source_rank = (primitive(w), max(map(abs, xs)))
    attempts, hits = 0, []
    for d in divisors(gcd(K, A)):
        k, a = K // d, A // d
        D = 2**a - m**k
        Q = gcd(q, abs(D))
        modulus = abs(b)*Q
        h = modulus // gcd(modulus, abs(D))
        # Full-count means use all original phases. Reduced means use one
        # orbit of the shift by k, with no equal-block-sum assumption.
        groups = [tuple(range(K))] if d == 1 else [tuple(root+t*k for t in range(d))
                                                 for root in range(k)]
        for group in groups:
            values = [xs[j] for j in group]
            for method, center in (("arithmetic", sum(values, F(0))/len(values)),
                                   ("harmonic", len(values)/sum((1/x for x in values), F(0)))):
                for correction in (-1, 0, 1):
                    lo = floor_odd(Q*(center+correction)/h)
                    for multiple in (lo, lo+2):
                        s = h * multiple
                        y = F(s, Q)
                        if y*xs[0] <= 0:
                            continue
                        C = F(D*s, b*Q)
                        require(C.denominator == 1 and C.numerator % 2,
                                "full native numerator lattice")
                        attempts += 1
                        v = decode(C, k, a, m)
                        if v is None:
                            continue
                        target = phases(v, m, b)
                        require(target[0] == y, "projection decoded value")
                        require(q % target[0].denominator == 0, "full conductor admission")
                        repeated = v*d
                        full_D = abs(2**A-m**K)
                        if q == 1:
                            require((b*numerator(repeated, m)) % full_D == 0,
                                    "ordinary full original determinant cancellation")
                        target_rank = (primitive(v), max(map(abs, target)))
                        hits.append(dict(d=d, k=k, a=a, Q=Q, h=h, group=group,
                                         method=method, center=str(center), correction=correction,
                                         value=str(y), word=v, values=list(map(str, target)),
                                         q_target=target[0].denominator,
                                         target_period=target_rank[0],
                                         target_max=str(target_rank[1]),
                                         lower_original_rank=target_rank < source_rank))
    return dict(name=name, word=w, m=m, b=b, q_source=q,
                original_period=source_rank[0], original_max=str(source_rank[1]),
                attempts=attempts, hits=hits)
