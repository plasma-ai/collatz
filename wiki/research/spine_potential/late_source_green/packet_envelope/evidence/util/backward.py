"""Exact maximization over all predecessors with a bounded odd count.

An analytic branch bound covers every unbounded even waiting tail. Values to
the fourth power lie in Q(sqrt(6)); every pruning comparison is exact.
"""
from ownership import source, path, step, best, diagnostic, sign
import json


def value(n, t, o):
    p = source(n)
    if p is None:
        return None
    k = 3**o
    return (p[0]*k, p[1]*k, p[2]*2**t, n, t, o)


def solve(y, limit, max_nodes=None):
    # The source y or its even predecessor 2y supplies an initial lower bound.
    incumbent = best(value(y, 0, 0), value(2*y, 1, 0))
    x, t = y, 0
    while t < limit and x % 3 == 2:
        x = (2*x-1)//3
        t += 1
        incumbent = best(incumbent, value(x, t, t))
        incumbent = best(incumbent, value(2*x, t+1, t))
    nodes = 0
    prunes = 0
    def visit(x, t, o):
        nonlocal incumbent, nodes, prunes
        while True:
            nodes += 1
            if max_nodes is not None and nodes > max_nodes:
                raise RuntimeError((y,limit,'node budget exceeded',nodes))
            # Any descendant uses <=r additional odd steps, arbitrary evens.
            # U^8=13^8*lambda_so_far^2*(3/2)^(11r)/(x+1)^9.
            r = limit-o
            aa = 13**8*3**(2*o+11*r)
            bb = 2**(2*t+11*r)*(x+1)**9
            p, q, d = incumbent[:3]
            if sign(aa*d*d-bb*(p*p+6*q*q), -bb*2*p*q) <= 0:
                prunes += 1
                return
            incumbent = best(incumbent, value(x, t, o))
            if r and x % 3 == 2:
                visit((2*x-1)//3, t+1, o+1)
            x *= 2
            t += 1
    visit(y, 0, 0)
    x = incumbent[3]
    o = 0
    for _ in range(incumbent[4]):
        o += x & 1
        x = step(x)
    if not (x == y and o == incumbent[5] and (o <= limit)):
        raise AssertionError('x == y and o == incumbent[5] and (o <= limit)')
    return incumbent, nodes, prunes


def run(js, out):
    rows = []
    for j in js:
        y = 3**j-1
        f, nodes, prunes = solve(y, j-1)
        old = path(2**j-1, j)
        r = {"J": j, "y": y, "limit": j-1,
             "fresh": diagnostic(f), "old_all_odd": diagnostic(old),
             "old_over_fresh_log2": diagnostic(old)["log2_value"]-diagnostic(f)["log2_value"],
             "nodes": nodes, "prunes": prunes}
        rows.append(r)
        print(json.dumps(r), flush=True)
    out.write_text(json.dumps(rows, indent=2)+"\n")
