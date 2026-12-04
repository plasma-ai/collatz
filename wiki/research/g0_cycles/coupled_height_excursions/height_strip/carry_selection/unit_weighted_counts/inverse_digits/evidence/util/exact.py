"""Exact ordinary paths, canonical residues and certified finite cycle cells.

The cycle minimum bound is proved on the owning quotient-controls page.
Every verification is explicit and remains active under python -O.
"""
from math import gcd
from tools import Checker

CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

def step(x, d):
    z = 3 * x + d
    v = (z & -z).bit_length() - 1
    return (z >> v, v)

def bound(n, K, d):
    require(2 ** K > 3 ** n, '2 ** K > 3 ** n')

    def feasible(x):
        return (3 * x + d) ** n >= 2 ** K * x ** n
    lo, hi = (0, 1)
    while feasible(hi):
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if feasible(mid):
            lo = mid
        else:
            hi = mid
    require(feasible(lo) and (not feasible(lo + 1)), 'feasible(lo) and (not feasible(lo + 1))')
    return lo

def cycles(d, max_period, max_minimum, coprime=False):
    answer = []
    for root in range(1, max_minimum + 1, 2):
        if coprime and gcd(root, d) > 1:
            continue
        x, vals, word = (root, [], [])
        for _ in range(max_period):
            vals.append(x)
            x, v = step(x, d)
            word.append(v)
            if x < root:
                break
            if x == root:
                require(len(set(vals)) == len(vals), 'len(set(vals)) == len(vals)')
                answer.append((vals, word))
                break
    return answer

def fixed_cell(n, K, d):
    B = bound(n, K, d)
    ans = []
    for vals, word in cycles(d, n, B):
        p = len(word)
        if n % p == 0 and sum(word) * (n // p) == K:
            ans.append((vals, word))
    return (B, ans)

def rho(word):
    ans, power = (0, 1)
    for b in word:
        ans = 3 * ans + power
        power <<= b
    return ans

def inverse_data(word, d):
    r, L = (1, 2)
    rows = []
    for b in reversed(word):
        digit = next((j for j in range(3) if ((1 << b) * (r + L * j) - d) % 3 == 0))
        raw = ((1 << b) * (r + L * digit) - d) // 3
        L <<= b
        s = raw % L
        rows.append((b, digit, raw, (s - raw) // L))
        r = s
    x = r
    for b in word:
        x, v = step(x, d)
        require(v == b, 'v == b')
    return (r, x, rows)

def inspect(vals, word, d):
    n, K = (len(word), sum(word))
    require(n % 2 == K % 2 == 0, 'n % 2 == K % 2 == 0')
    t, a = (n // 2, K // 2)
    A, T = (3 ** t, 2 ** a)
    D, M = (T - A, T + A)
    H = [sum((word + word)[i:i + t]) - a for i in range(n)]
    q_bound = True
    zero_quotients = True
    inverse_additions = 0
    first_addition = None
    cuts = []
    for i in range(n):
        w = word[i:] + word[:i]
        rfull, Rfull, adds = inverse_data(w, d)
        require(rfull == Rfull == vals[i], 'rfull == Rfull == vals[i]')
        inverse_additions += sum((s[3] for s in adds))
        if first_addition is None:
            first_addition = next((dict(cut=i, b=b, digit=j, raw=raw, addition=ad) for b, j, raw, ad in adds if ad), None)
        if H[i] < 0:
            continue
        h = H[i]
        q, P, Q = (2 ** h, 2 ** (a + h), 2 ** (a - h))
        x, y = (vals[i], vals[(i + t) % n])
        k, l = (x // (2 * P), y // (2 * Q))
        r, s = (x % (2 * P), y % (2 * Q))
        R = (A * r + d * rho(w[:t])) // P
        V = (A * s + d * rho(w[t:])) // Q
        j = l - q * k
        require(R - s == 2 * D * k + 2 * Q * j, 'R - s == 2 * D * k + 2 * Q * j')
        require(V - r == 2 * D * q * k - 2 * A * j, 'V - r == 2 * D * q * k - 2 * A * j')
        require(inverse_data(w[:t], d)[:2] == (r, R), 'inverse_data(w[:t], d)[:2] == (r, R)')
        require(inverse_data(w[t:], d)[:2] == (s, V), 'inverse_data(w[t:], d)[:2] == (s, V)')
        if 0 < R < 2 * A and 0 < V < 2 * A:
            require(0 <= j < q, '0 <= j < q')
            require(k == (q * k + l) // (2 * q), 'k == (q * k + l) // (2 * q)')
        q_bound &= 0 < R < 2 * A and 0 < V < 2 * A
        zero_quotients &= k == l == 0
        cuts.append(dict(i=i, h=h, k=k, l=l, j=j))
    return dict(d=d, t=t, a=a, xmin=vals[0], vals=vals, word=word, abs_height_nonconstant=len(set(map(abs, H))) > 1, bound_all=q_bound, zero_half=zero_quotients, inverse_additions=inverse_additions, first_addition=first_addition, gcdD=gcd(d, D), gcdM=gcd(d, M), D=D, M=M, cuts=cuts)

def path(x, t, d):
    vals, word = ([x], [])
    for _ in range(t):
        y, b = step(vals[-1], d)
        vals.append(y)
        word.append(b)
    return (vals, word)

def signature(x):
    require(x > 0 and x % 2, 'x > 0 and x % 2')
    q, ds = ((x - 1) // 2, [])
    while q:
        q, r = divmod(q, 3)
        ds.append(r)
    return ds

def analyze(x, y, t, a, h, d):
    xp, e = path(x, t, d)
    yp, f = path(y, t, d)
    X, Y, q = (xp[-1], yp[-1], 1 << h)
    require(x + q * y == q * X + Y, 'x + q * y == q * X + Y')
    require(sum(e) == a + h and sum(f) == a - h, 'sum(e) == a + h and sum(f) == a - h')
    w, n = (e + f, 2 * t)
    H = [abs(sum((w + w)[i:i + t]) - a) for i in range(n)]
    if len(set(xp[:-1] + yp[:-1])) != n or min(xp[:-1] + yp[:-1]) <= 1:
        return None
    if any((w == w[i:] + w[:i] for i in range(1, n))) or len(set(H)) == 1:
        return None
    r, R, ie = inverse_data(e, d)
    s, V, jf = inverse_data(f, d)
    k = x // (1 << sum(e) + 1)
    l = y // (1 << sum(f) + 1)
    if d == 1:
        require(R == X % (2 * 3 ** t) and V == Y % (2 * 3 ** t), 'R == X % (2 * 3 ** t) and V == Y % (2 * 3 ** t)')
        require(k == X // (2 * 3 ** t) and l == Y // (2 * 3 ** t), 'k == X // (2 * 3 ** t) and l == Y // (2 * 3 ** t)')
        require(not any((z[3] for z in ie + jf)), 'not any((z[3] for z in ie + jf))')
        require([z[1] for z in ie] == signature(R) + [0] * (t - len(signature(R))), '[z[1] for z in ie] == signature(R) + [0] * (t - len(signature(R)))')
        require([z[1] for z in jf] == signature(V) + [0] * (t - len(signature(V))), '[z[1] for z in jf] == signature(V) + [0] * (t - len(signature(V)))')
    U, W = (x - q * y, q * X - Y)
    return dict(d=d, t=t, a=a, h=h, x=x, y=y, X=X, Y=Y, e=e, f=f, x_path=xp, y_path=yp, H=H, delta=y - X, U0=U, Ut=W, contraction=abs(W) < abs(U), expansion=abs(W) > abs(U), reversal=U * W < 0, r=r, s=s, R=R, V=V, k=k, l=l, inverse_digits_e=[z[1] for z in ie], inverse_digits_f=[z[1] for z in jf], all_noadd=not any((z[3] for z in ie + jf)))

def digit_order(x, y, b):
    require(x != y, 'x != y')
    depth = 0
    while x % b == y % b:
        x //= b
        y //= b
        depth += 1
    return (1 if x % b > y % b else -1, depth, x % b, y % b)

def carry_profile(x, y, b):
    carries = []
    carry = 0
    while x or y or carry:
        x, r = divmod(x, b)
        y, s = divmod(y, b)
        carry = (r + s + carry) // b
        carries.append(carry)
    while carries and (not carries[-1]):
        carries.pop()
    return carries
