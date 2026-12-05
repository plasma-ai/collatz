"""Judge library: exact helpers written independently of every attack and referee folder.

Conventions (problem statement): word w = b_0 ... b_{A-1}, b_0 applied first; K = number of ones;
S(w) = sum over i with b_i = 1 of 2^i 3^(number of ones after i); Delta = 2^A - 3^K.
w closes iff |Delta| divides S(w) (same set for 3x+1 and 3x-1).
"""
import math

LOG2_3 = math.log2(3.0)


def carry(w):
    """Exact carry S(w), by the recursion S(b v) = b 3^wt(v) + 2 S(v) read from the end."""
    S = 0
    p3 = 1
    for b in reversed(w):
        if b:
            S = p3 + 2 * S
            p3 *= 3
        else:
            S = 2 * S
    return S


def carry_direct(w):
    """Exact carry from the defining sum (used only to cross-check carry())."""
    K = sum(w)
    S = 0
    seen = 0
    for i, b in enumerate(w):
        if b:
            seen += 1
            S += (1 << i) * 3 ** (K - seen)
    return S


def Dw(w):
    return (1 << len(w)) - 3 ** sum(w)


def rot(w, t):
    t %= len(w)
    return w[t:] + w[:t]


def free6(x):
    x = abs(x)
    if x == 0:
        return 0
    while x % 2 == 0:
        x //= 2
    while x % 3 == 0:
        x //= 3
    return x


def h2(p):
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def pin_M(A, K):
    """Exact pinning bound M(A,K) of the product formula.
    Delta > 0: max{m >= 1 : 2^A m^K <= (3m+1)^K};  Delta < 0: max{m >= 1 : (3m-1)^K <= 2^A m^K}.
    Returns 0 for an empty set. Both sets are initial segments of the positive integers."""
    P = 1 << A
    B = 3 ** K
    if P == B:
        raise ValueError("Delta = 0")
    if P > B:
        ok = lambda m: P * m ** K <= (3 * m + 1) ** K
    else:
        ok = lambda m: (3 * m - 1) ** K <= P * m ** K
    if not ok(1):
        return 0
    # float guess, then exact correction
    y = 2.0 ** (A / K)
    if P > B:
        g = 1.0 / (y - 3.0) if y > 3.0 else 1e18
    else:
        g = 1.0 / (3.0 - y) if y < 3.0 else 1e18
    m = max(1, int(g))
    if m > 10 ** 15:
        m = 10 ** 15
    # exponential search to bracket
    lo, hi = 1, None
    if ok(m):
        lo = m
        step = max(1, m // 1000 + 1)
        while ok(lo + step):
            lo += step
            step *= 2
        hi = lo + step
    else:
        hi = m
        step = max(1, m // 1000 + 1)
        lo = max(1, hi - step)
        while not ok(lo):
            hi = lo
            step *= 2
            lo = max(1, hi - step)
    # invariant ok(lo) true, ok(hi) false
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def words_by_weight_numpy(L):
    """All words of length L grouped by weight, as numpy int64 arrays of carries (needs 3^L < 2^62)."""
    import numpy as np
    assert 3 ** L < 2 ** 62
    groups = [np.zeros(1, dtype=np.int64)]  # empty word, weight 0, S = 0
    for _ in range(L):
        new = []
        for wt in range(len(groups) + 1):
            parts = []
            if wt < len(groups):
                parts.append(2 * groups[wt])  # prepend 0
            if wt >= 1:
                parts.append(3 ** (wt - 1) + 2 * groups[wt - 1])  # prepend 1
            new.append(np.concatenate(parts))
        groups = new
    return groups
