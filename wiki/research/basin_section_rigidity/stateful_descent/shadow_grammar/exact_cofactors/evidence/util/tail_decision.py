"""Finite in-reserve tail decision with integer-only bounds.

At every odd shortcut state before the first section return to 2, X>=3.
Thus 2^(b+1) <= 3^a X (10/9)^a, and
Pi=b-2a <= log2(X)-1-a*log2(6/5) < log2(X)-1-a/4 for a>0.
The strict weakening to 1/4 follows from (6/5)^4>2.
This proves finite boxes without floating point or a convergence assumption
on any tested candidate: its a count is cut off at the necessary bound.
"""
import json

def path(y, amax):
    a = b = 0
    while y:
        if y & 1:
            y = (3 * y + 1) // 2
            a += 1
            b += 1
        elif y % 4 == 0:
            y = 3 * y // 4
            a += 1
            b += 2
        else:
            y = (y - 2) // 4
            b += 2
        if a > amax:
            return None
    return (a, b)

def valuation(x, p):
    s = 0
    while x % p == 0:
        x //= p
        s += 1
    return (s, x)

def decide(Y):
    a, b = path(Y, 100000)
    pi = b - 2 * a
    s, w = valuation(Y + 3, 3)
    tau, wp = valuation(w, 2)
    B = (3 * wp).bit_length() - 1 + tau + 2 * s - pi
    cap = max(0, 4 * B)
    hits = []
    checked1 = checked3 = 0
    for L in range(cap + 1):
        for K in range(cap + 1 - L):
            y = (1 << L) * 3 ** K * wp - 1
            target = pi + (L - tau) + 2 * (K - s)
            ab = path(y, cap)
            checked1 += 1
            if ab is not None and ab[1] - 2 * ab[0] == target:
                hits.append(['-1', L - tau, K - s, y])
    for L in range(2 * tau + 3 * s + 1):
        for K in range(s + 2 * tau // 3 + 2):
            if 2 * (L - tau) + 3 * (K - s) >= 0:
                continue
            y = (1 << L) * 3 ** K * wp - 3
            if y < 0:
                continue
            target = pi + (L - tau) + 2 * (K - s)
            cap3 = max(0, 4 * ((3 * y + 2).bit_length() - 1 - target))
            ab = path(y, cap3)
            checked3 += 1
            if ab is not None and ab[1] - 2 * ab[0] == target:
                hits.append(['-3', L - tau, K - s, y])
    return dict(Y=Y, a=a, b=b, pi=pi, s=s, tau=tau, wp=wp, minus_one_cap=cap, checked1=checked1, checked3=checked3, nhits=len(hits), hits=hits[:8])
if __name__ == '__main__':
    for Y in (9, 41, 73, 137, 169, 708585):
        row = decide(Y)
        if not (row['nhits'] == 0) == (Y in (41, 137, 169, 708585)):
            raise AssertionError('Exact mathematical check failed')
        print(json.dumps(row), flush=True)
