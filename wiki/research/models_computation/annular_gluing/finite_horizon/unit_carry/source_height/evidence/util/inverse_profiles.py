"""Exact inverse-tree first test of boundary-rank closure.

Selection is a bounded beam, not coverage. Every candidate is an unchanged
positive integer with a known literal path to the fixed anchor and then 1.
Weighted prefix maxima and minimum ranks are queried by binary lifting.
"""

from util.deep_sources import analyse, H, require, step


def less(x, y):
    if x.bits != y.bits:
        return x.bits < y.bits
    d = x.mu - y.mu
    return (x.power << d) < y.power if d >= 0 else x.power < (y.power << -d)


class Node:
    __slots__ = (
        'n',
        'a',
        'to',
        'depth',
        'jumps',
        'H',
        'mu',
        'J',
        'support',
        'power',
        'bits',
    )

    def __init__(self, n, a=0, to=None):
        self.n, self.a, self.to = n, a, to
        self.depth = to.depth + 1 if to else 0
        self.jumps = []
        if to:
            gain = 19 - 10 * a
            self.jumps.append((to, a, max(0, gain), int(gain > 0), to))
            h = 0
            while h < len(self.jumps):
                dest, cost, mx, pos, mn = self.jumps[h]
                if h >= len(dest.jumps):
                    break
                dest2, cost2, mx2, pos2, mn2 = dest.jumps[h]
                gain = 19 * (1 << h) - 10 * cost
                newmax = max(mx, gain + mx2)
                newpos = pos if mx >= gain + mx2 else (1 << h) + pos2
                newmin = mn if less(mn, mn2) else mn2
                self.jumps.append((dest2, cost + cost2, newmax, newpos, newmin))
                h += 1
        self.H = H(n, 16)
        self.mu, self.J, self.support, _, _ = self.query(self.H)
        self.power = n**10
        self.bits = self.power.bit_length() + self.mu

    def query(self, B):
        cur = self
        count = cost = gain = mx = pos = 0
        for h in range(len(self.jumps) - 1, -1, -1):
            if h >= len(cur.jumps):
                continue
            dest, c, m, p, _ = cur.jumps[h]
            if cost + c > B:
                continue
            if gain + m > mx:
                mx, pos = gain + m, count + p
            gain += 19 * (1 << h) - 10 * c
            cost += c
            count += 1 << h
            cur = dest
        return mx, count, pos, cur, cost

    def after(self, s):
        cur = self
        for h in range(s.bit_length() - 1, -1, -1):
            if (s >> h) & 1:
                cur = cur.jumps[h][0]
        return cur

    def first_less(self, T):
        cur = self
        skipped = 0
        for h in range(T.bit_length() - 1, -1, -1):
            if h >= len(cur.jumps) or skipped + (1 << h) > T:
                continue
            dest, _, _, _, mn = cur.jumps[h]
            if not less(mn, self):
                skipped += 1 << h
                cur = dest
        if skipped == T:
            return None
        require(cur.to is not None and less(cur.to, self), 'next smaller query')
        return skipped + 1


def anchor_node(m):
    path = []
    n = m
    for _ in range(100000):
        if n == 1:
            break
        new, a = step(n)
        path.append((n, a))
        n = new
    require(n == 1, 'anchor convergence cap')
    node = Node(1)
    for n, a in reversed(path):
        node = Node(n, a, node)
    direct = analyse(m, detail=True)
    require(node.mu == direct['mus'][0], ('anchor rank', m))
    T = node.to.J + 1
    require(node.first_less(T) == direct['first_rank_drop'], ('anchor drop', m))
    return node
