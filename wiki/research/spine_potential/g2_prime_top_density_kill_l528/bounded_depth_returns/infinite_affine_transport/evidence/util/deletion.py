"""Exact source-paid deletion tests and bounded pole searches. No asymptotic inference."""

from collections import deque

from .arithmetic import T, v2
from .checks import require


def follow(n, m, H=5000, q=3, c=1):
    x, y, j, C = n, m, 0, m - n
    deletions = []
    for t in range(H):
        e, delta = x & 1, y & 1
        require(C == q**j * y - x, 'deletion invariant at source line 14')
        if delta > e:
            return {'steps': t, 'j': j, 'deletions': deletions, 'failure': [x, y, j, C]}
        if e == delta == 0:
            newC = C // 2
        elif e == delta == 1:
            newC = (q * C + c * (q**j - 1)) // 2
        else:
            require((e, delta) == (1, 0), 'deletion invariant at source line 20')
            newC = (q * C - c) // 2
            j += 1
            deletions.append(t)
        x, y = T(x, q, c), T(y, q, c)
        C = newC
    return {'steps': H, 'j': j, 'deletions': deletions, 'failure': None}


def prefix_bank(n, node_cap=500000):
    cut = n.bit_length()
    x = n
    bits = []
    for _ in range(cut):
        bits.append(x & 1)
        x = T(x)
    stack = [(0, 0, 0, 1, 1)]
    visited = 0
    candidates = []
    while stack:
        t, r, z, a, mod = stack.pop()
        visited += 1
        if visited > node_cap:
            return {'n': n, 'complete': False, 'visited': visited}
        if t == cut:
            if r > 0:
                candidates.append(r)
            continue
        for bit in range(bits[t] + 1):
            digit = bit ^ (z & 1)
            rr = r + digit * mod
            if rr >= n:
                continue
            zz = z + digit * a
            stack.append((t + 1, rr, T(zz), a * 3**bit, 2 * mod))
    best = None
    survivors = []
    for m in candidates:
        ret = follow(n, m)
        if best is None or ret['steps'] > best['path']['steps']:
            best = {'m': m, 'path': ret}
        if ret['failure'] is None:
            survivors.append(m)
    return {
        'n': n,
        'complete': True,
        'visited': visited,
        'candidates': len(candidates),
        'best': best,
        'prefix_survivors': survivors,
    }


def rational_branch_choice(b0, steps=5000):
    """Greedy constant-block agreement, with fixed rational initial debt.

    Exact poles are capped and escaped: their artificial long waiting
    periods cannot count as evidence for sparse nonmerging deletion.
    The branch choices determine a 2-adic input, not an ordinary one.
    """
    j, C = 0, -b0
    ex, ey = [], []
    deleted = []
    pole_caps = 0
    while len(ex) < steps:
        if C & 1:
            ex.append(1)
            ey.append(0)
            deleted.append(len(ex) - 1)
            C = (3 * C - 1) // 2
            j += 1
            continue
        E = C + 3**j - 1
        r0 = v2(C) if C else 1000000
        r1 = v2(E) if E else 1000000
        bit = int(r1 > r0)
        length = max(r0, r1)
        if length == 1000000:
            pole_caps += 1
            length = 32
        length = min(length, steps - len(ex))
        for _ in range(length):
            require(C % 2 == 0, 'deletion invariant at source line 71')
            C = C // 2 if bit == 0 else (3 * C + 3**j - 1) // 2
            ex.append(bit)
            ey.append(bit)
        if (C == 0 or C + 3**j - 1 == 0) and len(ex) < steps:
            bit = 1 - bit
            require(C % 2 == 0, 'deletion invariant at source line 76')
            C = C // 2 if bit == 0 else (3 * C + 3**j - 1) // 2
            ex.append(bit)
            ey.append(bit)
    qy = 0
    required_log2 = 0
    for t, bit in enumerate(ey, 1):
        qy += bit
        required_log2 = max(required_log2, t - 2 * qy)
    return {
        'b0': b0,
        'steps': len(ex),
        'deletions': j,
        'source_ones': sum(ex),
        'output_ones': sum(ey),
        'exact_pole_caps': pole_caps,
        'positive_output_requires_log2_at_least': required_log2,
        'deletions_in_first': [
            [h, sum(t < h for t in deleted)] for h in (100, 500, 1000, 2500, 5000)
        ],
        'C_sign': (C > 0) - (C < 0),
        'C_bits': abs(C).bit_length(),
    }


def negative_pole_return_test():
    """First-test only: all paths within 32 steps and 12 deletions.

    From the -7 common-value pole at (j,C)=(1,-14), search for a
    later pole in the native negative cycles, after at least one more
    deletion. Nonnegative C is absorbing and cannot reach these poles.
    State deduplication is valid for existence within an upper horizon,
    since breadth-first search retains the shortest arrival.
    """
    start = (1, -14)
    queue = deque([(start, '', '')])
    seen = {start}
    hits = []
    maxdepth, maxj = 32, 12
    while queue:
        (j, C), wx, wy = queue.popleft()
        if len(wx) >= maxdepth:
            continue
        opts = (
            [(j + 1, (3 * C - 1) // 2, 1, 0)]
            if C & 1
            else [(j, C // 2, 0, 0), (j, (3 * C + 3**j - 1) // 2, 1, 1)]
        )
        for jj, CC, e, delta in opts:
            if jj > maxj or CC >= 0 or (jj, CC) in seen:
                continue
            seen.add((jj, CC))
            xx = wx + str(e)
            yy = wy + str(delta)
            if (
                jj > 1
                and CC % (3**jj - 1) == 0
                and CC // (3**jj - 1) in (-1, -5, -7, -10)
            ):
                hits.append(
                    {
                        'j': jj,
                        'C': CC,
                        'pole': CC // (3**jj - 1),
                        'input': xx,
                        'output': yy,
                    }
                )
            queue.append(((jj, CC), xx, yy))
    return {
        'start': list(start),
        'max_steps': maxdepth,
        'max_j': maxj,
        'complete_in_bounds': True,
        'visited': len(seen),
        'hits': hits,
    }


def collect():
    literal = []
    for n in (27, 31, 255, 703, 871, 1023, 4095):
        ret, m = max(
            ((follow(n, m), m) for m in range(1, n)), key=lambda z: z[0]['steps']
        )
        literal.append({'n': n, 'm': m, **ret})
    banks = [prefix_bank(n) for n in (31, 703, 1023, 2368882799)]
    formal = [rational_branch_choice(b) for b in (1, 2, 4, 8, 9, 16, 32)]
    controls = [
        {'q': q, 'c': c, 'n': n, 'm': m, 'path': follow(n, m, 60, q, c)}
        for q, c, n, m in (
            (3, 1, 2, 1),
            (3, -1, 10, 5),
            (5, 1, 26, 13),
            (5, 1, 17, 13),
            (3, 1, -5, -14),
            (3, 1, 1, 0),
        )
    ]
    out = {
        'literal': literal,
        'paid_banks': banks,
        'formal_policy': formal,
        'negative_pole_return_test': negative_pole_return_test(),
        'controls': controls,
    }
    return out
