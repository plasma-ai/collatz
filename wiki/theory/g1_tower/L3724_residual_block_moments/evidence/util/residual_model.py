"""Exact affine-root and actual-character polynomials with complete support."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from tools import Checker

checker=Checker(quiet=True)
ONE=(F(1),())

def require(condition,description):
    if not checker.check(str(description),bool(condition)):
        raise ValueError(description)

def orbit(n,a,c,N,stop_repeat=False):
    require(n>0 and a>=3 and a%2==1 and c in [-1,1] and N>0,'positive orbit inputs')
    out=[];seen=set()
    for _ in range(N):
        if stop_repeat and n in seen:break
        seen.add(n);out.append(n)
        n=(a*n+c)//2 if n%2 else n//2
    return out

def zval(x,a,c):
    return (a-2)*x+(c if x%2 else 0)

def add(out, key, c):
    out[key] += c
    if out[key] == 0:
        del out[key]

def blocks(word):
    out = []
    for t, bit in enumerate(word):
        if not out or out[-1][0] != bit:
            out.append([bit, t, 1])
        else:
            out[-1][2] += 1
    return out

def universal_formula(word):
    """Condition on independent block-root phases, then integrate X,Y."""
    bs = blocks(word)
    total = 36 * len(bs)
    for i, (p, _, d) in enumerate(bs):
        for q, _, e in bs[i + 1:]:
            if p == q:
                cross = 24 + 12 * (d == e)
            else:
                cross = (4 + 2 * (d == 1)) * (4 + 2 * (e == 1))
            total += 4 * cross
    return total

def formal_skeleton(word, a=3, c=1):
    Q = [(0, F(1), 1), (1, F(a, 2), -1), (1, F(1, 2), -1), (2, F(a, 4), 1)]
    W = defaultdict(int)
    A, C = (1, 0)
    roots = []
    for t, bit in enumerate(word):
        al = F((a - 2) * A, 1 << t)
        be = F((a - 2) * C, 1 << t) + c * bit
        roots.append(-be / al)
        for dt, q, cq in Q:
            add(W, (t + dt, (q * al, q * be)), cq)
        if bit:
            A, C = (a * A, a * C + c * (1 << t))
    bs = blocks(word)
    require(all((len(set(roots[t:t + d])) == 1 for _, t, d in bs)), 'exact retained identity')
    require(len(set(roots)) == len(bs), 'exact retained identity')
    counts = Counter((-be / al for _, (al, be) in W))
    require(set(counts.values()) == {4}, 'exact retained identity')
    require(set(W.values()) <= {-1, 1}, 'exact retained identity')
    require(len(W) == 4 * len(bs), 'exact retained identity')
    return dict(W)

def mulg(x, y):
    d = dict(x[1])
    for root, exponent in y[1]:
        d[root] = d.get(root, 0) + exponent
        if not d[root]:
            del d[root]
    return (x[0] * y[0], tuple(sorted(d.items())))

def invg(x):
    return (1 / x[0], tuple(((r, -e) for r, e in x[1])))

def formal_pair(word, a=3, c=1):
    raw = formal_skeleton(word, a, c)
    W = {(t, (al, ((-be / al, 1),))): v for (t, (al, be)), v in raw.items()}
    Q = {(0, ONE): 1, (1, (F(a, 2), ())): -1, (1, (F(1, 2), ())): -1, (2, (F(a, 4), ())): 1}
    return (Q, W)

def evaluate(P, n):
    out = defaultdict(int)
    for (t, (unit, roots)), c in P.items():
        value = unit
        for root, exponent in roots:
            require(n - root > 0, 'exact retained identity')
            value *= (n - root) ** exponent
        add(out, (t, (value, ())), c)
    return dict(out)

def multiply(P, Q):
    out = defaultdict(int)
    for (t, r), c in P.items():
        for (u, q), d in Q.items():
            add(out, (t + u, mulg(r, q)), c * d)
    return dict(out)

def dot(P, Q):
    if len(P) > len(Q):
        P, Q = (Q, P)
    return sum((c * Q.get(k, 0) for k, c in P.items()))

def gradient(pair):
    C = defaultdict(int)
    for P in pair:
        for (t, r), c in P.items():
            for (u, q), d in P.items():
                if t > u:
                    add(C, (t - u, mulg(r, invg(q))), c * d)
    return dict(C)

def scalar_fit(pair, C):
    e = sum((dot(P, P) for P in pair))
    PC = [multiply(P, C) for P in pair]
    b = sum((dot(P, R) for P, R in zip(pair, PC)))
    d = sum((dot(R, R) for R in PC))
    lam = F(b, d) if d else F(0)
    costs = [F(dot(P, P)) - 2 * lam * dot(P, R) + lam * lam * dot(R, R) for P, R in zip(pair, PC)]
    require(sum(costs) == e - lam * b, 'exact retained identity')
    require(all((t > 0 for t, _ in C)), 'exact retained identity')
    return dict(e=e, gradient_terms=len(C), gradient_norm=dot(C, C), b=b, d=d, lam=str(lam), energy=str(sum(costs)), energy_float=float(sum(costs)), norm_h=str(costs[0]), norm_product=str(costs[1]), max_product_time=max((max((t for t, _ in R)) for R in PC)) if d else 0)

def direct_pair(xs,a=3,c=1):
    Q={(0,ONE):1,(1,(F(a,2),())):-1,(1,(F(1,2),())):-1,(2,(F(a,4),())):1}
    graph={(t,(F(zval(x,a,c)),())):1 for t,x in enumerate(xs)}
    require(all(zval(x,a,c)>0 for x in xs),'positive marking')
    return Q,multiply(Q,graph)

def quadratic_square(W):
    out=defaultdict(int)
    for (t,(a,b)),v in W.items():
        for (u,(c,d)),w in W.items():
            add(out,(t+u,(a*c,a*d+b*c,b*d)),v*w)
    return dict(out)
