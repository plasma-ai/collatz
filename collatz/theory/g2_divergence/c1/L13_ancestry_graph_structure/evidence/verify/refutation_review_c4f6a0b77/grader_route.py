"""Grader's third route for L13 (standard library only).

G1. Rebuild pred(m) for m <= X by scanning the map C on n <= 2X (no
    closed form), then BFS backward from every 3-multiple m <= M on the
    recomputed relation, restricted to nodes <= X.  Compare with the ray.
    Differs from the author (BFS on the L12 closed form) and from the
    reviewer (forward-orbit membership test).
G2. Exact-rational count identity: for each m and for x = p/q rational
    in [m, X] (all k-boundaries 2^k m, 2^k m -+ 1/7, and a grid), count
    ray nodes <= x and compare with floor(log2(floor(x/m))) + 1 computed
    by bit_length, and separately with the real-log formula.
G3. pred(1), pred(2), pred(4) from the recomputed relation.
G4. Entry analysis to N with memoised forward orbits: every n <= N
    outside {1,2,4} reaches 1 and its orbit contains 8, and the node
    before the first cycle hit is always 8 (hit at 4).
"""
from fractions import Fraction
import math
import sys


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def main():
    ok = True
    X, M = 200000, 600
    pred = {}
    for n in range(1, 2 * X + 1):
        v = C(n)
        if v <= X:
            pred.setdefault(v, set()).add(n)
    # G3
    g3 = pred[1] == {2} and pred[2] == {4} and pred[4] == {1, 8}
    print('G3 pred(1),pred(2),pred(4) from scanned relation:', pred[1], pred[2], pred[4], g3)
    ok &= g3
    # G1
    g1 = True
    for m in range(3, M + 1, 3):
        seen, frontier = {m}, [m]
        while frontier:
            frontier = [p for v in frontier for p in pred.get(v, ()) if p <= X and p not in seen]
            seen.update(frontier)
        ray = set()
        v = m
        while v <= X:
            ray.add(v)
            v *= 2
        if seen != ray:
            g1 = False
            print('G1 FAIL m=', m, sorted(seen - ray)[:5], sorted(ray - seen)[:5])
    print('G1 scanned-relation backward BFS == ray for 3|m<=', M, 'X=', X, ':', g1)
    ok &= g1
    # G2
    g2 = True
    for m in range(3, M + 1, 3):
        ray = []
        v = m
        while v <= X:
            ray.append(v)
            v *= 2
        probes = []
        for r in ray:
            probes += [Fraction(r), Fraction(r) - Fraction(1, 7), Fraction(r) + Fraction(1, 7)]
        probes += [Fraction(m) + Fraction(i * (X - m), 37) for i in range(38)]
        for x in probes:
            if x < m or x > X:
                continue
            cnt = sum(1 for r in ray if r <= x)
            exact = (math.floor(x / m)).bit_length() - 1 + 1
            real = math.floor(math.log2(float(x) / m)) + 1
            if cnt != exact or cnt != real:
                g2 = False
                print('G2 FAIL m=', m, 'x=', x, cnt, exact, real)
    print('G2 exact-rational count identity at boundaries and grid:', g2)
    ok &= g2
    # G4
    N = 200000
    reach = {1: True}
    def reaches_one(n):
        path = []
        v = n
        while v not in reach:
            path.append(v)
            v = C(v)
            if len(path) > 10 ** 6:
                return False
        for p in path:
            reach[p] = reach[v]
        return reach[v]
    g4 = True
    entry = set()
    for n in range(1, N + 1):
        if not reaches_one(n):
            g4 = False
            print('G4 FAIL nonconvergent', n)
            break
        if n in (1, 2, 4):
            continue
        prev, v, hit8 = None, n, False
        while v not in (1, 2, 4):
            hit8 |= v == 8
            prev, v = v, C(v)
        entry.add((prev, v))
        if not hit8:
            g4 = False
            print('G4 FAIL misses 8:', n)
    g4 &= entry == {(8, 4)}
    print('G4 every n<=', N, 'outside cycle reaches 1 via 8; entry pairs', entry, ':', g4)
    ok &= g4
    # G5 (d)
    o = [3]
    while o[-1] != 1 and len(o) < 100:
        o.append(C(o[-1]))
    g5 = o == [3, 10, 5, 16, 8, 4, 2, 1]
    print('G5 orbit of 3:', o, g5)
    ok &= g5
    print('GRADER ROUTE', 'ALL PASS' if ok else 'SOME FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
