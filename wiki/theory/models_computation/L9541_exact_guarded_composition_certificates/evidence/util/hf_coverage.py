"""Exact native path parsing and minimal mechanical/narrow piece covers."""
from hf_rotation import cmp, sub, val

def orbit(x, a=3, c=1, maxsteps=10000):
    xs = []
    seen = set()
    while x not in seen and len(xs) < maxsteps:
        seen.add(x)
        xs.append(x)
        x = (a * x + c) // 2 if x % 2 else x // 2
    return xs

def merge_intervals(ii):
    ii = sorted(ii, key=lambda t: val(t[0]))
    out = []
    for lo, hi in ii:
        if cmp(lo, hi) >= 0:
            continue
        if out and cmp(lo, out[-1][1]) <= 0:
            out[-1] = (out[-1][0], hi if cmp(hi, out[-1][1]) > 0 else out[-1][1])
        else:
            out.append((lo, hi))
    return out

def intervals_from(bits, start):
    """All one-odd blocks of length 1/2 and every mechanical phase.

    Each result is an end position admitting at least one exact parsing and
    phase. Both possible positions of the odd inverse in B are allowed.
    Half-open cells are enough: either limiting boundary word is also the
    word of one adjacent nonempty phase cell.
    """
    n = len(bits)
    states = {start: [((0, 0), (1, 0))]}
    oneprefix = [0]
    for b in bits:
        oneprefix.append(oneprefix[-1] + b)
    for end in range(start, n):
        if end not in states:
            continue
        for ell in [1, 2]:
            ee = end + ell
            if ee > n or sum(bits[end:ee]) != 1:
                continue
            q = oneprefix[ee] - oneprefix[start]
            lower, upper = ((ee - start, -q), (ee - start + 1, -q))
            for lo, hi in states[end]:
                ll = lo if cmp(lo, lower) >= 0 else lower
                hh = hi if cmp(hi, upper) <= 0 else upper
                if cmp(ll, hh) < 0:
                    states.setdefault(ee, []).append((ll, hh))
            if ee in states:
                states[ee] = merge_intervals(states[ee])
    return {i for i in states if i > start}

def cover_data(xs):
    t = max(range(len(xs)), key=lambda i: xs[i])
    xs = xs[:t + 1]
    bits = [x % 2 for x in xs[:-1]][::-1]
    n = len(bits)
    mech = [intervals_from(bits, i) for i in range(n)]
    allends = []
    narrow = []
    for i in range(n):
        height = (0, 0)
        low = high = height
        ns = set()
        for j in range(i, n):
            height = (height[0] - 1, height[1] + bits[j])
            low = height if cmp(height, low) < 0 else low
            high = height if cmp(height, high) > 0 else high
            if cmp(sub(high, low), (0, 1)) < 0:
                ns.add(j + 1)
            else:
                break
        narrow.append(ns)
        allends.append(ns | mech[i])
    dp = [n + 1] * (n + 1)
    dp[n] = 0
    chosen = [None] * n
    for i in range(n - 1, -1, -1):
        for j in sorted(allends[i]):
            if 1 + dp[j] < dp[i]:
                dp[i] = 1 + dp[j]
                chosen[i] = j
    pieces = []
    i = 0
    while i < n:
        j = chosen[i]
        if not j is not None:
            raise ValueError('exact evidence condition failed')
        pieces.append(dict(start=i, end=j, mechanical=j in mech[i], narrow=j in narrow[i]))
        i = j
    maxmech = max((j - i for i in range(n) for j in mech[i]), default=0)
    return dict(start=xs[0], record=xs[-1], time=n, pieces=pieces, count=len(pieces), max_mechanical_letters=maxmech, record_rate=__import__('math').log2(xs[-1] / xs[0]) / max(1, n))
