"""Bounded-dimensional representations on exact actual words.
Exact integers. For each actual history: normalized edges (L3810 conventions),
block groupings of a window, the (n+2)-term excess Ex, the last-edge bound,
and two-center prices with zero, r- and terminal-toll centers."""
from local_checks import require, OUT
import json, math, sys
from fractions import Fraction as F
sys.set_int_max_str_digits(10 ** 7)
a = math.log2(3)

def lg(n):
    n = abs(n)
    s = max(n.bit_length() - 60, 0)
    return s + math.log2(n >> s)

def v(n, p):
    if n == 0:
        raise ValueError('valuation of zero')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def out(n):
    n = abs(n)
    n >>= v(n, 2)
    while n % 3 == 0:
        n //= 3
    return n

def H(q):
    return max(abs(q.numerator), q.denominator)

def word(x, cap):
    xs, L = ([x], [])
    while x != 1 and len(L) < cap:
        b = x & 1
        L.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    return (xs, L)

def realizer(w):
    r, val, o = (0, 0, 0)
    for j, b in enumerate(w):
        if val & 1 != b:
            r += 1 << j
            val += 3 ** o
        if b:
            val = (3 * val + 1) // 2
            o += 1
        else:
            val //= 2
    return r or 1 << len(w)

def stretches(x0, h, cap=400000, upto=None):
    xs, L = word(x0, cap)
    if upto is not None:
        L = L[:upto]
    runs, i = ([], 0)
    while i < len(L):
        if L[i] == 1 and (i == 0 or L[i - 1] == 0):
            j = i
            while j < len(L) and L[j] == 1:
                j += 1
            if j - i >= h and j < len(L):
                runs.append((i, j - i))
            i = j
        else:
            i += 1
    E = []
    for e in range(len(runs) - 1):
        (p, d), (q, d2) = (runs[e], runs[e + 1])
        y, y2 = (xs[p] + 1, xs[q] + 1)
        z = v(y, 3)
        m = (y >> d) // 3 ** z
        m2 = y2 >> d2
        z2 = v(m2, 3)
        m2 //= 3 ** z2
        seg = L[p + d:q]
        G = len(seg)
        o = sum(seg)
        A = 0
        odd_after = o
        for k in range(G):
            if seg[k]:
                odd_after -= 1
            else:
                A += (1 << k) * 3 ** odd_after
        require(xs[q] + 1 << G == 3 ** o * (xs[p + d] + 1) + A, 'words.py:59')
        if v(A, 3) >= z + d + o:
            break
        D = z + d + o - z2
        K = G + d2
        C = A // 3 ** z2
        require(m2 << K == 3 ** D * m + C and math.gcd(m, 6) == math.gcd(m2, 6) == math.gcd(C, 6) == 1, 'words.py:62')
        E.append(dict(D=D, K=K, C=C, m=m, m2=m2, zeta=z + d, d=d, w=z, G=G, o=o, t=p))
    return E

def hist(E):
    ms = [E[0]['m']] + [x['m2'] for x in E]
    N = [0]
    S = [0]
    for x in E:
        N.append(N[-1] + x['K'])
        S.append(S[-1] + x['D'])
    return (ms, N, S)

def block(ms, N, S, b0, b1):
    L, T = (N[b1] - N[b0], S[b1] - S[b0])
    B = (ms[b1] << L) - 3 ** T * ms[b0]
    require(B > 0 and B % 2 and B % 3, 'words.py:75')
    return (L, T, B)

def best_grouping(E, e, f, nmax):
    """max over partitions of [e,f) into n consecutive blocks of
    Ex = sum_b (L_b - log2 B_b) - log2 m_e  (the (n+2)-term excess)."""
    ms, N, S = hist(E)
    idx = list(range(e, f + 1))
    val = {}
    for i in range(e, f):
        for k in range(i + 1, f + 1):
            L, T, B = block(ms, N, S, i, k)
            val[i, k] = L - lg(B)
    INF = -1e+18
    best = {(e, 0): 0.0}
    res = {}
    for n in range(1, nmax + 1):
        for k in range(e + 1, f + 1):
            cand = INF
            for i in range(e, k):
                if (i, n - 1) in best and (i == e or n > 1) and (not (n == 1 and i != e)):
                    cand = max(cand, best[i, n - 1] + val[i, k])
            if cand > INF:
                best[k, n] = cand
        if (f, n) in best:
            res[n] = best[f, n] - lg(ms[e])
    return res

def last_edge_check(E, e, f):
    ms, N, S = hist(E)
    for i in range(e, f):
        for k in range(i + 1, f + 1):
            L, T, B = block(ms, N, S, i, k)
            last = E[k - 1]
            require((1 << L - last['K']) * last['C'] <= B, 'words.py:107')
    return True

def price(M, m, N, S, q0, qj):
    A, Bq = (M + q0, m + qj)
    if A <= 0 or Bq <= 0:
        return None
    Lc = math.lcm(A.denominator, Bq.denominator)
    U, V = (int(Lc * A), int(Lc * Bq))
    main = 3 ** S * U
    R = (V << N) - main
    if R == 0:
        return None
    g = math.gcd(main, R)
    return (M + 1) * H(q0) * H(qj) * out(R // g)

def two_center(E, e, f):
    ms, N, S = hist(E)
    M, m = (ms[e], ms[f])
    L, T = (N[f] - N[e], S[f] - S[e])
    srcs = {'zero': F(0), 'r': F(-1, 3 ** E[e]['zeta'])}
    ends = {'zero': F(0), 'r': F(-1, 3 ** E[f]['zeta']) if f < len(E) else None, 'toll': F(-E[f - 1]['C'], 1 << E[f - 1]['K'])}
    best = None
    rows = {}
    for sn, q0 in srcs.items():
        for en, qj in ends.items():
            if qj is None:
                continue
            W = price(M, m, L, T, q0, qj)
            if W is None:
                continue
            r = lg(W) / L
            rows[sn + '/' + en] = round(r, 5)
            if best is None or r < best[0]:
                best = (r, sn + '/' + en)
    return (rows, best)

def summarize(name, x0, h, upto=None, windows=None, nmax=6):
    E = stretches(x0, h, upto=upto)
    ms, N, S = hist(E)
    j = len(E)
    loss = [x['K'] - lg(x['C']) for x in E]
    out_rows = dict(name=name, x0_bits=round(lg(x0), 2), h=h, edges=j, N=N[-1], S=S[-1], K=[x['K'] for x in E][:40], D=[x['D'] for x in E][:40], loss=[round(l, 2) for l in loss][:40], bank_bits=[round(lg(m), 1) for m in ms][:41])
    W = []
    for e, f in windows or [(0, j)]:
        if f - e < 1:
            continue
        last_edge_check(E, e, f)
        g = best_grouping(E, e, f, min(nmax, f - e))
        tot = sum(loss[e:f])
        Lw = N[f] - N[e]
        rows, best = two_center(E, e, f)
        W.append(dict(window=[e, f], L=Lw, total_loss=round(tot, 2), total_loss_over_L=round(tot / Lw, 4), Ex_by_n={n: round(x, 2) for n, x in g.items()}, Ex_over_L_by_n={n: round(x / Lw, 4) for n, x in g.items()}, top_n_losses={n: round(sum(sorted(loss[e:f])[::-1][:n]), 2) for n in g}, source_bits=round(lg(ms[e]), 2), two_center_logW_over_L=rows, best_two_center=best))
    out_rows['windows'] = W
    return out_rows
