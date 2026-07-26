#!/usr/bin/env python3
"""V5 original attack on L71 (counting-grade no-go): end-to-end
simulation of the cited witness family S_W(m), independent of L49's
evidence code, from the construction as WRITTEN in the filed proof:

    U_G = {x = 1 or 2 mod 4m}, U_F = complement
    phi_G(2j-1) = 4m(j-1)+1, phi_G(2j) = 4m(j-1)+2
    phi_F((4m-2)Q + i) = 4mQ + i + 2   (i in [1, 4m-2])
    T(phi(n)) = phi(T0(n)), pi(phi(n)) = n mod 2, s = id

Checks, for m in {3, 4} (L71 asserts m >= 3):
  1. tracks partition, isomorphisms are order/parity-preserving,
     Ax-P holds literally (pi(x) = x mod 2).
  2. bad set measured by direct orbit simulation:
     density(B cap [1,N])/N >= 1 - 1/m (L71's form) at several N,
     and indeed >= 1 - 1/(2m) - 4m/N (the L49 floor with its
     finite-N error).
  3. C2 = 2 uniform itinerary discrepancy: |count(w,N) - N 2^-k|
     <= 2 for all w in {0,1}^k, k <= 6, several N -- including N
     NOT aligned to block boundaries (adversarial offsets).
  4. Ax2 at C1 = 11m: max deviation over x <= N reported; must be
     <= 11m. (Constants honesty: how close does it get?)
Kill condition: any check false -> L71's citation interface or the
recorded constants are wrong.

Exit 0 iff every attack fails to kill.
"""
import sys
from itertools import product

ok_all = True
QUICK = "--quick" in sys.argv[1:]


def report(name, ok):
    global ok_all
    ok_all &= ok
    print(f"  [{'ok' if ok else 'KILL'}] {name}")


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def build(m):
    """Return (T, pi, in_G) callables for S_W(m) per the filed
    construction, via explicit phi inverses."""
    def in_G(x):
        return x % (4 * m) in (1, 2)

    def phi_G(n):
        j, r = (n + 1) // 2, (n - 1) % 2  # n = 2j-1 (r=0) or 2j (r=1)
        return 4 * m * (j - 1) + 1 + r

    def phi_G_inv(x):
        q, r = divmod(x, 4 * m)  # r in {1, 2}
        return 2 * q + r  # 2q+1 (odd slot) or 2q+2 (even slot)

    def phi_F(n):
        Q, i = divmod(n - 1, 4 * m - 2)
        return 4 * m * Q + (i + 1) + 2

    def phi_F_inv(x):
        Q, r = divmod(x, 4 * m)  # r in {3..4m-1} u {0}
        if r == 0:
            Q, r = Q - 1, 4 * m
        return (4 * m - 2) * Q + (r - 2)

    def T(x):
        if in_G(x):
            return phi_G(t0(phi_G_inv(x)))
        return phi_F(t0(phi_F_inv(x)))

    def pi(x):
        return (phi_G_inv(x) if in_G(x) else phi_F_inv(x)) % 2

    return T, pi, in_G, phi_G, phi_F, phi_G_inv, phi_F_inv


for m in ((3,) if QUICK else (3, 4)):
    T, pi, in_G, phi_G, phi_F, phi_G_inv, phi_F_inv = build(m)
    N = 10000 if QUICK else 40000

    # -- 1. partition, isomorphisms, Ax-P --------------------------
    ok_part = all(
        (in_G(x) and phi_G(phi_G_inv(x)) == x)
        or (not in_G(x) and phi_F(phi_F_inv(x)) == x)
        for x in range(1, N + 1))
    ok_mono = all(phi_G(n) < phi_G(n + 1) and phi_F(n) < phi_F(n + 1)
                  for n in range(1, 2000))
    ok_axp = all(pi(x) == x % 2 for x in range(1, N + 1))
    report(f"m={m}: tracks partition + phi inverses consistent",
           ok_part)
    report(f"m={m}: both phi strictly increasing", ok_mono)
    report(f"m={m}: Ax-P literal (pi(x) = x mod 2, s = id)", ok_axp)
    report(f"m={m}: anchors phi_G(1)=1, phi_G(2)=2, planted cycle "
           "{3,4}", phi_G(1) == 1 and phi_G(2) == 2
           and phi_F(1) == 3 and phi_F(2) == 4 and T(3) == 4
           and T(4) == 3)

    # -- 2. bad set by direct orbit simulation ---------------------
    bad = 0
    for x in range(1, N + 1):
        w, hit = x, False
        for _ in range(500):
            if w == 1:
                hit = True
                break
            w = T(w)
        if not hit:
            bad += 1
    dens = bad / N
    report(f"m={m}: bad density {dens:.5f} >= 1 - 1/m = "
           f"{1 - 1 / m:.5f} at N={N}", dens >= 1 - 1 / m)
    report(f"m={m}: bad density >= 1 - 1/(2m) - 4m/N (L49 floor)",
           dens >= 1 - 1 / (2 * m) - 4 * m / N)

    # -- 3. C2 = 2 uniform itinerary discrepancy -------------------
    ok_c2 = True
    worst = 0
    for NN in (997, 4096, 12345, N):  # adversarial offsets included
        # k-itineraries for all x <= NN
        for k in range(1, 7):
            cnt = {w: 0 for w in product((0, 1), repeat=k)}
            for x in range(1, NN + 1):
                w, word = x, []
                for _ in range(k):
                    word.append(pi(w))
                    w = T(w)
                cnt[tuple(word)] += 1
            for w, c in cnt.items():
                d = abs(c - NN / 2 ** k)
                worst = max(worst, d)
                ok_c2 &= d <= 2
    report(f"m={m}: uniform C2 = 2 discrepancy (k <= 6, four N incl "
           f"unaligned; worst |delta| = {worst:.3f})", ok_c2)

    # -- 4. Ax2 at C1 = 11m ----------------------------------------
    worst2 = 0
    ok_ax2 = True
    for x in range(1, N + 1):
        dev = abs(T(x) - x / 2) if pi(x) == 0 else abs(T(x) - 3 * x / 2)
        worst2 = max(worst2, dev)
        ok_ax2 &= dev <= 11 * m
    report(f"m={m}: Ax2 at C1 = 11m (max deviation {worst2:.1f} vs "
           f"bound {11 * m})", ok_ax2)

print("ATTACKS ALL FAILED TO KILL" if ok_all else "*** KILL FOUND ***")
sys.exit(0 if ok_all else 1)
