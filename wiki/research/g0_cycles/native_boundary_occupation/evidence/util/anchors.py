"""Independent re-derivation: rows x in (304641, 2^K] have at most one terminal
input anchor (core(x+a) in S).  Reduction: two anchors give x+a=g*s*2^e*3^f,
x+b=g*t*2^u*3^v with g=2^min*3^min dividing |a-b|<=135, min(e,u)=min(f,v)=0.
Same-side remaining exponents force both sides <=137*135+135; otherwise the
pair is g*s*2^e vs g*t*3^f with 0<|s2^e-t3^f|<=135/g, adjacent in the merge
of the two increasing sequences once both exceed 135.  Small values are
checked directly."""

import sys, time
from nb import P, core

TC = {core(z + b) for z in (1, 2) for b in P}
S = sorted({d for c in TC for d in range(1, c + 1) if c % d == 0})
DIFF = {abs(a - b) for a in P for b in P if a != b}
SM = sorted({2**i * 3**j for i in range(8) for j in range(5) if 2**i * 3**j <= 135})


def direct(lo, hi):
    out = set()
    for x in range(lo, hi + 1):
        A = [a for a in P if core(x + a) in S]
        if len(A) > 1:
            out.add(x)
    return out


def merged(K):
    top = 2**K + 136
    out = set()
    comps = 0
    for s in S:
        for t in S:
            u, v = (s, t)
            while min(u, v) <= top:
                comps += 1
                d = abs(u - v)
                if 0 < d <= 135:
                    for g in SM:
                        if g * d > 135:
                            break
                        U, V = (g * u, g * v)
                        for a in P:
                            x = U - a
                            if 0 < x <= 2**K and V - x in P and (V - x != a):
                                if not (core(x + a) in S and core(V) in S):
                                    raise ArithmeticError(
                                        'Failed exact obligation: core(x + a) in S and core(V) in S'
                                    )
                                out.add(x)
                if u <= v:
                    u *= 2
                else:
                    v *= 3
    return (out, comps)


if __name__ == '__main__':
    K = int(sys.argv[1])
    t0 = time.time()
    small = 135 * 137 + 135
    m16, _ = merged(16)
    d16 = direct(small + 1, 2**16)
    if not {x for x in m16 if x > small} == d16:
        raise ArithmeticError((sorted(d16 - m16)[:5], sorted(m16 - d16)[:5]))
    dlow = direct(1, small)
    m, comps = merged(K)
    allamb = sorted(dlow | m)
    print(
        'K',
        K,
        'comparisons',
        comps,
        'largest ambiguous row',
        max(allamb),
        'count',
        len(allamb),
        'time %.1fs' % (time.time() - t0),
    )

    if K == 60015 and (max(allamb), len(allamb), comps) != (181439, 1313, 14093928):
        raise ArithmeticError('All-scale anchor certificate changed')
