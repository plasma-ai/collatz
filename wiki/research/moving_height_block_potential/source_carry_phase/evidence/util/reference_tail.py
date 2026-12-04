"""First test of one ternary averaging followed by literal continuation.

Reference retains x_ref=2^h z/3^k at EVERY boundary; no reset after a block.
Native proxy uses the same x_ref. Floating sums are discovery diagnostics.
Replay of any claimed failed inequality must use exact radical enclosures.
"""
import json
import math
import sys
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=300000)
def block(n, sigma):
    if n == 1:
        return (1, 0, 0)
    H = n.bit_length() - 1
    A = t = 0
    while A <= H and n != 1:
        m = 3 * n + sigma
        a = (m & -m).bit_length() - 1
        n = m >> a
        A += a
        t += 1
    return (n, t, A)

def tail(z, sigma):
    e = z & 1
    m = 3 * z + sigma if e else z
    v = (m & -m).bit_length() - 1
    return (m >> v, e, v)

def orbit_terms(h, k, z, sigma, J, threshold=None):
    P = 3 ** k
    y, e, v = tail(z, sigma)
    T, A = (k + e, h + v)
    if threshold is None:
        numerator, denominator = ((1 << h) * z, P)
    else:
        numerator, denominator = (threshold, 1)
    out = []
    for j in range(J):
        if y * denominator < numerator:
            break
        out.append((T, A, y))
        y, u, D = block(y, sigma)
        T += u
        A += D
    return out

def native(h, sigma, J):
    Q = [0.0] * J
    proxy = [0.0] * J
    N = [0] * J
    clusters = [set() for _ in range(J)]
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        z, k = (x, 0)
        for _ in range(h):
            if z & 1:
                z = (3 * z + sigma) // 2
                k += 1
            else:
                z //= 2
        for j, (T, A, y) in enumerate(orbit_terms(h, k, z, sigma, J, x)):
            Q[j] += math.sqrt(3.0 ** T / 2.0 ** A)
            N[j] += 1
            clusters[j].add(y)
        for j, (T, A, _) in enumerate(orbit_terms(h, k, z, sigma, J)):
            proxy[j] += math.sqrt(3.0 ** T / 2.0 ** A)
    return (Q, proxy, N, [len(s) for s in clusters])

def reference(h, sigma, J):
    R = [0.0] * J
    for k in range(1, h + 1):
        P = 3 ** k
        factor = math.comb(h - 1, k - 1) / P
        for z in range(P, 2 * P):
            for j, (T, A, _) in enumerate(orbit_terms(h, k, z, sigma, J)):
                R[j] += factor * math.sqrt(3.0 ** T / 2.0 ** A)
    return R

def run():
    sigma = int(sys.argv[1])
    hs = list(map(int, sys.argv[2].split(',')))
    rows = []
    for h in hs:
        Q, proxy, N, clusters = native(h, sigma, 20)
        R = reference(h, sigma, 20)
        row = dict(h=h, sigma=sigma, Q=Q, proxy=proxy, N=N, clusters=clusters, R=R)
        rows.append(row)
        for j in range(20):
            if N[j]:
                print(h, sigma, j + 1, N[j], clusters[j], 'proxy/R', proxy[j] / R[j] if R[j] else 'inf', 'Q/R', Q[j] / R[j] if R[j] else 'inf', flush=True)
        Path(sys.argv[3]).write_text(json.dumps(rows, indent=2))
if __name__ == '__main__':
    run()
