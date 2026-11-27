"""Full suffix-LCP audit of resolved nonzero pair separations.

Both nearest strictly smaller/larger values are tested. A terminal suffix
is skipped before choosing a neighbor, so unresolved ties cannot hide a
resolved pair. Reported clock pairs are witnesses; ties need not be unique.
"""

from bisect import bisect_left, bisect_right
from checks import check


def suffix_array(s):
    n = len(s)
    rank = list(s)
    sa = list(range(n))
    k = 1
    while k < n:
        sa.sort(key=lambda i: (rank[i], rank[i + k] if i + k < n else -1))
        new = [0] * n
        for j in range(1, n):
            u, v = (sa[j - 1], sa[j])
            a = (rank[u], rank[u + k] if u + k < n else -1)
            b = (rank[v], rank[v + k] if v + k < n else -1)
            new[v] = new[u] + (a != b)
        rank = new
        if rank[sa[-1]] == n - 1:
            break
        k *= 2
    pos = [0] * n
    for j, i in enumerate(sa):
        pos[i] = j
    lcp = [0] * n
    h = 0
    for i in range(n):
        j = pos[i]
        if j == 0:
            h = 0
            continue
        v = sa[j - 1]
        while i + h < n and v + h < n and (s[i + h] == s[v + h]):
            h += 1
        lcp[j] = h
        h = max(0, h - 1)
    return (sa, lcp)


def common(s, u, v):
    p = 0
    while max(u, v) + p < len(s) and s[u + p] == s[v + p]:
        p += 1
    return p


def exhaustive(word, nums, horizon):
    T = len(word)
    scaled = [x << T - t for t, x in enumerate(nums[:-1])]
    sa, lcp = suffix_array(word)
    parent = list(range(T))
    groups = [[t] if t < horizon else [] for t in sa]
    worst = None
    comparisons = 0

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for p, edge in sorted(((lcp[i], i) for i in range(1, T)), reverse=True):
        a, b = (find(edge - 1), find(edge))
        check(a != b, 'a != b')
        if len(groups[a]) > len(groups[b]):
            a, b = (b, a)
        small, large = (groups[a], groups[b])
        for u in small:
            left = bisect_left(large, scaled[u], key=scaled.__getitem__)
            right = bisect_right(large, scaled[u], key=scaled.__getitem__)
            candidates = []
            for k, step in ((left - 1, -1), (right, 1)):
                while 0 <= k < len(large) and max(u, large[k]) + p == T:
                    k += step
                candidates.append(k)
            for k in candidates:
                if 0 <= k < len(large):
                    v = large[k]
                    if max(u, v) + p == T:
                        continue
                    diff = abs(scaled[u] - scaled[v])
                    if not diff:
                        continue
                    row = (diff.bit_length() - 1 - T - p, min(u, v), max(u, v), p)
                    comparisons += 1
                    if worst is None or row < worst:
                        check(common(word, u, v) == p, 'common(word, u, v) == p')
                        worst = row
        groups[b] = sorted(small + large, key=scaled.__getitem__)
        groups[a] = []
        parent[a] = b
    return (worst, comparisons)


def brute(word, nums, horizon):
    T = len(word)
    scaled = [v << T - t for t, v in enumerate(nums[:-1])]
    out = []
    for u in range(horizon):
        for v in range(u + 1, horizon):
            p = common(word, u, v)
            d = abs(scaled[u] - scaled[v])
            if d and v + p < T:
                out.append((d.bit_length() - 1 - T - p, u, v, p))
    return min(out) if out else None
