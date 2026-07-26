#!/usr/bin/env python3
"""pod_P12 round 1, part 3: SER-P one-defect extension vs measured m(k).

D1  m(k) for the run-capped (R=2) divergence-compatible language,
    k <= 26 (reproduces + extends mountains#2 exp2 table).
D2  LEMMA SER-1D on the corridor one-defect family
    w = (011)^a 0 (011)^b : exact minimal realizers vs the bound
      n >= max( F(a),  2 F(b) (8/9)^a - A_P/9^a ),
    F(x) = 2^{3x} - 10  (pole of 011 is -10, q = 1),
    and the exponent floor  delta_1D = min_split max(3a, 3b - a(2L3-3))/k.
"""
from math import ceil, log2

L3 = log2(3)


def min_realizer(u):
    k = len(u)
    r, x, o, pw3 = 0, 0, 0, 1
    for i in range(k):
        if (x & 1) != u[i]:
            r += 1 << i
            x += pw3
        if x & 1:
            x = (3 * x + 1) >> 1
            o += 1
            pw3 *= 3
        else:
            x >>= 1
    return r if r > 0 else r + (1 << k)


def word_data(u):
    o, A = 0, 0
    for i, letter in enumerate(u):
        if letter:
            A = 3 * A + (1 << i)
            o += 1
    return o, A


# ------------------------------------------------------------------ D1
def d1():
    print("== D1: m(k), R=2-capped divergence-compatible language ==")
    K = 26
    gamma = 1 / L3
    # iterate over residues incrementally: keep dict x -> (o, maxrun ok)
    # memory-light: for each k, scan odd/even tree via DP over residues is
    # 2^k; do it directly with arrays up to 2^26 using bytes.
    import array
    print(f"  {'k':>3} {'m(k)':>10} {'log2 m/k':>9}")
    prev = None
    for k in range(8, K + 1, 2):
        n = 1 << k
        need = ceil(gamma * k)
        # walk x from 1 upward, first x whose word stats qualify
        # (m(k) is small relative to 2^k, so forward scan is cheap)
        found = None
        x0 = 1
        while found is None:
            x = x0
            o = 0
            run = 0
            maxrun = 0
            ok = True
            for _ in range(k):
                if x & 1:
                    o += 1
                    run += 1
                    if run > 2:
                        ok = False
                        break
                    x = (3 * x + 1) >> 1
                else:
                    run = 0
                    x >>= 1
            if ok and o >= need:
                found = x0
            x0 += 2  # odd candidates only (word must start 1? no...)
            if x0 % 2 == 0:
                x0 += 1
        # NOTE: even x can qualify in principle; check evens below found
        for xe in range(2, min(found, 10 ** 7), 2):
            x = xe
            o, run, maxrun, ok = 0, 0, 0, True
            for _ in range(k):
                if x & 1:
                    o += 1
                    run += 1
                    if run > 2:
                        ok = False
                        break
                    x = (3 * x + 1) >> 1
                else:
                    run = 0
                    x >>= 1
            if ok and o >= need:
                found = min(found, xe)
                break
        print(f"  {k:>3} {found:>10} {log2(found)/k:>9.4f}")


# ------------------------------------------------------------------ D2
def d2():
    print("== D2: SER-1D on (011)^a 0 (011)^b ==")
    u = [0, 1, 1]
    o_u, A_u = word_data(u)
    q_u = 3 ** o_u - 2 ** 3
    assert (o_u, A_u, q_u) == (2, 10, 1)
    print(f"  block u=011: A=10, q=1, pole=-10")
    print(f"  {'a':>3} {'b':>3} {'k':>4} {'log2 n_min':>10} "
          f"{'bound':>8} {'ok':>3}")
    worst = None
    for a in range(1, 9):
        for b in range(1, 9):
            w = u * a + [0] + u * b
            k = len(w)
            n = min_realizer(w)
            # event 1: prefix (011)^a
            f1 = 2 ** (3 * a) - A_u
            # event 2 at forward point y = T^{3a+1} n: y >= 2^{3b} - 10
            # backward: n = (y 2^{3a+1} - A_P)/3^{2a}, A_P = A of prefix
            oP, AP = word_data(u * a + [0])
            f2num = (2 ** (3 * b) - A_u) * 2 ** (3 * a + 1) - AP
            f2 = f2num // 3 ** oP
            bound = max(f1, f2)
            ok = n >= bound
            if worst is None or log2(n) - log2(max(bound, 1)) < worst[0]:
                worst = (log2(n) - log2(max(bound, 1)), a, b)
            if a <= 6 and b <= 6 and (a + b) % 3 == 0:
                print(f"  {a:>3} {b:>3} {k:>4} {log2(n):>10.1f} "
                      f"{log2(bound):>8.1f} {'Y' if ok else 'N'}")
            assert ok, (a, b, n, bound)
    print(f"  bound holds on all 64 (a,b); min slack (bits): "
          f"{worst[0]:.2f} at a,b={worst[1]},{worst[2]}")
    # exponent floor across splits at fixed k: trade 3a = 3b - a(2L3-3)
    # => b = 2 a L3 / 3, k ~ a(3 + 2L3), exponent 3a = 3k/(3+2L3)
    print("  pessimal-split exponent of the BOUND (theory): "
          f"delta_1D = 3/(3+2*L3) = {3/(3 + 2*L3):.4f} of k")
    for k in (31, 61):
        bb = None
        for a in range(1, (k - 1) // 3):
            if (k - 1 - 3 * a) % 3:
                continue
            b = (k - 1 - 3 * a) // 3
            if b < 1:
                continue
            oP, AP = word_data([0, 1, 1] * a + [0])
            f1 = 2 ** (3 * a) - 10
            f2 = ((2 ** (3 * b) - 10) * 2 ** (3 * a + 1) - AP) // 3 ** oP
            v = max(f1, f2)
            if bb is None or v < bb[0]:
                bb = (v, a, b)
        v, a, b = bb
        print(f"  k={k}: bound's own pessimal split (a,b)=({a},{b}), "
              f"bound exponent {log2(v)/k:.4f} (vs theory 0.4862)")
    for k in (31, 61):
        best = None
        for a in range(1, (k - 1) // 3):
            if (k - 1 - 3 * a) % 3:
                continue
            b = (k - 1 - 3 * a) // 3
            if b < 1:
                continue
            w = u * a + [0] + u * b
            n = min_realizer(w)
            if best is None or n < best[0]:
                best = (n, a, b)
        n, a, b = best
        print(f"  k={k}: min over splits n={n} log2(n)/k={log2(n)/k:.4f} "
              f"at (a,b)=({a},{b})")


if __name__ == "__main__":
    d1(); print()
    d2()
    print("\nDEFECT CHECKS DONE")
