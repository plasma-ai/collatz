"""Guarded native maps and bounded exact ternary enumeration."""
import numpy as np
A_PQ = [1, 1, 2, 2, 3, 1, 5, 2]
def standard_words(nmax):
    S = {-1: 'B', 0: 'A', 1: 'A' * (A_PQ[0] - 1) + 'B'}
    for n in range(2, nmax + 1):
        S[n] = S[n - 1] * A_PQ[n - 1] + S[n - 2]
    return S

def step(d, s):
    if s == 'A':
        return 2 * d // 3 if d % 3 == 0 else None
    return (4 * d + 1) // 3

def survives(d, w):
    for s in w:
        d = step(d, s)
        if d is None:
            return None
    return d

def survivors_upto(w, X):
    """All 1<=d<=X surviving w, by ternary-class branching with real pruning."""
    J = 0
    while 3 ** J <= X:
        J += 1
    r = np.array([0], dtype=np.int64)
    D = np.array([0], dtype=np.int64)
    S = 0
    for i, s in enumerate(w):
        if i < J:
            p3, p2 = (3 ** i, 2 ** S)
            if int(r.max()) + 2*p3 >= 2**62 or int(D.max()) + 2*p2 >= 2**60:
                raise ArithmeticError('Exact int64 range exhausted')
            rr = np.concatenate([r, r + p3, r + 2 * p3])
            DD = np.concatenate([D, D + p2, D + 2 * p2])
            keep = rr <= X
            r, D = (rr[keep], DD[keep])
        if D.size and int(D.max()) >= 2**60:
            raise ArithmeticError('Exact int64 image range exhausted')
        if s == 'A':
            ok = D % 3 == 0
            r, D = (r[ok], 2 * D[ok] // 3)
            S += 1
        else:
            D = (4 * D + 1) // 3
            S += 2
        if r.size == 0:
            break
    if len(w) < J:
        out = []
        for rr in r.tolist():
            out.extend(range(rr, X + 1, 3 ** len(w)))
        return sorted((x for x in out if x >= 1))
    return sorted((x for x in r.tolist() if x >= 1))
