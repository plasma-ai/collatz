"""Exact finite checks for complete-word ancestry and its scoped repairs."""

from .checks import require
import math
import random
import sys

LOG3 = math.log2(3)


def v2(n):
    return (n & -n).bit_length() - 1


def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def out6(n):
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def lg(n):
    b = n.bit_length()
    if b <= 1000:
        return math.log2(n)
    sh = b - 900
    return math.log2(n >> sh) + sh


def carry(letters, q=3):
    """Car(w) = sum over even positions j of 2^j q^(#odd after j)."""
    G = len(letters)
    odd_after = 0
    total = 0
    for j in range(G - 1, -1, -1):
        if letters[j] == 0:
            total += (1 << j) * q**odd_after
        else:
            odd_after += 1
    return total


def orbit(x, q=3, maxsteps=200000):
    xs = [x]
    while len(xs) < maxsteps and xs[-1] != 1:
        y = xs[-1]
        xs.append((q * y + 1) // 2 if y & 1 else y // 2)
    for _ in range(4):
        y = xs[-1]
        xs.append((q * y + 1) // 2 if y & 1 else y // 2)
    return xs


def anchors_of(xs):
    res = []
    for t in range(len(xs) - 1):
        if xs[t] & 1 and (t == 0 or xs[t - 1] % 2 == 0):
            res.append(t)
    return res


def pd_flags(xs):
    n = len(xs)
    B = [3 * v2(xs[t] + 1) - 2 * t for t in range(n)]
    suf = [0] * n
    m = -(10**18)
    for t in range(n - 1, -1, -1):
        m = max(m, B[t])
        suf[t] = m
    return [B[t] >= suf[t] for t in range(n)]


def build_row(xs, sel):
    """sel: increasing anchor times.  Returns per-edge data."""
    letters = [x & 1 for x in xs]
    d = [v2(xs[c] + 1) for c in sel]
    m = [xs[c] + 1 >> d[i] for i, c in enumerate(sel)]
    edges = []
    for i in range(len(sel) - 1):
        c, cn = (sel[i], sel[i + 1])
        e = c + d[i]
        require(
            all((letters[t] == 1 for t in range(c, e))) and letters[e] == 0,
            'all((letters[t] == 1 for t in range(c, e))) and letters[e] == 0',
        )
        st = letters[e:cn]
        G = len(st)
        o = sum(st)
        A = carry(st)
        require(st[0] == 0 and st[-1] == 0, 'st[0] == 0 and st[-1] == 0')
        K = G + d[i + 1]
        D = d[i] + o
        require(
            (1 << K) * m[i + 1] == 3**D * m[i] + A,
            '(1 << K) * m[i + 1] == 3 ** D * m[i] + A',
        )
        require(
            A >= 3**o and 2 * A >= 1 << G and (2**o * A < (1 << G) * 3**o),
            'A >= 3 ** o and 2 * A >= 1 << G and (2 ** o * A < (1 << G) * 3 ** o)',
        )
        edges.append(dict(G=G, o=o, A=A, K=K, D=D, word=(e, cn)))
    return (d, m, edges, letters)


def normalize(d, m, edges, h, letters):
    k = len(edges)
    D = [e['D'] for e in edges]
    K = [e['K'] for e in edges]
    Dtot = sum(D)
    alpha = [sum(D[i + 1 :]) for i in range(k)]
    beta = [sum(K[:i]) for i in range(k)]
    t = [(1 << beta[i]) * 3 ** alpha[i] * edges[i]['A'] for i in range(k)]
    M = m[0]
    w = [vp(mm, 3) for mm in m]
    events = []
    stack = []
    for i in range(k):
        stack.append([i, i, t[i]])
        while len(stack) >= 2 and vp(stack[-2][2], 3) - vp(stack[-1][2], 3) < h:
            b = stack.pop()
            a = stack.pop()
            events.append(('merge', a[0], a[1], b[1]))
            stack.append([a[0], b[1], a[2] + b[2]])
    src = 3**Dtot * M
    src_hi = -1
    while stack and vp(src, 3) - vp(stack[0][2], 3) < h:
        b = stack.pop(0)
        events.append(('absorb', src_hi + 1, src_hi, b[1]))
        src += b[2]
        src_hi = b[1]
    X = (1 << sum(K)) * m[k]
    require(
        src + sum((b[2] for b in stack)) == X, 'src + sum((b[2] for b in stack)) == X'
    )
    q = beta[src_hi + 1] if src_hi + 1 < k else sum(K)
    res = dict(events=events, blocks=[], q=q, absorbed=src_hi + 1, w=w)
    J = src_hi + 1
    require(
        src == (1 << q) * 3 ** (Dtot - sum(D[:J])) * m[J],
        'src == (1 << q) * 3 ** (Dtot - sum(D[:J])) * m[J]',
    )
    res['C0'] = out6(m[J])
    prev_phase = vp(src, 3)
    prefix = src
    for l, r, val in stack:
        Kp = sum(K[l : r + 1])
        Dlr = sum(D[l : r + 1])
        S = (1 << Kp) * m[r + 1] - 3**Dlr * m[l]
        e0 = edges[l]['word'][0]
        e1 = edges[r]['word'][1]
        require(S == carry(letters[e0:e1]), 'S == carry(letters[e0:e1])')
        op = sum(letters[e0:e1])
        Gp = e1 - e0
        require(
            op == Dlr - d[l] and Gp == Kp - d[r + 1],
            'op == Dlr - d[l] and Gp == Kp - d[r + 1]',
        )
        C = out6(val)
        phase = vp(val, 3)
        require(vp(S, 3) == w[r + 1], 'vp(S, 3) == w[r + 1]')
        require(C * 3 ** w[r + 1] == S, 'C * 3 ** w[r + 1] == S')
        require(phase == alpha[r] + w[r + 1], 'phase == alpha[r] + w[r + 1]')
        Dp = prev_phase - phase
        require(Dp == Dlr + w[l] - w[r + 1], 'Dp == Dlr + w[l] - w[r + 1]')
        require(Dp >= h, 'Dp >= h')
        prefix += val
        require(vp(prefix, 3) == phase, 'vp(prefix, 3) == phase')
        bank = prefix >> v2(prefix)
        while bank % 3 == 0:
            bank //= 3
        require(bank == out6(m[r + 1]), 'bank == out6(m[r + 1])')
        blk = dict(
            l=l,
            r=r,
            C=C,
            S=S,
            Kp=Kp,
            Dp=Dp,
            Gp=Gp,
            op=op,
            dl=d[l],
            dr=d[r + 1],
            wl=w[l],
            wr=w[r + 1],
            shallow_evens=sum((edges[i]['G'] - edges[i]['o'] for i in range(l, r + 1))),
        )
        require(
            S >= 3**op and 2 * S >= 1 << Gp and (2**op * S < (1 << Gp) * 3**op),
            'S >= 3 ** op and 2 * S >= 1 << Gp and (2 ** op * S < (1 << Gp) * 3 ** op)',
        )
        blk['N1_naive'] = C >= 3 ** max(0, Dp - d[l]) if Dp - d[l] >= 0 else True
        blk['N2_naive'] = (
            2 * C >= 1 << max(0, Kp - d[r + 1]) if Kp - d[r + 1] >= 0 else True
        )
        n1c = C * 3 ** w[l] >= 3 ** (Dp - d[l]) if Dp - d[l] >= 0 else True
        n2c = (
            2 * C * 3 ** w[r + 1] >= 1 << Kp - d[r + 1] if Kp - d[r + 1] >= 0 else True
        )
        require(n1c and n2c, 'n1c and n2c')
        if not blk['N1_naive']:
            require(w[l] > 0, 'w[l] > 0')
        if not blk['N2_naive']:
            require(w[r + 1] > 0, 'w[r + 1] > 0')
        res['blocks'].append(blk)
        prev_phase = phase
    for ev in events:
        kind, l, i, r = ev
        lo = i + 1
        if kind == 'absorb':
            lo = l
        dd = d[lo]
        se = sum((edges[u]['G'] - edges[u]['o'] for u in range(lo, r + 1)))
        if dd - h + 1 > 0:
            require(3 ** (dd - h + 1) < 1 << se, '3 ** (dd - h + 1) < 1 << se')
    lhs_num = 1
    for b in res['blocks']:
        lhs_num *= b['C']
    rhs = 1
    W = 0
    for b in res['blocks']:
        rhs *= b['S']
        W += b['wr']
    require(lhs_num * 3**W == rhs, 'lhs_num * 3 ** W == rhs')
    if res['blocks']:
        sumDp = sum((b['Dp'] for b in res['blocks']))
        l0 = res['blocks'][0]['l']
        require(
            sumDp == sum(D[l0:]) + w[l0] - w[k], 'sumDp == sum(D[l0:]) + w[l0] - w[k]'
        )
    res['W'] = W
    return res


def run_orbit(x, s, h, pd_only=True, xs=None):
    if xs is None:
        xs = orbit(x)
    an = anchors_of(xs)
    pdf = pd_flags(xs)
    sel = [c for c in an if v2(xs[c] + 1) >= s and (pdf[c] or not pd_only)]
    if len(sel) < 2:
        return None
    d, m, edges, letters = build_row(xs, sel)
    res = normalize(d, m, edges, h, letters)
    res['k'] = len(edges)
    res['d'] = d
    res['edges'] = edges
    return res
