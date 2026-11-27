"""Exact dynamic programs over all source-subset chains or chronological cuts.

The cost is a positive integer product; no floating-point comparison selects
an optimum. Carry-only subtrees cannot have binary excess, so their internal
orders do not affect the minimized active-node cost.
"""
import math
from common import ex, node, require
def price(a, b):
    z = node(a, b)
    # Exact Phi=-log Q at a node with no binary excess: no theorem needed.
    return (z["h"] * z["q"] ** 100 if z["kappa"] else 1), z

def reconstruct(ts, parent, mask):
    steps = []
    while mask != 1:
        prev = parent[mask]
        packet = mask ^ prev
        a = sum(t for i, t in enumerate(ts) if prev >> i & 1)
        b = sum(t for i, t in enumerate(ts) if packet >> i & 1)
        p, r = price(a, b)
        steps.append(dict(source_indices=[i for i in range(len(ts)) if prev >> i & 1],
                          added_indices=[i for i in range(len(ts)) if packet >> i & 1],
                          kappa=r["kappa"], H=str(r["h"]), Q=str(r["q"]),
                          logH=ex.lg(r["h"]), logQ=ex.lg(r["q"]),
                          source_v3=ex.v(a, 3), packet_v3=ex.v(b, 3)))
        mask = prev
    steps.reverse()
    return steps

def subsets(ts):
    n = len(ts)
    sums = [0] * (1 << n)
    for mask in range(1, 1 << n):
        bit = mask & -mask
        sums[mask] = sums[mask ^ bit] + ts[bit.bit_length() - 1]
    best, parent = {1: 1}, {}
    for mask in range(3, 1 << n, 2):
        remainder = mask ^ 1
        part = remainder
        winner = None
        arg = None
        while part:
            prev = mask ^ part
            p, _ = price(sums[prev], sums[part])
            value = best[prev] * p
            if winner is None or value < winner:
                winner, arg = value, prev
            part = (part - 1) & remainder
        best[mask], parent[mask] = winner, arg
    steps = reconstruct(ts, parent, (1 << n) - 1)
    return best[(1 << n) - 1], steps

def chronological(ts):
    pref = [0]
    for t in ts:
        pref.append(pref[-1] + t)
    best, pred = [1], [None]
    for k in range(1, len(ts)):
        winner, arg = None, None
        for i in range(k):
            p, _ = price(pref[i + 1], pref[k + 1] - pref[i + 1])
            val = best[i] * p
            if winner is None or val < winner:
                winner, arg = val, i
        best.append(winner)
        pred.append(arg)
    steps, k = [], len(ts) - 1
    while k:
        i = pred[k]
        _, r = price(pref[i + 1], pref[k + 1] - pref[i + 1])
        steps.append(dict(source_indices=list(range(i + 1)), added_indices=list(range(i + 1, k + 1)),
                          kappa=r["kappa"], H=str(r["h"]), Q=str(r["q"]),
                          logH=ex.lg(r["h"]), logQ=ex.lg(r["q"]),
                          source_v3=ex.v(pref[i + 1], 3), packet_v3=ex.v(pref[k + 1] - pref[i + 1], 3)))
        k = i
    return best[-1], list(reversed(steps))

def halving_height(E):
    ms, ns, ss = ex.hist(E)
    cuts = [len(E)]
    while cuts[-1]:
        top = ns[cuts[-1]]
        cuts.append(max(i for i, x in enumerate(ns) if 2 * x <= top))
    cuts.reverse()
    hp = 1
    for left, right in zip(cuts, cuts[1:]):
        L, T = ns[right] - ns[left], ss[right] - ss[left]
        B = (ms[right] << L) - 3 ** T * ms[left]
        g = math.gcd(ms[left], B)
        require(g % 2 and g % 3, "block gcd prime to six")
        hp *= (ms[right] << L) // g
    ends = [ns[i] for i in cuts[1:]]
    require(sum(ends) <= 2 * ns[-1], "halving endpoint clocks")
    require(hp <= (1 << ns[-1]) * math.prod(ms[i] for i in cuts[1:]), "height product")
    return dict(cuts=cuts, endpoint_clock_sum=sum(ends), height_bits=ex.lg(hp),
                N=ns[-1], source_bits=ex.lg(ms[0]))

def outside_price(a,b):
    z=node(a,b)
    return (z['q'] if z['kappa'] else 1),z
