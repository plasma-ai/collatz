"""Exact first tests of the full earlier-clock all-odd atom obstruction.

The all-parameter argument is in the L11972 author proof. Enumerate the guarded native-minus ancestors of
1, lift them to actual positive predecessors, and independently compare with
the guarded native-plus backward tree. No future is inferred from this test.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path

def check(p, message):
    if not p:
        raise ArithmeticError(message)

def plus_preimages(tree):
    out = {}
    for y, o in tree.items():
        out[2*y] = o
        if y % 3 == 2:
            out[(2*y-1)//3] = o+1
    return out

def minus_preimages(tree):
    out = {}
    for n, o in tree.items():
        out[2*n] = o
        if n % 3 == 1:
            out[(2*n+1)//3] = o+1
    return out

minus = [{1: 0}]
for c in range(33):
    minus.append(minus_preimages(minus[-1]))
for c, tree in enumerate(minus):
    defects=Counter(c-o for o in tree.values())
    check(defects.get(0,0)<=1 and defects.get(1,0)<=1 and defects.get(2,0)<=2,
          'small-deficit multiplicities')
    for n, o in tree.items():
        check(1 <= n <= 2**(c-o), 'minus ancestor size bound')

rows = []
for K in [0, 1, 2, 4, 8, 9, 12, 16, 20, 24, 28, 32]:
    for H in sorted({1, max(1, K), K+1}):
        y = 3**H * 2**(K+1-H) - 1
        actual = {y: 0}
        best = F(0)
        best_label = None
        all_clocks = {}
        for c in range(H):
            h = H-c
            A = 3**h * 2**(K+1-h)
            lifted = {A*3**(c-o)-n: o for n, o in minus[c].items()}
            check(actual == lifted, 'guarded lift completeness')
            groups = {}
            for x, o in actual.items():
                d = c-o
                J = x.bit_length()-1
                check(J >= K+d+1, 'birth-band lower bound')
                check(c <= J, 'reference clock is still free')
                groups.setdefault(J, Counter())[d] += 1
            for J, ds in groups.items():
                check(len(ds) == 1, 'a band meets only one deficit level')
                d, count = next(iter(ds.items()))
                check(count <= 2**d, 'minus ancestor multiplicity')
                # Ratio^4: P^c beta_J(y) / [2^-K (3/2)^(H/4)].
                ratio4 = F(count**4 * 2**(4*K+H), 2**(4*J+c) * 3**(H-c+d))
                check(ratio4 <= F(1,24), 'sharp all-cone atom capacity')
                if ratio4 > best:
                    best, best_label = ratio4, [J,c,d,count]
                scale=1<<100
                rt=isqrt(isqrt(ratio4.numerator*scale**4//ratio4.denominator))
                all_clocks[J]=all_clocks.get(J,F(0))+F(rt+1,scale)
            actual = plus_preimages(actual)
        check(best == F(1,24), 'sharp capacity is attained')
        check(best_label == [K+1,H-1,0,1], 'sharp comparator')
        for J,upper in all_clocks.items():
            if J!=K+1:
                check(upper**4<F(1,24),'all earlier clock masses, unaveraged')
        rows.append({'K': K, 'H': H, 'capacity_fourth_power': str(best),
                     'attaining_J_c_d_count': best_label,
                     'stopped_comparator_capacity_fourth_power': '1/24'})

# Rational coarse price bound valid for Gamma_J=400 theta^J, theta>=1:
# kappa<39/40 => F_c<40, b=(3/2)^1/4>1, so atom price >720>Gamma_K
# after dividing by theta^K. Prefix is additional and nonnegative.
check(2*(400-40) > 400, 'Green price obstruction')
result = {'rows': rows, 'native_minus_ancestors_at_34': len(minus[-1]),
          'scope': 'finite checks; the all-K,H proof is separate'}
print(json.dumps(result))
