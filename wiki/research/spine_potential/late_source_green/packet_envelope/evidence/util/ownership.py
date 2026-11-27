"""Exact finite ownership and backward odd-horizon tests, in Q(sqrt(6)).

All sources below N are retained through their full forward closures, including
cycle tails. A separate carry certificate excludes every source at least N at
the declared endpoint window. No floating comparison decides an owner.
"""
from collections import deque
from fractions import Fraction as Q
from functools import lru_cache
import json
import math


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def sign(a, b):
    """Sign of integer a+b*sqrt(6)."""
    if a == 0:
        return (b > 0)-(b < 0)
    if b == 0 or (a > 0) == (b > 0):
        return (a > 0)-(a < 0)
    z = a*a-6*b*b
    if not (z != 0):
        raise AssertionError('z != 0')
    return ((a > 0)-(a < 0))*((z > 0)-(z < 0))


def cmp(p, q):
    if p is None:
        return -1 if q is not None else 0
    if q is None:
        return 1
    a = p[0]*q[2]-q[0]*p[2]
    b = p[1]*q[2]-q[1]*p[2]
    s = sign(a, b)
    if s:
        return s
    # The retained score includes owner, time and odd count.
    return ((q[3], q[4]) > (p[3], p[4]))-((q[3], q[4]) < (p[3], p[4]))


def best(p, q):
    return p if cmp(p, q) >= 0 else q


def forward(p, x):
    if p is None:
        return None
    r = 3 if x & 1 else 1
    return (p[0]*r, p[1]*r, p[2]*2, p[3], p[4]+1, p[5]+(x & 1))


def product(p, q):
    return (p[0]*q[0]+6*p[1]*q[1], p[0]*q[1]+p[1]*q[0])


@lru_cache(None)
def price_core(a):
    s = (Q(0), Q(0))
    c = (Q(1), Q(0))
    for _ in range(a+1):
        s = (s[0]+c[0], s[1]+c[1])
        c = product(c, (Q(0), Q(4, 9)))
    fourth = product(product(s, s), product(s, s))
    den = math.lcm(fourth[0].denominator, fourth[1].denominator)
    return (int(fourth[0]*den), int(fourth[1]*den), den)


def source(n):
    if (n+1) % 3 == 0:
        return None
    a = ((n+1) & -(n+1)).bit_length()-1
    p, q, d = price_core(a)
    return (p, q, d*(n+1)**5, n, 0, 0)


def diagnostic(p):
    if p is None:
        return None
    lnum = math.log2(p[0])
    if p[1]:
        lnum += math.log2(1+2**(math.log2(p[1])-lnum)*math.sqrt(6))
    return {"owner": p[3], "time": p[4], "odd": p[5],
            "log2_value": (lnum-math.log2(p[2]))/4}


def lower_original(y):
    return (1, 0, (y+1)**5, 10**100, 0, 0)


def run(Y, N, out, wide=False):
    # Universal fresh lower bound is 2^(-3/2)*(y+1)^(-5/4):
    # use source y if u(y)>0, otherwise even source 2y.
    if not (2 ** 12 * 13 ** 8 * (Y - 1) ** 2 * Y ** 10 < (N + 1) ** 9 * N ** 2):
        raise AssertionError('2 ** 12 * 13 ** 8 * (Y - 1) ** 2 * Y ** 10 < (N + 1) ** 9 * N ** 2')
    succ = {}
    for n in range(1, N):
        x = n
        pending = 0
        while x not in succ:
            pending += 1
            if not (pending < 10000 and x.bit_length() < 512):
                raise AssertionError((n, x, 'unclosed path'))
            z = step(x)
            succ[x] = z
            x = z
    print(json.dumps({"stage": "closure", "vertices": len(succ), "N": N, "Y": Y}), flush=True)
    indegree = dict.fromkeys(succ, 0)
    for z in succ.values():
        indegree[z] += 1
    mx = {x: source(x) if x < N else None for x in succ}
    queue = deque(x for x in succ if indegree[x] == 0)
    while queue:
        x = queue.popleft()
        z = succ[x]
        mx[z] = best(mx[z], forward(mx[x], x))
        indegree[z] -= 1
        if indegree[z] == 0:
            queue.append(z)
    cycles = []
    left = {x for x in succ if indegree[x]}
    while left:
        x = min(left)
        cyc = [x]
        z = succ[x]
        while z != x:
            cyc.append(z)
            z = succ[z]
        left.difference_update(cyc)
        if not (3 ** sum((z & 1 for z in cyc)) < 2 ** len(cyc)):
            raise AssertionError('3 ** sum((z & 1 for z in cyc)) < 2 ** len(cyc)')
        incoming = [(x, mx[x]) for x in cyc]
        for x, p in incoming:
            for _ in range(len(cyc)-1):
                p = forward(p, x)
                x = succ[x]
                mx[x] = best(mx[x], p)
        cycles.append(cyc)
    if not (cycles == [[1, 2]]):
        raise AssertionError('cycles == [[1, 2]]')
    for x in succ:
        if not (cmp(mx[succ[x]], forward(mx[x], x)) >= 0):
            raise AssertionError('cmp(mx[succ[x]], forward(mx[x], x)) >= 0')
    for y in range(1, Y):
        if not (cmp(mx[y], lower_original(y)) >= 0):
            raise AssertionError('cmp(mx[y], lower_original(y)) >= 0')
    # All t with this owner/time must have each preceding point owned too.
    witnesses = {}
    for y in range(1, Y):
        p = mx[y]
        witnesses.setdefault(p[3], []).append((p[4], y))
    for n, ts in witnesses.items():
        x = n
        limit = max(t for t, _ in ts)
        for t in range(limit+1):
            if not (mx[x][3:5] == (n, t)):
                raise AssertionError((n, t, x, mx[x][3:5]))
            x = succ[x]
    print(json.dumps({"stage": "exact_owners", "owners_in_window": len(witnesses), "cycles": cycles}), flush=True)
    # Odd-count layers. Each even closure is acyclic, in descending x order.
    descending_even = sorted((x for x in succ if x % 2 == 0), reverse=True)
    odd = [x for x in succ if x % 2]
    layer = {x: source(x) if x < N else None for x in succ}
    fresh = [None]*Y
    power = 1
    j = 0
    budgets = [0]*Y
    for y in range(1, Y):
        if wide:
            while 3**(5*(budgets[y]+1)) <= (y+1)**12:
                budgets[y] += 1
        else:
            while 3**(budgets[y]+1) <= y:
                budgets[y] += 1
    while j <= max(budgets):
        for x in descending_even:
            if layer[x] is not None:
                z = succ[x]
                layer[z] = best(layer[z], forward(layer[x], x))
        for y in range(1, Y):
            if j <= budgets[y]:
                fresh[y] = best(fresh[y], layer[y])
        nxt = dict.fromkeys(succ, None)
        for x in odd:
            if layer[x] is not None:
                z = succ[x]
                nxt[z] = best(nxt[z], forward(layer[x], x))
        layer = nxt
        print(json.dumps({"stage": "odd_layer", "odd": j}), flush=True)
        j += 1
        power *= 3
    rows = []
    for y in range(1, Y):
        p, q = mx[y], fresh[y]
        if not (cmp(p, q) >= 0):
            raise AssertionError('cmp(p, q) >= 0')
        if not (q[5] <= budgets[y]):
            raise AssertionError('q[5] <= budgets[y]')
        if p[3]*p[3] < y or y in (13, 20, 433) or wide:
            rows.append({"y": y, "maximum": diagnostic(p), "fresh": diagnostic(q),
                         "log2_ratio": diagnostic(p)["log2_value"]-diagnostic(q)["log2_value"],
                         "strict": sign(p[0]*q[2]-q[0]*p[2], p[1]*q[2]-q[1]*p[2]) > 0})
    endings = []
    for n in (7, 31, 703, 2047, 7527):
        if n not in succ:
            continue
        x, t, o, J = n, 0, 0, 0
        segment_certified = True
        tnext = max(1, x.bit_length()-1)
        while mx[x][3:5] == (n, t):
            p, q, d = mx[x][:3]
            tail_den = (N+1)**9*N**2
            segment_certified &= sign(tail_den*(p*p+6*q*q)-13**8*x*x*d*d,
                                      tail_den*2*p*q) > 0
            o += x & 1
            x = succ[x]
            t += 1
            if t == tnext:
                J += 1
                tnext = t+max(1, x.bit_length()-1)
        cert = 13**8*x*x*(x+1)**10 < (N+1)**9*N**2
        endings.append({"owner": n, "end": x, "time": t, "odd": o, "renewals": J,
                        "new": diagnostic(mx[x]), "endpoint_certified": cert,
                        "entire_segment_certified": segment_certified,
                        "endpoint_mod9": x % 9, "endpoint_v3_plus1": valuation(x+1, 3),
                        "ratio_to_old": diagnostic(mx[x])["log2_value"]-diagnostic(path(n,t))["log2_value"]})
    defects = []
    for x in range(1, Y):
        if step(x) < Y:
            p, q = forward(fresh[x], x), fresh[step(x)]
            if sign(p[0]*q[2]-q[0]*p[2], p[1]*q[2]-q[1]*p[2]) > 0:
                defects.append({"x": x, "y": step(x),
                                "ratio_log2": diagnostic(p)["log2_value"]-diagnostic(q)["log2_value"],
                                "source": diagnostic(fresh[x]), "target": diagnostic(q)})
    result = {"Y": Y, "N": N, "wide": wide, "vertices": len(succ), "cycles": cycles,
              "comparisons": "exact in Q(sqrt(6)); logarithms diagnostic only",
              "rows": rows, "endings": endings, "defects": defects}
    if wide:
        # A complete original source band, with every queried endpoint inside
        # the globally certified comparator window. No resampling of states.
        counts = []
        for j in range(3, 9):
            survivors = []
            for n in range(16, 32):
                x, t = n, 0
                for _ in range(j):
                    length = max(1, x.bit_length()-1)
                    for _ in range(length):
                        x = step(x)
                    t += length
                if not (x < Y):
                    raise AssertionError('survivor endpoint outside certified window')
                if mx[x][3:5] == (n, t):
                    survivors.append(n)
            counts.append(dict(renewals=j, sources=survivors))
        result['band_16_32_survivors'] = counts
    out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"stage": "done", "small_owner_points": len(rows),
                      "strict_failures": sum(r["strict"] for r in rows),
                      "top_ratios": sorted(rows, key=lambda r: r["log2_ratio"], reverse=True)[:8],
                      "endings": endings, "defect_count": len(defects),
                      "top_defects": sorted(defects,key=lambda d: d["ratio_log2"],reverse=True)[:5]}), flush=True)


def valuation(x, p):
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r


def path(n, t):
    p, x = source(n), n
    for _ in range(t):
        p = forward(p, x)
        x = step(x)
    return p
