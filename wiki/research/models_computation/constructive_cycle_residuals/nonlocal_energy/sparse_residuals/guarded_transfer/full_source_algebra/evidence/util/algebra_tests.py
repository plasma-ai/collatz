"""Exact first tests for the full-rank replacement of the Kummer quotient."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import os

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def require(test, detail):
    if not test:
        raise AssertionError(detail)


def source(w, p=3, c=1):
    K, A = len(w), sum(w)
    D = (1 << A) - p**K
    ss = [0]
    for e in w:
        ss.append(ss[-1] + e)
    N = c * sum(p**(K-1-j) * (1 << ss[j]) for j in range(K))
    ns = []
    cur = N
    for e in w:
        ns.append(cur)
        nxt, rem = divmod(p*cur + c*D, 1 << e)
        require(rem == 0, (w, "numerator recurrence"))
        cur = nxt
    require(cur == N, (w, "closure"))
    return D, ns, ss


def mul(a, b, base):
    K = len(a)
    out = [0]*K
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            n = i+j
            out[n % K] += x*y*(base if n >= K else 1)
    return out


def det(mat):
    a = [row[:] for row in mat]
    n = len(a)
    prev = sign = 1
    for k in range(n-1):
        if a[k][k] == 0:
            ix = next((i for i in range(k+1, n) if a[i][k]), None)
            if ix is None:
                return 0
            a[k], a[ix] = a[ix], a[k]
            sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                value, rem = divmod(a[i][j]*a[k][k]-a[i][k]*a[k][j], prev)
                require(rem == 0, "Bareiss exact division")
                a[i][j] = value
        prev = a[k][k]
    return sign*a[-1][-1]


def norm(a, base):
    K = len(a)
    mat = [[0]*K for _ in range(K)]
    for i, x in enumerate(a):
        for j in range(K):
            mat[(i+j) % K][j] += x*(base if i+j >= K else 1)
    return det(mat)


def primitive(w):
    K = len(w)
    return all(w != w[d:]+w[:d] for d in range(1, K) if K % d == 0)


def canonical(w):
    return w == min(w[d:]+w[:d] for d in range(len(w)))


def words(K, A):
    for cuts in combinations(range(1, A), K-1):
        w = tuple(b-a for a, b in zip((0,)+cuts, cuts+(A,)))
        if primitive(w) and canonical(w):
            yield w


def check(w, p=3, c=1):
    K, A = len(w), sum(w)
    D, ns, ss = source(w, p, c)
    xs = [Q(n, D) for n in ns]
    F, beta = [0]*K, [Q(0)]*K
    G, gamma = [0]*K, [Q(0)]*K
    for j in range(K):
        n = (K-1-j)*A + K*ss[j]
        F[n % K] += 1 << (n//K)
        beta[n % K] += (1 << (n//K))*xs[j]
        G[K-1-j] = 1 << ss[j]
        gamma[K-1-j] = (1 << ss[j])*xs[j]
    generator = [0]*K
    generator[0] -= p
    generator[A % K] += 1 << (A//K)
    require(mul(generator, beta, 2) == [c*f for f in F], (w, "Kummer identity"))
    fullgen = [-p]+[0]*(K-1)
    fullgen[1 % K] += (1 << A) if K == 1 else 1
    require(mul(fullgen, gamma, 1 << A) == [c*f for f in G], (w, "full identity"))
    integral = all(x.denominator == 1 for x in xs)
    require(integral == all(x.denominator == 1 for x in gamma), "full integrality")
    d = gcd(K, A)
    expectednorm = (-1)**(K+d) * ((1 << (A//d))-p**(K//d))**d
    require(norm(generator, 2) == expectednorm, (w, "corrected norm"))
    require(norm(fullgen, 1 << A) == (-1)**(K+1)*D, (w, "full generator norm"))
    if d == 1:
        require(integral == all(x.denominator == 1 for x in beta), "coprime integrality")
    # All numerator rotations are unit multiples of N_0 modulo D.
    if abs(D) > 1:
        for j in range(K):
            lam = pow(p, j, abs(D))*pow(pow(2, ss[j], abs(D)), -1, abs(D)) % abs(D)
            require((ns[j]-lam*ns[0]) % D == 0, "modular propagation")
    return dict(word=list(w), p=p, c=c, K=K, A=A, D=D, gcd_K_A=d,
                rotations=[str(x) for x in xs], beta=[str(x) for x in beta],
                kummer_integral=all(x.denominator == 1 for x in beta),
                source_integral=integral, kummer_generator_norm=expectednorm)


def first_tests():
    print("pid", os.getpid(), flush=True)
    controls = [((1,2),3,-1),((1,1,1,2,1,1,4),3,-1),
                ((1,1,5),5,1),((1,3,3),5,1),((2,),3,1)]
    fixtures = [check(w,p,c) for w,p,c in controls]
    fixtures += [check(w) for w in [(1,2,2),(1,1,3),(1,3),(1,1,1,3),
                                   (1,1,1,1,2,2,1,4), (2,2,2)]]
    count = 0
    total_collapsed = 0
    collapsed = []
    for K in range(2,9):
        for A in range(K+1,2*K+2):
            if (1 << A) <= 3**K or gcd(K,A) == 1:
                continue
            for w in words(K,A):
                row = check(w)
                count += 1
                if row['kummer_integral'] and not row['source_integral']:
                    total_collapsed += 1
                    row['all_rotations_above_one'] = all(Q(x)>1 for x in row['rotations'])
                    if len(collapsed) < 20 or row['all_rotations_above_one']:
                        collapsed.append(row)
    record = dict(fixtures=fixtures, noncoprime_words=count,
                  false_integrality_count=total_collapsed,
                  retained_false_integrality=collapsed)
    (HERE/'algebra_tests.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(dict(noncoprime_words=count, false_integrality_count=total_collapsed,
                         examples=collapsed[:3], eligible_examples=[r for r in collapsed
                         if r['all_rotations_above_one']][:3]),indent=2),flush=True)


if __name__ == '__main__':
    first_tests()
