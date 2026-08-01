"""Independent Z(B) census DFS with an explicit UNIFORM window.

A second, independent implementation of the cylinder DFS on the event-clock
carrier (the carrier formulas restated inline so this file is self-contained).
Verifies the census row, the (MIN-FLOOR) band, and the window semantics: a
UNIFORM relative window W (applied to every child, the jump-free child
included) truncates exactly the trailing-run quantity Z(B) measures — at
W = 20 this census reads Z(88) = 3, at W >= 25 it reads 4.  The stability
sweep W = 25..40 agreeing at every B is the evidence that W = 40 binds
nothing; a census reported at a binding window is a lower bound on Z(B),
never a measurement.

State per node: (m, K, L, kappa, depth, trail) with P = 3^L.
Children: for each h >= 1 while q = 3h+2 <= B + W - K (declared relative
window, ALL children) and h <= H_CAP: c = P^{-1}(tau_h - kappa) mod 2^q;
child m' = m + c 2^K kept iff m' < 2^B (prune on the minimum, the quantity
the census is about).

Usage: b1_census_uniform_window.py B W [H_CAP]
Prints: Z(B), L(B), floor band check, node count (root excluded), max h used,
        cap hits.
"""

import sys
sys.setrecursionlimit(100000)


def tau_of(h):
    q = 3 * h + 2
    m = 1 << q
    return (pow(9, -1, m) * (5 * (1 << (3 * h - 1)) - 8)) % m


def main():
    B = int(sys.argv[1])
    W = int(sys.argv[2])
    H_CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    LIMIT = 1 << B
    taus = {h: tau_of(h) for h in range(1, H_CAP + 1)}
    pow3 = {h: pow(3, 2 * h + 1) for h in range(1, H_CAP + 1)}
    dep3 = {h: pow(3, 2 * h - 1) for h in range(1, H_CAP + 1)}

    best_Z = 0
    best_L = 0
    max_h_used = 0
    cap_hits = 0
    nodes = 0
    # iterative DFS
    stack = [(107, 7, 0, 0, 0, 0)]
    first = True
    while stack:
        m, K, L, kap, depth, trail = stack.pop()
        if not first:
            nodes += 1
            if depth > best_L:
                best_L = depth
            if trail > best_Z:
                best_Z = trail
        first = False
        h = 1
        while h <= H_CAP:
            q = 3 * h + 2
            if K + q > B + W:
                break
            mod = 1 << q
            P = pow(3, L, mod)
            c = ((taus[h] - kap) % mod) * pow(P, -1, mod) % mod
            m2 = m + (c << K)
            if m2 < LIMIT:
                if h > max_h_used:
                    max_h_used = h
                s = kap + pow(3, L) * c
                num = pow3[h] * (7 + 8 * s) + dep3[h] - 7 * (1 << q)
                kap2 = num // (8 << q)
                assert num % (8 << q) == 0
                stack.append((m2, K + q, L + 2 * h + 1, kap2, depth + 1,
                              trail + 1 if c == 0 else 0))
            h += 1
        if h > H_CAP:
            cap_hits += 1
    floor = (B - 7) // 5
    band_ok = floor <= best_L <= floor + 1 + best_Z
    print(f"B={B} W={W} H_CAP={H_CAP}: Z={best_Z} L={best_L} floor={floor} "
          f"band_ok={band_ok} nodes={nodes} max_h={max_h_used} "
          f"cap_hits={cap_hits}")


if __name__ == "__main__":
    main()
