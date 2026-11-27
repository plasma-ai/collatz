"""Exact first tests for rotation interval repair; no external dependencies."""
from math import gcd
import json
from pathlib import Path


def carry(word, m=3):
    c, p = 0, 1
    for e in word:
        c = m*c+p
        p <<= e
    return c


def egcd(a, b):
    if b == 0:
        return 1, 0
    x, y = egcd(b, a % b)
    return y, x-(a//b)*y


def need(p, msg):
    if not p:
        raise ValueError(msg)


def triple():
    blocks = ((1, 2), (2, 1), (2, 3))
    tested, resultant_tests, counter = 0, 0, None
    for m in (3, 5):
        cs = [carry(w, m) for w in blocks]
        ds = [2**sum(w)-m**len(w) for w in blocks]
        deltas = [cs[j]*ds[i]-cs[i]*ds[j]
                  for i,j in ((0,1),(0,2),(1,2))]
        delta_product = 1
        for d in deltas:
            delta_product *= d
        for s in range(2, 22):
            for p in range(1, 22):
                if gcd(s,p) != 1:
                    continue
                n = s+p
                x,y = egcd(p,s)
                for cut in range(1,s):
                    sig = [0 if (j*p)%n < cut else
                           1 if (j*p)%n < s else 2 for j in range(n)]
                    w = tuple(e for b in sig for e in blocks[b])
                    k,a = len(w),sum(w)
                    d = 2**a-m**k
                    modulus = abs(d)
                    if modulus <= 1:
                        continue
                    mu0 = 8*pow(m,-2,modulus)%modulus
                    mu2 = 32*pow(m,-2,modulus)%modulus
                    theta = pow(mu0,x,modulus)*pow(mu2,-y,modulus)%modulus
                    need(pow(theta,p,modulus)==mu0, 'lower interval unit')
                    need(pow(theta,-s,modulus)==mu2, 'upper interval unit')
                    delta02 = cs[2]*ds[0]-cs[0]*ds[2]
                    numerator = (delta02+(cs[0]-cs[1])*
                                 (32*pow(theta,cut,modulus)-m*m))%modulus
                    lhs = (theta-1)*carry(w,m)%modulus
                    unit = pow(m,k-2,modulus)*pow(32,-1,modulus)%modulus
                    need(lhs==unit*numerator%modulus, 'three-interval transfer')
                    g = gcd(modulus,carry(w,m))
                    need(numerator%g==0, 'full common divisor retained')
                    if m==3:
                        # E=-8*(13+8*theta**cut). Eliminate theta**cut,
                        # then theta**(s-cut), using theta**p=8/9.
                        r0=9**cut*(-13)**p-8**(p+cut)
                        r1=9**(s-cut)*(-9)**p-52**p*8**(s-cut)
                        need(r0 != 0 and r1 != 0, 'nonzero eliminants')
                        need(r0%g==0 and r1%g==0, 'full divisor in both eliminants')
                        need(min(abs(r0),abs(r1)) <= 2*3**s*26**p,
                             'uniform complementary-interval eliminant bound')
                        resultant_tests += 1
                    tested += 1
                    if counter is None and delta_product%g:
                        counter = dict(m=m,s=s,p=p,cut=cut,word=w,
                                       D=d,C=carry(w,m),gcd=g,
                                       pair_deltas=deltas,
                                       theta=theta,numerator=numerator)
                        forcing=abs(d)//g
                        value=carry(w,m)//g
                        initial=value
                        orbit=[]
                        for exponent in w:
                            orbit.append(value)
                            z=m*value+forcing
                            need(z%2**exponent==0 and (z//2**exponent)%2==1,
                                 'counterexample literal native edge')
                            value=z//2**exponent
                        need(value==initial,'counterexample closes')
                        counter.update(forcing=forcing,orbit=orbit)
    k=1636
    need(3**k>16*(2*k)**56, 'exact three-interval exclusion base')
    need(3*(k+1-56)>k+1, 'three-interval monotone ratio')
    return dict(tested=tested,resultant_tests=resultant_tests,
                exact_exclusion_base_K=k,
                naive_pair_product_counterexample=counter)


def natural_wrapper():
    # Source U rotated after its prefix has loops P followed by Z.
    counts = ((6,11),(12,21),(16,25))
    differences = []
    for i,j in ((0,1),(0,2),(1,2)):
        k = counts[j][0]-counts[i][0]
        a = counts[j][1]-counts[i][1]
        differences.append(2**a-3**k)
    n0,n1 = 35,197
    t = 6+12*n0+16*n1
    r = 11+21*n0+25*n1
    h = 2**r-3**t
    need(h>max(abs(v) for v in differences), 'large wrapper mismatch')
    hard_counts=((6,11),(15,24),(16,25))
    hard_diffs=[2**(hard_counts[j][1]-hard_counts[i][1])-
                3**(hard_counts[j][0]-hard_counts[i][0])
                for i,j in ((0,1),(0,2),(1,2))]
    hard_h=2**24727-3**15601
    need(hard_h>max(abs(v) for v in hard_diffs),'large hard-instance mismatch')
    return dict(counts=counts,cross_differences=differences,
                half_counts=(t,r),H_bits=h.bit_length(),
                pairwise_distinct_units=all(v%h for v in differences),
                hard_instance=dict(counts=hard_counts,
                    cross_differences=hard_diffs,half_counts=(15601,24727),
                    H_bits=hard_h.bit_length()))


def run():
    result = dict(three_interval=triple(),wrapper=natural_wrapper())
    return result
