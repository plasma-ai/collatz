"""Small exact determinant computations for the inverse block map."""
from pathlib import Path
import json
from template_checks import rows
from block_redistribution import need
from fractions import Fraction
from math import lcm


def det(matrix):
    A = [r[:] for r in matrix]
    prev, sign = 1, 1
    for i in range(len(A)-1):
        if not A[i][i]:
            j = next(j for j in range(i+1, len(A)) if A[j][i])
            A[i], A[j] = A[j], A[i]
            sign = -sign
        pivot = A[i][i]
        for j in range(i+1, len(A)):
            for k in range(i+1, len(A)):
                value = pivot*A[j][k] - A[j][i]*A[i][k]
                need(value % prev == 0, 'Bareiss division')
                A[j][k] = value//prev
            A[j][i] = 0
        prev = pivot
    return sign*A[-1][-1]


def resultant(f, g):
    m, n = len(f)-1, len(g)-1
    syl = [[0]*i+f+[0]*(n-1-i) for i in range(n)]
    syl += [[0]*i+g+[0]*(m-1-i) for i in range(m)]
    return det(syl)


def factors(n):
    out = {}
    n = abs(n)
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0)+1
    return out


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def add(p, q):
    out = [Fraction(0)]*max(len(p), len(q))
    for i, x in enumerate(p): out[i] += x
    for i, x in enumerate(q): out[i] += x
    return trim(out)


def mul(p, q):
    if not p or not q: return []
    out = [Fraction(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): out[i+j] += x*y
    return trim(out)


def div(p, q):
    p = list(map(Fraction, p))
    ans = [Fraction(0)]*max(0, len(p)-len(q)+1)
    while p and len(p) >= len(q):
        j = len(p)-len(q)
        x = p[-1]/q[-1]
        ans[j] = x
        p = add(p, [Fraction(0)]*j+[-x*y for y in q])
    return trim(ans), p


def bezout(f, g):
    old_r, r = list(map(Fraction, f)), list(map(Fraction, g))
    old_s, s, old_t, t = [Fraction(1)], [], [], [Fraction(1)]
    while r:
        q, new_r = div(old_r, r)
        old_r, r = r, new_r
        old_s, s = s, add(old_s, [-x for x in mul(q, s)])
        old_t, t = t, add(old_t, [-x for x in mul(q, t)])
    need(len(old_r) == 1, 'polynomials coprime over Q')
    old_s = [x/old_r[0] for x in old_s]
    old_t = [x/old_r[0] for x in old_t]
    scale = lcm(*(x.denominator for x in old_s+old_t))
    u, v = [int(scale*x) for x in old_s], [int(scale*x) for x in old_t]
    need(add(mul(u, f), mul(v, g)) == [scale], 'Bezout identity')
    return dict(constant=scale, D_multiplier=u, P_multiplier=v)


def main():
    data = []
    for offsets in ((0,0,0,0,4), (0,1,0,1,2), (0,0,2,1,1)):
        prefix = [1]
        for s in offsets[:-1]:
            prefix.append(prefix[-1] << s)
        R = resultant([16,0,0,0,0,-1], prefix[::-1])
        M = rows(offsets)
        data.append(dict(offsets=offsets, prefix=prefix, resultant=R,
                         factors=factors(R), matrix_det=det(M), rows=M,
                         bezout=bezout([-1,0,0,0,0,16], prefix)))
    (Path(__file__).resolve().parents[1] / 'output' / 'block_resultants.json').write_text(json.dumps(data, indent=2)+'\n')
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
