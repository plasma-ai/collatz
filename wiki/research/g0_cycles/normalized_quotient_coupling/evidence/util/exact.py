"""Exact source reconstruction and complete residue-class covers.

All checks raise explicitly, including under Python optimization. The mathematical
covering arguments and the finite domains are stated on the evidence index.
"""
import itertools
import math
from fractions import Fraction as F

def source(w):
    K, A = (len(w), sum(w))
    D = (1 << A) - 3 ** K
    r = 0
    S = 0
    for e in w:
        r = 3 * r + (1 << S)
        S += e
    G = math.gcd(r, D)
    c = D // G
    x = r // G
    xs = []
    for e in w:
        xs.append(x)
        y = 3 * x + c
        if not (y % (1 << e) == 0 and (y >> e) % 2 == 1):
            raise ValueError('literal exponent')
        x = y >> e
    if not x == xs[0]:
        raise ValueError('closure')
    return dict(K=K, A=A, D=D, G=G, c=c, xs=xs)

def v2(n):
    n = abs(n)
    if n == 0:
        raise ValueError('v2 requires a nonzero integer')
    return (n & -n).bit_length() - 1

def v3(n):
    n = abs(n)
    if n == 0:
        raise ValueError('v3 requires a nonzero integer')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k

def strip(n):
    n = abs(n)
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n

def quotients(w, src):
    """Cuts before ones; t_j = twos following cut j; u_j=(x_j-c)/(2*3^t_(j-1))."""
    c, xs = (src['c'], src['xs'])
    K = len(w)
    cuts = [i for i in range(K) if w[i] == 1]
    q = len(cuts)
    ts = []
    for j in range(q):
        a, b = (cuts[j], cuts[(j + 1) % q])
        n = (b - a - 1) % K if q > 1 else K - 1
        if not all((w[(a + 1 + k) % K] == 2 for k in range(n))):
            raise ValueError('Exact evidence obligation failed')
        ts.append(n)
    us = []
    for j in range(q):
        tp = ts[j - 1]
        num = xs[cuts[j]] - c
        if not (num > 0 and num % (2 * 3 ** tp) == 0):
            raise ValueError('paid quotient')
        u = num // (2 * 3 ** tp)
        if not (u % 2 == 1 and (u + c) % 3 == 0):
            raise ValueError('Exact evidence obligation failed')
        us.append(u)
    for j in range(q):
        if not (1 << 2 * ts[j] + 1) * us[(j + 1) % q] == 3 ** (ts[j - 1] + 1) * us[j] + c:
            raise ValueError('Exact evidence obligation failed')
    return (cuts, ts, us)

def pair_min(vals, want_all_below=None):
    idx = sorted(range(len(vals)), key=vals.__getitem__)
    zeros = []
    uniq = []
    for k in idx:
        if uniq and vals[uniq[-1]] == vals[k]:
            zeros.append((uniq[-1], k))
        else:
            uniq.append(k)
    cand = set()
    b = 0
    groups3 = [uniq]
    while groups3:
        M3 = 3 ** b
        nxt3 = []
        for g in groups3:
            a = 0
            groups2 = [g]
            while groups2:
                M2 = 1 << a
                nxt2 = []
                for h in groups2:
                    for p, r in zip(h, h[1:]):
                        cand.add((p, r))
                    sub = {}
                    for k in h:
                        sub.setdefault(vals[k] >> a & 1, []).append(k)
                    nxt2.extend((s for s in sub.values() if len(s) > 1))
                groups2 = nxt2
                a += 1
            sub = {}
            for k in g:
                sub.setdefault(vals[k] // M3 % 3, []).append(k)
            nxt3.extend((s for s in sub.values() if len(s) > 1))
        groups3 = nxt3
        b += 1
    best = None
    for p, r in cand:
        d = strip(vals[r] - vals[p])
        if best is None or d < best[0]:
            best = (d, p, r)
    return (best, zeros, len(cand))

def small_pairs(us, bound):
    """All pairs with strip(abs(diff)) < bound, by exact valuation nodes.

    At a pair's unique valuations a,b, it belongs to one sorted residue
    class modulo 2^a 3^b and raw gap < bound * 2^a 3^b. All pairs in this
    window are examined; other valuation levels may add duplicates only.
    """
    idx = sorted(range(len(us)), key=us.__getitem__)
    if not len(set(us)) == len(us):
        raise ValueError('Exact evidence obligation failed')
    found = {}
    groups3 = [idx]
    mb = 1
    while groups3:
        nxt3 = []
        for g in groups3:
            groups2 = [g]
            ma = 1
            while groups2:
                nxt2 = []
                for h in groups2:
                    for pos, i in enumerate(h):
                        for j in h[pos + 1:]:
                            diff = us[j] - us[i]
                            if diff >= bound * ma * mb:
                                break
                            if diff // ma % 2 and diff // mb % 3:
                                if not diff % (ma * mb) == 0:
                                    raise ValueError('Exact evidence obligation failed')
                                d = diff // (ma * mb)
                                found[min(i, j), max(i, j)] = d
                    sub = {}
                    for i in h:
                        sub.setdefault(us[i] // ma % 2, []).append(i)
                    nxt2.extend((v for v in sub.values() if len(v) > 1))
                groups2 = nxt2
                ma *= 2
            sub = {}
            for i in g:
                sub.setdefault(us[i] // mb % 3, []).append(i)
            nxt3.extend((v for v in sub.values() if len(v) > 1))
        groups3 = nxt3
        mb *= 3
    return found

def cross_min(rows):
    """Rows (integer value, color 0/1, label). Exact nonzero cross minimum.

    At a minimizer's residue class no intervening distinct value can
    exist: its color matches one endpoint and gives a shorter cross pair.
    Duplicate values retain both colors and supply the same argument.
    """
    byval = {}
    for v, color, label in rows:
        byval.setdefault(v, {})[color] = label
    vals = sorted(byval)
    cand = set()
    groups3 = [vals]
    mb = 1
    while groups3:
        nxt3 = []
        for g in groups3:
            groups2 = [g]
            ma = 1
            while groups2:
                nxt2 = []
                for h in groups2:
                    for x, y in zip(h, h[1:]):
                        if any((color in byval[x] and 1 - color in byval[y] for color in (0, 1))):
                            cand.add((x, y))
                    sub = {}
                    for v in h:
                        sub.setdefault(v // ma % 2, []).append(v)
                    nxt2.extend((a for a in sub.values() if len(a) > 1))
                groups2 = nxt2
                ma *= 2
            sub = {}
            for v in g:
                sub.setdefault(v // mb % 3, []).append(v)
            nxt3.extend((a for a in sub.values() if len(a) > 1))
        groups3 = nxt3
        mb *= 3
    best = min(((strip(y - x), x, y) for x, y in cand))
    d, x, y = best
    for color in (0, 1):
        if color in byval[x] and 1 - color in byval[y]:
            return (d, [byval[x][color], byval[y][1 - color]], [color, 1 - color])

def graph_cycles(graph):
    done = set()
    cycles = []
    for start in graph:
        if start in done:
            continue
        path = []
        where = {}
        x = start
        while x in graph and x not in done and (x not in where):
            where[x] = len(path)
            path.append(x)
            x = graph[x]
        if x in where:
            cycles.append(path[where[x]:])
        done.update(path)
    return cycles

def packet_graph(word, max_size=4):
    ss = source(word)
    xs, c = (ss['xs'], ss['c'])
    K = len(xs)
    groups = {e: [i for i in range(K) if word[i] == e] for e in (1, 2)}
    packets = {}
    counts = []
    for r in range(2, max_size + 1):
        checked = 0
        integral = 0
        literal = 0
        local = {}
        for e, ids in groups.items():
            for ii in itertools.combinations(ids, r):
                checked += 1
                num = sum((xs[i] for i in ii))
                if num % r:
                    continue
                y = num // r
                if y % 2 == 0:
                    continue
                integral += 1
                if v2(3 * y + c) != e:
                    continue
                literal += 1
                local.setdefault(y, ii)
        graph = {y: (3 * y + c) // (1 << v2(3 * y + c)) for y in local}
        cycles = graph_cycles(graph)
        counts.append(dict(size=r, checked=checked, odd_integral=integral, branch_preserved=literal, distinct_means=len(local), internal_edges=sum((v in graph for v in graph.values())), cycles=cycles))
        for y, ii in local.items():
            packets.setdefault(y, ii)
    graph = {y: (3 * y + c) // (1 << v2(3 * y + c)) for y in packets}
    cycles = graph_cycles(graph)
    internal = [(y, graph[y]) for y in graph if graph[y] in graph]
    return dict(K=K, A=sum(word), c=c, counts=counts, union_means=len(graph), union_internal_edges=len(internal), union_cycles=cycles, first_edges=[dict(source=y, target=z, packet=packets[y], next_packet=packets[z]) for y, z in internal[:5]])

def primitive(w):
    n = len(w)
    return all((n % p or w != w[:p] * (n // p) for p in range(1, n)))

def quotient_packets(word):
    ss = source(word)
    cuts, ts, us = quotients(word, ss)
    q = len(us)
    c = ss['c']
    s = [t + 1 for t in ts[-1:] + ts[:-1]]
    groups = {}
    for i in range(q):
        groups.setdefault((s[i], s[(i + 1) % q]), []).append(i)
    packets = {}
    tested = admitted = 0
    for (a, b), ids in groups.items():
        for r in range(2, len(ids) + 1):
            for ii in itertools.combinations(ids, r):
                tested += 1
                num = sum((us[i] for i in ii))
                if num % r:
                    continue
                u = num // r
                if u % 2 == 0 or (u + c) % 3:
                    continue
                num = 3 ** a * u + c
                v = v2(num)
                if v != 2 * b - 1:
                    continue
                admitted += 1
                packets.setdefault((a, u), ii)
    graph = {}
    for a, u in packets:
        num = 3 ** a * u + c
        v = v2(num)
        if not v % 2:
            raise ValueError('Exact evidence obligation failed')
        graph[a, u] = ((v + 1) // 2, num >> v)
    cycles = graph_cycles(graph)
    rank = {}
    if not cycles:
        for start in graph:
            path = []
            x = start
            while x in graph and x not in rank:
                path.append(x)
                x = graph[x]
            r = rank.get(x, 0)
            for x in reversed(path):
                r += 1
                rank[x] = r
        if not all((rank[x] == 1 + rank.get(y, 0) for x, y in graph.items())):
            raise ValueError('Exact evidence obligation failed')
    return dict(K=len(word), q=q, c=c, groups=[dict(depths=k, count=len(v)) for k, v in groups.items()], candidate_packets=tested, admitted_packets=admitted, states=len(graph), internal_edges=sum((y in graph for y in graph.values())), cycles=cycles, maximum_exit_rank=max(rank.values(), default=0), rank_certificate=[dict(state=x, successor=graph[x], rank=rank.get(x), support=packets[x]) for x in graph])

def delayed(L, blocks):
    w = sum(([2] * L + v for v in blocks), [])
    ss = source(w)
    cuts, ts, us = quotients(w, ss)
    n = L + len(blocks[0])
    c = ss['c']
    if not primitive(w):
        raise ValueError('Exact evidence obligation failed')
    if not ss['xs'][0] + ss['xs'][2 * n] == ss['xs'][n] + ss['xs'][3 * n]:
        raise ValueError('Exact evidence obligation failed')
    a0 = F(ss['xs'][0] + ss['xs'][2 * n], 2 * c)
    p = 169223
    D0 = (1 << 2 * L + 16) - 3 ** (L + 10)
    pred = F(3 ** 10 * (4 ** L - 3 ** L) + 4 ** L * p, D0)
    if not a0 == pred:
        raise ValueError('Exact evidence obligation failed')
    x = a0
    es = []
    for j in range(L + 2):
        z = 3 * x + 1
        e = v2(z.numerator)
        es.append(e)
        x = z / (1 << e)
    if not es == [2] * (L + 1) + [3]:
        raise ValueError('Exact evidence obligation failed')
    ids = [cuts.index(k * n + L) for k in range(4)]
    if not all((ts[(i - 1) % len(ts)] == L for i in ids)):
        raise ValueError('Exact evidence obligation failed')
    if not us[ids[0]] + us[ids[2]] == us[ids[1]] + us[ids[3]]:
        raise ValueError('Exact evidence obligation failed')
    midpoint_u = F(us[ids[0]] + us[ids[2]], 2)
    if not (midpoint_u.denominator == 1 and v2(midpoint_u.numerator) == 3):
        raise ValueError('Exact evidence obligation failed')
    return dict(L=L, K=len(w), A=sum(w), G=ss['G'], c=c, numerator_of_mean=a0.numerator, denominator_of_mean=a0.denominator, literal_mean_word=es, cut_indices=ids, cut_values=[us[i] for i in ids], mean_quotient=str(midpoint_u), quotient_mean_v2=3)

def cycle(mult, c, start):
    xs = []
    es = []
    x = start
    while x not in xs:
        xs.append(x)
        num = mult * x + c
        e = v2(num)
        if not e >= 1:
            raise ValueError('Exact evidence obligation failed')
        es.append(e)
        x = num // (1 << e)
        if not len(xs) < 100:
            raise ValueError('Exact evidence obligation failed')
    if not x == start:
        raise ValueError('Exact evidence obligation failed')
    return dict(multiplier=mult, offset=c, phases=xs, word=es)

def dual(s, eps):
    R = F(1)
    C = F(0)
    for a, e in zip(s, eps):
        r = F(1 << 2 * a - 1, 3 ** a)
        R = r * R
        C = r * C - F(e, 3 ** a)
    zlast = C / (1 - R)
    zs = []
    z = zlast
    for a, e in zip(s, eps):
        z = ((1 << 2 * a - 1) * z - e) / 3 ** a
        zs.append(z)
    if not z == zlast:
        raise ValueError('Exact evidence obligation failed')
    zs = zs[-1:] + zs[:-1]
    if not all(((1 << 2 * s[i] - 1) * zs[i] - 3 ** s[i] * zs[(i + 1) % len(s)] == eps[i] for i in range(len(s)))):
        raise ValueError('Exact evidence obligation failed')
    return zs
