"""Exact finite controls for the no-left-defect 3N-17 reduction.

Every path is followed to a forbidden row or a repeated native state;
there is no terminal-size cutoff.  The step guard raises on incompletion.
"""
from pathlib import Path
import json, sys, math
from core import step, EDGES
from terminal import cylinder, nu
from live import H, PURE

def native(s):
    N, q = s
    z = 3 * N - 17
    if z <= 0:
        return None
    b = nu(z)
    if b not in EDGES[q]:
        return None
    return ((z >> b, EDGES[q][b]), b)

def path(s):
    rows = []
    seen = {}
    while s not in seen:
        seen[s] = len(rows)
        r = native(s)
        if r is None:
            return (rows, None)
        t, b = r
        rows.append((s, b, t))
        s = t
        if not len(rows) < 100000:
            raise ArithmeticError('Exact obligation failed: len(rows) < 100000')
    return (rows, rows[seen[s]:])

def small(nmax):
    count = mx = 0
    cycles = set()
    examples = []
    for N in range(1, nmax + 1, 2):
        for q in range(4):
            rows, cyc = path((N, q))
            count += 1
            mx = max(mx, len(rows))
            if cyc:
                canon = min((tuple((r[0] for r in cyc))[i:] + tuple((r[0] for r in cyc))[:i] for i in range(len(cyc))))
                cycles.add(canon)
            if nmax == 143:
                examples.append(dict(N=N, q=q, steps=len(rows), terminus=rows[-1][-1] if rows else (N, q), cycle=cyc))
    return dict(nmax=nmax, starts=count, max_length=mx, cycles=sorted(cycles), cases=examples)

def replay_zero_left():
    n = 0
    maxlen = 0
    for d in range(3, 11):
        for L in range(1, (2 ** d - 1) // 3, 2):
            if 3 * L + 1 >= 2 ** d:
                continue
            for p in range(4):
                for q in range(4):
                    s = (d, L, p, q)
                    seen = set()
                    length = 0
                    while s not in seen:
                        seen.add(s)
                        dd, LL, pp, qq = s
                        a = PURE[pp]
                        opts = [(b, t) for aa, b, t in step(s) if aa == a]
                        if not opts:
                            break
                        b, t = opts[0]
                        N = H[pp] * 2 ** dd - 17 * LL
                        Nt = H[t[2]] * 2 ** t[0] - 17 * t[1]
                        if not (N > 0 and Nt > 0 and N % 2 and Nt % 2):
                            raise ArithmeticError('Exact obligation failed: N > 0 and Nt > 0 and N % 2 and Nt % 2')
                        if not (2 ** b * Nt == 3 * N - 17 and nu(3 * N - 17) == b):
                            raise ArithmeticError('Exact obligation failed: 2 ** b * Nt == 3 * N - 17 and nu(3 * N - 17) == b')
                        if not native((N, qq)) == ((Nt, t[3]), b):
                            raise ArithmeticError('Exact obligation failed: native((N, qq)) == ((Nt, t[3]), b)')
                        if not t[0] > 0:
                            raise ArithmeticError('Exact obligation failed: t[0] > 0')
                        n += 1
                        length += 1
                        s = t
                    maxlen = max(maxlen, length)
    return dict(rows=n, max_length=maxlen)
