"""First tests of full multi-block norms and minimal S-unit relations.

The finite subset search is deliberately restricted to at most three blocks.
Growing windows use the exact sufficient nondegeneracy certificate proved in
the resonant_sources page, not an exponential subset search or an asserted sampled minimum.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
import json
from .resonant_source import OWNER, load, mul, conj, add, scale, norm, power

checks = 0


def require(ok, label):
    global checks
    checks += 1
    if not ok:
        raise AssertionError(label)


def all_subset_sums(terms):
    sums = [(0, 0)] * (1 << len(terms))
    zeros = []
    for mask in range(1, 1 << len(terms)):
        bit = mask & -mask
        sums[mask] = add(sums[mask ^ bit], terms[bit.bit_length()-1])
        if sums[mask] == (0, 0):
            zeros.append(mask)
    return zeros


def form(source, blocks, start, k, weights):
    a, _ = source.window_data(blocks, start, start+k-1)
    f = (a, F(0))
    expanded = []
    B = F(0)
    for block, weight in zip(blocks[start:start+k], weights):
        L, E, r = block['L'], block['E'], block['r']
        low = F(2**(L+E), 3**L)
        b = low*(2**r-1)
        B += b
        f = add(f, scale(b, weight))
        expanded.append((low*2**r, -low, weight))
    D = lcm(f[0].denominator, f[1].denominator)
    A, V = int(D*f[0]), int(D*f[1])
    raw = [A*A-A*V+3*V*V, D*(2*A-V), D*D]
    c = reduce(gcd, raw)
    J = [x//c for x in raw]
    return a, B, D, A, V, J, c, expanded


def relation(C, D, A, V, expanded):
    alpha = (D*C+A, V)
    terms = [alpha, scale(-1, conj(alpha))]
    for positive, negative, weight in expanded:
        for coefficient in (positive, negative):
            terms.append(scale(-D*coefficient, weight))
            terms.append(scale(D*coefficient, conj(weight)))
    denominator = lcm(*(F(c).denominator for t in terms for c in t))
    terms = [tuple(int(denominator*c) for c in t) for t in terms]
    require(sum(t[0] for t in terms) == sum(t[1] for t in terms) == 0,
            "complete independent-phase relation")
    return terms


def compute():
    global checks
    checks = 0
    source = load("window_source", OWNER / "main.py")
    lam = (F(-2,3), F(1,3))
    starts = (27, 2**16-1, 2**32-1)
    cases = []
    for x0 in starts:
        C = x0+1
        blocks = source.orbit_blocks(x0, 160)
        for start in (0, 3, 6):
            for k in (1, 2, 3):
                if start+k > len(blocks):
                    continue
                choices = [
                    [power(lam, j+1) for j in range(k)],
                    [power(lam, 6*(j+1)) for j in range(k)],
                    [(F(0), F(1,5)) if j%2==0 else (F(-1,5),F(-1,5)) for j in range(k)],
                ]
                for weights in choices:
                    a,B,D,A,V,J,c,expanded = form(source, blocks, start, k, weights)
                    require(V != 0, "finite test uses genuine nonreal image")
                    require(all(norm(w) <= 1 for w in weights), "fixed complex weight bound")
                    for p in (2,3,5):
                        while c % p == 0:
                            c //= p
                    require(c == 1, "whole content has no omitted prime")
                    value = source.evaluate(J, C)
                    require(value > 0, "full original value")
                    if not C+a > 7*B:
                        continue
                    terms = relation(C,D,A,V,expanded)
                    zeros = all_subset_sums(terms)
                    require(not any(mask&1 and not mask&2 for mask in zeros),
                            "every zero subset containing alpha includes its conjugate")
                    minimal_size = min(mask.bit_count() for mask in zeros if mask&1)
                    cases.append(dict(C=C, start=start, blocks=k, terms=len(terms),
                                      minimal_size=minimal_size,
                                      gain=(source.vp(value)-log2(sum(map(abs,J))))/2))
    # The unrepaired direction: the complete common-phase relation really
    # has growing length. Its certificate uses distinct binary clocks and
    # the strict real source allowance, with all old head coefficients kept.
    x0 = 2**128-1
    C = x0+1
    blocks = source.orbit_blocks(x0, 300)
    growing = []
    for k in (1,2,3,4,6,8):
        a,B,D,A,V,J,c,expanded = form(source,blocks,0,k,[lam]*k)
        signed = [v for p,n,w in expanded for v in (p,n)]
        clocks = [source.vp(abs(v)) for v in signed]
        require(len(clocks) == len(set(clocks)), "all expanded binary clocks distinct")
        require(sum(map(abs,signed)) <= 3*B, "full signed expansion allowance")
        require(C+a > 6*B, "exact common-phase nondegeneracy certificate")
        value = source.evaluate(J,C)
        core = value
        for p in (2,3):
            while core%p == 0:
                core//=p
        growing.append(dict(blocks=k, irreducible_relation_length=4*k+2,
                            gain=(source.vp(value)-log2(sum(map(abs,J))))/2,
                            core_bits=core.bit_length(),
                            original_head=str(a)))
    return dict(checks=checks,bounded_cases=len(cases),
                          minimum_lengths=sorted(set(c['minimal_size'] for c in cases)),
                          growing_first_tests=growing)
