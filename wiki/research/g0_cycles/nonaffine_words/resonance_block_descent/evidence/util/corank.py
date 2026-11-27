"""T1: corank of the source prefix matrix modulo primes of D that the source
cancels in full.  M_(j,t)=2^S_(j-t) with S_(j+K)=S_j+A is a 2^(-A)-circulant.
Claim checked: at p|D with p^s|C(w) (s=v_p(D)), corank(M mod p)
= deg gcd(Q(x), x^K-2^(-A)) over F_p when p does not divide K, where
Q(x)=sum_m 2^S_m x^m, and x=1/3 is always a root.  When the corank is one,
the image of M mod p^s is the full hyperplane vrow^perp (checked by local
Smith valuations), so an image witness for any target f is equivalent to
p^s | C(f).
"""
import json, sys
from itertools import product
from math import gcd, log2


def necklaces(k, a):
    out = set()
    def rec(pre, rem, left):
        if left == 0:
            if rem == 0:
                w = tuple(pre)
                rots = [w[i:] + w[:i] for i in range(k)]
                if min(rots) == w and len(set(rots)) == k:
                    out.add(w)
            return
        lo = 1; hi = rem - (left - 1)
        for e in range(lo, hi + 1):
            pre.append(e); rec(pre, rem - e, left - 1); pre.pop()
    rec([], a, k)
    return sorted(out)


def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f


def prefixes(w):
    S = [0]
    for e in w: S.append(S[-1] + e)
    return S


def C(w):
    k = len(w); S = prefixes(w)
    return sum(3 ** (k - 1 - j) * 2 ** S[j] for j in range(k))


def matrix_mod(w, mod):
    k, a = len(w), sum(w); S = prefixes(w)
    inv2a = pow(pow(2, a, mod), -1, mod)
    M = [[0] * k for _ in range(k)]
    for j in range(k):
        for t in range(k):
            m = (j - t) % k
            v = pow(2, S[m], mod)
            if j < t: v = v * inv2a % mod
            M[j][t] = v
    return M


def rank_mod_p(M, p):
    M = [row[:] for row in M]; n = len(M); r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c] * inv % p
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r


def local_smith_vals(M, p, s):
    """Valuations (capped at s) of invariant factors of M over Z_p, mod p^s."""
    mod = p ** s; M = [[x % mod for x in row] for row in M]; n = len(M)
    vals = []
    rows = list(range(n)); cols = list(range(n))
    A = M
    for step in range(n):
        best = None
        for i in range(step, n):
            for j in range(step, n):
                x = A[i][j] % mod
                if x == 0: continue
                v = 0
                while x % p == 0: x //= p; v += 1
                if best is None or v < best[0]: best = (v, i, j)
                if best[0] == 0: break
            if best and best[0] == 0: break
        if best is None:
            vals += [s] * (n - step); break
        v, i, j = best
        A[step], A[i] = A[i], A[step]
        for row in A: row[step], row[j] = row[j], row[step]
        piv = A[step][step]
        u = piv // p ** v
        uinv = pow(u, -1, mod)
        for i2 in range(step + 1, n):
            x = A[i2][step]
            if x % mod:
                f = (x // p ** v) * uinv % mod
                A[i2] = [(a - f * b) % mod for a, b in zip(A[i2], A[step])]
        for j2 in range(step + 1, n):
            x = A[step][j2]
            if x % mod:
                f = (x // p ** v) * uinv % mod
                for row in A: row[j2] = (row[j2] - f * row[step]) % mod
        vals.append(v)
    return vals


def polygcd_deg(w, p):
    """deg gcd(Q(x), x^K - 2^(-A)) over F_p."""
    k, a = len(w), sum(w); S = prefixes(w)
    Qp = [pow(2, S[m], p) for m in range(k)]
    F = [(-pow(pow(2, a, p), -1, p)) % p] + [0] * (k - 1) + [1]
    def trim(P):
        while P and P[-1] % p == 0: P.pop()
        return P
    def mod_poly(P, G):
        P = P[:]; dg = len(G) - 1; inv = pow(G[-1], -1, p)
        while len(trim(P)) - 1 >= dg:
            sh = len(P) - 1 - dg; f = P[-1] * inv % p
            for i in range(len(G)): P[sh + i] = (P[sh + i] - f * G[i]) % p
            trim(P)
        return P
    A_, B_ = trim(F[:]), trim(Qp[:])
    while B_:
        A_, B_ = B_, mod_poly(A_, B_)
    return len(A_) - 1


def main(kmax=10):
    rows = []; dist = {}; mismatch = []; root_fail = []; image_fail = []
    examples_high = []
    for k in range(2, kmax + 1):
        amin = int(k * log2(3)) + 1
        for a in range(amin, 2 * k):
            D = 2 ** a - 3 ** k
            for w in necklaces(k, a):
                c = C(w)
                for p, s in factor(D).items():
                    if c % p ** s: continue
                    M = matrix_mod(w, p)
                    cr = k - rank_mod_p(M, p)
                    dist[cr] = dist.get(cr, 0) + 1
                    third = pow(3, -1, p); S = prefixes(w)
                    if sum(pow(2, S[m], p) * pow(third, m, p) for m in range(k)) % p:
                        root_fail.append((w, p))
                    if k % p:
                        g = polygcd_deg(w, p)
                        if g != cr: mismatch.append((w, p, cr, g))
                    if cr == 1:
                        vals = local_smith_vals(matrix_mod(w, p ** s), p, s)
                        units = sum(1 for v in vals if v == 0)
                        if units != k - 1 or max(vals) < s:
                            image_fail.append((w, p, s, vals))
                    else:
                        if len(examples_high) < 12:
                            examples_high.append(dict(word=w, p=p, s=s, corank=cr, D=D))
    out = dict(kmax=kmax, corank_distribution=dist, gcd_mismatch=len(mismatch),
               third_root_failures=len(root_fail), corank_one_image_failures=len(image_fail),
               corank_ge2_examples=examples_high)
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
