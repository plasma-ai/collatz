"""Reviewer's independent brute-force attacks on L13 (no tools import).

A1. Cycles of C among n <= N (forward orbit until repeat or exceeding a
    huge cap): expect only {1, 2, 4}.
A2. Anc(1) cap N: every n in Anc(1), n not in {1,2,4}, passes through 8;
    also 8 itself; also compute the first cycle node hit and its
    predecessor (attachment analysis) for every n.
A3. FORWARD ancestor test for (c): for every 3 | m <= M, the set
    {n <= X : some C^k(n) = m} computed by forward orbits (paths may
    exceed X -- no ceiling truncation), compared with the ray; count
    identity tested at x = 2^k m, 2^k m - 1, 2^k m + 1, and random real x.
A4. L12 first sentence re-derived by brute force on small range.
A5. Convention probe: does floor(log2(floor(x/m))) == floor(log2(x/m))
    for integers -- and the formula at real x just below 2^k m.
"""
import math
import random
import sys


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def orbit_to_one(n, cap=10 ** 7):
    seq = [n]
    while seq[-1] != 1 and len(seq) < cap:
        seq.append(C(seq[-1]))
    return seq if seq[-1] == 1 else None


def main():
    ok = True
    N = 100000
    # A1: cycles
    cycles = set()
    for n in range(1, N + 1):
        seen = {}
        v = n
        for i in range(10 ** 6):
            if v in seen:
                cyc = tuple(sorted(set(list(seen)[seen[v]:])))
                cycles.add(cyc)
                break
            seen[v] = i
            v = C(v)
            if v == 1:
                cycles.add((1, 2, 4))
                break
    print('A1 cycles found among n <=', N, ':', cycles)
    ok &= cycles == {(1, 2, 4)}
    # A2: attachment analysis
    bad = []
    entry_nodes = set()
    for n in range(1, N + 1):
        seq = orbit_to_one(n)
        if seq is None:
            bad.append(('nonconvergent', n))
            continue
        if n in (1, 2, 4):
            continue
        # first cycle node hit and its predecessor
        idx = next(i for i, v in enumerate(seq) if v in (1, 2, 4))
        entry_nodes.add((seq[idx - 1], seq[idx]))
        if 8 not in seq:
            bad.append(('misses 8', n))
    print('A2 (pred, cycle node) entry pairs:', entry_nodes, 'bad:', bad[:5])
    ok &= entry_nodes == {(8, 4)} and not bad
    # A3: forward ancestor test
    X = 20000
    M = 300
    # for every n <= X compute its full orbit to 1 (all are convergent here)
    orbits = {n: orbit_to_one(n) for n in range(1, X + 1)}
    a3_ok = True
    for m in range(3, M + 1, 3):
        anc = sorted(n for n in range(1, X + 1) if m in orbits[n])
        ray = []
        v = m
        while v <= X:
            ray.append(v)
            v *= 2
        if anc != ray:
            print('A3 FAIL ray m=', m, 'anc\\ray=', sorted(set(anc) - set(ray))[:5])
            a3_ok = False
        # count identity at exact powers, just below, just above, random reals
        K = len(ray) - 1
        probes = [m]
        for k in range(K + 1):
            probes += [ray[k], ray[k] - 1, ray[k] + 1]
        probes += [m * (1 + random.random() * (2 ** K - 1)) for _ in range(10)]
        for x in probes:
            if x < m or x > X:
                continue
            cnt = sum(1 for n in anc if n <= x)
            formula = math.floor(math.log2(x / m)) + 1
            # exact integer version for integers
            if isinstance(x, int):
                exact = (x // m).bit_length() - 1 + 1
                if exact != cnt:
                    print('A3 FAIL exact count m=', m, 'x=', x, cnt, exact)
                    a3_ok = False
            if formula != cnt:
                print('A3 FAIL float count m=', m, 'x=', x, cnt, formula)
                a3_ok = False
    print('A3 forward ancestor ray + count identity (m <=', M, ', X =', X, '):', a3_ok)
    ok &= a3_ok
    # A4: L12 first sentence by brute force
    a4_ok = True
    B = 30000
    pre = {}
    for n in range(1, 2 * B + 1):
        pre.setdefault(C(n), set()).add(n)
    for m in range(1, B + 1):
        expect = {2 * m} | ({(m - 1) // 3} if m % 6 == 4 else set())
        if pre.get(m, set()) != expect:
            print('A4 FAIL m=', m, pre.get(m), expect)
            a4_ok = False
        if m % 6 == 4:
            q = (m - 1) // 3
            a4_ok &= q % 2 == 1 and q >= 1 and q != 2 * m
    print('A4 L12 closed form brute force (m <=', B, '):', a4_ok)
    ok &= a4_ok
    # A5: floor-log convention probe
    a5_ok = True
    for m in range(1, 200):
        for x in range(m, 50 * m):
            lhs = (x // m).bit_length() - 1
            rhs = math.floor(math.log2(x / m))
            a5_ok &= lhs == rhs
    print('A5 floor(log2(x//m)) == floor(log2(x/m)) for integer x >= m:', a5_ok)
    ok &= a5_ok
    print('INDEPENDENT ATTACKS', 'ALL PASS' if ok else 'SOME FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
