"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from math import gcd


from pathlib import Path


def require(ok, what):
    if not ok:
        raise RuntimeError(what)


def carry(w):
    s, c = 0, 0
    for e in w:
        c = 3 * c + 2 ** s
        s += e
    return c


def bounded_class(k, a, b, B):
    # B is certified on both sides, not imported as an unexplained cap.
    require((3*B+b)**k >= 2**a * B**k, 'lower side of minimum bound')
    require((3*(B+1)+b)**k < 2**a * (B+1)**k, 'upper side of minimum bound')
    roots = []
    for z in range(1, B+1, 2):
        x, total = z, 0
        for _ in range(k):
            x = 3*x+b
            v = 0
            while x % 2 == 0:
                x //= 2
                v += 1
            total += v
        if x == z and total == a:
            roots.append(z)
    return roots


def verify(record):
    b, k, a = record['b'], record['k'], record['a']
    w, xs = record['word'], record['phases']
    K, A = len(w), sum(w)
    require(len(set(xs)) == K, 'primitive period')
    require(min(xs) == xs[0] and xs[0] > 0, 'positive minimum')
    require(gcd(b, xs[0]) == 1, 'native forcing')
    for i in range(K):
        require(3*xs[i]+b == 2**w[i]*xs[(i+1)%K], 'literal row and seam')
        require(xs[i] % 2 == 1, 'exact valuation')
    D0, D = 2**a-3**k, 2**A-3**K
    E = D//D0
    require(D == E*D0 and D0 % b == 0 and gcd(E,b)==1, 'primitive factor hypotheses')
    C = carry(w)
    require(b*C == D*xs[0], 'carry identity')
    require(C % E == 0 and D//gcd(D,C)==b, 'full repetition-factor cancellation')
    roots = bounded_class(k,a,b,record['bound'])
    require(not roots, 'reduced class is empty')
    splices = []
    nonzero_tests = 0
    for i in range(K):
        for t in range(1,K):
            u = [w[(i+j)%K] for j in range(t)]
            Du = 2**sum(u)-3**t
            if Du <= 0 or set(u)=={2}:
                continue
            delta = xs[(i+t)%K]-xs[i]
            nonzero_tests += 1
            require((delta % Du == 0) == (b*carry(u) % Du == 0), 'splice equivalence')
            if delta % Du == 0:
                y = b*carry(u)//Du
                splices.append(dict(i=i,k=t,a=sum(u),root=y,word=u))
    return dict(b=b,K=K,A=A,k=k,a=a,root=xs[0],max=max(xs),D0=D0,E=E,
                forcing=b,normalized_min=f'{xs[0]}/{b}',bound=record['bound'],
                reduced_class_roots=roots,splice_tests=nonzero_tests,splices=splices)
