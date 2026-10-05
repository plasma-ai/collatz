"""Independent recomputation of N_m(k) from L497's survival definition.

Route A: count parity words v_1..v_k in {0,1}^k with m^{a_i} > 2^i for
every i <= k (a_i = prefix ones-count), by a DP over (i, a) with exact
integers. No classes, no map simulation.

Route B: enumerate residue classes c mod 2^k, simulate T_{m,b} on the
representative n = c (or 2^k for c = 0) for k steps recording parities,
and count classes whose prefix satisfies the same domination condition
(Terras bijection check). Uses the actual map, no recurrence for rho.

Compare both with the literals hard-coded in the author's evidence.
"""

import sys

PUBLISHED_N3 = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367,
                734, 1295, 2114, 4228, 7495)
PUBLISHED_N5 = (1, 2, 3, 6, 10, 20, 35, 70, 140, 266, 532, 1008,
                2016, 3830, 7660, 15320, 29925, 59850)


def route_a(m, K):
    """N_m(k) for k = 1..K by DP over (level, ones-count)."""
    out = []
    # state: dict a -> number of surviving words of the current length
    cur = {0: 1}
    for i in range(1, K + 1):
        nxt = {}
        for a, cnt in cur.items():
            for bit in (0, 1):
                a2 = a + bit
                if m ** a2 > 2 ** i:
                    nxt[a2] = nxt.get(a2, 0) + cnt
        cur = nxt
        out.append(sum(cur.values()))
    return out


def parity_prefix(n, k, m, b):
    """Parities of n, T(n), ..., T^{k-1}(n)."""
    out = []
    x = n
    for _ in range(k):
        p = x & 1
        out.append(p)
        x = (m * x + b) // 2 if p else x // 2
    return out


def route_b(m, b, K):
    """N_m(k) for k = 1..K by enumerating classes mod 2^k and simulating."""
    out = []
    for k in range(1, K + 1):
        count = 0
        for c in range(1 << k):
            n = c if c else (1 << k)
            a = 0
            ok = True
            for i, p in enumerate(parity_prefix(n, k, m, b), start=1):
                a += p
                if m ** a < 2 ** i:  # equality impossible for odd m, i >= 1
                    ok = False
                    break
            if ok:
                count += 1
        out.append(count)
    return out


def main():
    bad = 0
    a3 = route_a(3, 20)
    print('route A N3(1..20):', a3)
    print('literal   N3(1..18):', list(PUBLISHED_N3))
    print('A == literal (k<=18):', a3[:18] == list(PUBLISHED_N3))
    print('A N3(20) == 27328 (L21 statement value):', a3[19] == 27328)
    bad += a3[:18] != list(PUBLISHED_N3)
    a5 = route_a(5, 18)
    print('route A N5(1..18):', a5)
    print('literal   N5(1..18):', list(PUBLISHED_N5))
    print('A == literal (k<=18):', a5 == list(PUBLISHED_N5))
    bad += a5[:12] != list(PUBLISHED_N5[:12])
    for (m, b, K) in ((3, 1, 18), (3, -1, 18), (5, 1, 14)):
        rb = route_b(m, b, K)
        ra = route_a(m, K)
        print('route B (%d,%+d) k<=%d equals route A:' % (m, b, K), rb == ra)
        bad += rb != ra
    print('SURVIVORS OK' if not bad else 'SURVIVORS MISMATCH %d' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
