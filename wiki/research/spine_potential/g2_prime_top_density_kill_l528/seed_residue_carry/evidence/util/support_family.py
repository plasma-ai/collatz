"""Parametric support-price obstruction, logarithmic-span repair and controls."""
from math import gcd
from .checks import require as need
from .words import valuation as v2
from .orbit_phase import history

def check(a, b, k, S):
    R = 2 ** k
    n = (2 * R - b) // a
    need(a * n + b == 2 * R and n % 2 == 1, 'chosen positive odd source')
    xs, cyc = history(n, a, b, 1000)
    need(cyc is not None, 'complete control orbit')
    tail = xs[cyc:]
    xs = xs[:cyc] + tail * 20
    ds = [v2(x + 1) for x in xs]
    need(max(ds) <= ds[0], 'globally shallow pd first anchor')
    z = [(a - 2) * x + b for x in xs]
    D = 2 ** (k - S)
    K = (a - 1) * n + b
    F = K - R
    G = -(a - 1) * z[0] * D // b
    q = [0] * (S + 1)
    q[0] = D
    q[S - 1] = F - G
    q[S] = 2 * G - F
    rho = [2 ** (S - j) for j in range(S + 1)]
    need(all((sum((q[j] * z[i + j] for j in range(S + 1))) == 0 for i in (0, 1))), 'complete two-root constraints')
    need(sum(q) == -(a - 2) * K * D // b and sum((w * x for w, x in zip(rho, q))) == K, 'exact binary cost identities')
    A, B = (1, 0)
    pre = [(A, B)]
    for t, x in enumerate(xs[:S + 2]):
        bit = x % 2
        A *= a ** bit
        B = a ** bit * B + b * (1 - bit) * 2 ** t
        pre.append((A, B))
    aa = (a - 2) * sum((rho[j] * q[j] * pre[j + 2][0] for j in range(S + 1)))
    bb = sum((rho[j] * q[j] * (b * pre[j + 2][0] + pre[j + 2][1]) for j in range(S + 1)))
    E = sum((q[j] * z[j + 2] for j in range(S + 1)))
    L = S + 2
    need(aa * n + bb == 2 ** L * E and aa % 2 == 1 and (q[-1] % 2 == 1), 'genuine full-prefix image')
    price = sum((w * abs(x) for w, x in zip(rho, q)))
    lower = R + (a - 1) * abs(z[0]) * D
    need(price >= lower, 'universal price lower bound')
    upper = R + 3 * abs(F) + 4 * abs(G)
    need(price <= upper, 'constructive logarithmic-span bound')
    if S < k:
        need(aa == a * (a - 2) * K, 'constant odd-prefix coefficient in short bank')
        need(E == -(a - 2) * K * D // 2, 'short-bank selected value')
    need(E != 0, 'selected image does not vanish at the original source')
    if (a, b, S) == (3, 1, k):
        need(price == (22 * R + 19) // 3, 'linear price at logarithmic support')
        need(aa == -14 * R - 17 and 3 * bb == -34 * R * R - 36 * R - 17, 'boundary image closed form')
        need(588 * abs(bb) - (476 * R - 74) * abs(aa) == 4590, 'bounded full content resultant')
        need(4590 % gcd(aa, bb) == 0 and v2(E) == 1, 'boundary content and exact precision')
        need(8 * R * gcd(aa, bb) * R <= 3240 * (abs(aa) + abs(bb)), 'cheap logarithmic-support witness has quality at most 3240/R')
    return dict(a=a, b=b, k=k, S=S, n=n, depth=ds[0], q=q, price=price, universal_lower=lower, constructive_upper=upper, raw_image=[aa, bb], full_content=gcd(aa, bb), selected_E=E, anchor_threshold=S == k)

def run():
    rows=[]
    for a,b,ks in [(3,1,range(3,24,2)),(3,-1,range(4,25,2)),(5,1,range(3,24,4))]:
        for k in ks:
            for S in range(2,k+1): rows.append(check(a,b,k,S))
    need(len(rows)==347,'complete support-price test domain')
    return dict(cases=len(rows),rows=rows)
