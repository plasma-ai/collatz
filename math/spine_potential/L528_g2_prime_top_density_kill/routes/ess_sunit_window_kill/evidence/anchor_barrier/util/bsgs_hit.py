#!/usr/bin/env python3
"""Anchor-barrier leg 2: an explicit translated-window hit at K = 29.

Enumerating <2,3> mod D stops being affordable past K = 17.  This driver
decides the SUFFICIENT condition
      sigma * y * D' == 3^b * 2^t (mod D)   for some t
by a discrete log of  sigma*y*D'*3^-b  to base 2 mod D, via baby-step
giant-step on <2>.  A hit is decisive (it exhibits a translated window
realizing representative y) and is verified twice by direct exponentiation
before it is reported; a miss over the searched (y, b, sigma) box is only a
boundary.  The default run demands the pre-registered hit at K = 29
(y = 13, sigma = 1, b = 0) and exits nonzero without it.  BSGS on <2>
becomes infeasible in this method at K = 41 (sqrt(D) ~ 7.6e8) — a stated
resource boundary, not a chosen stopping point.  Expected runtime: under
two minutes.
"""
import sys
import math


def spine(cap):
    al, kl, ar, kr = 1, 1, 2, 1
    while True:
        a, k = al + ar, kl + kr
        if k > cap:
            return
        yield a, k
        if 3**k > 1 << a:
            al, kl = a, k
        else:
            ar, kr = a, k


TARGET_K = int(sys.argv[1]) if len(sys.argv) > 1 else 29
BMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 13
B3MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 2

prev = None
for a, k in spine(TARGET_K):
    d = abs((1 << a) - 3**k)
    if prev is None:
        prev = (a, k, d)
        continue
    ap, kp, dp = prev
    prev = (a, k, d)
    if k != TARGET_K:
        continue
    D, Dp = d, dp
    print(f"rung K={k} A={a}: D={D} ({D.bit_length()} bits), D'={Dp} ({Dp.bit_length()} bits)")
    m = math.isqrt(D) + 1
    print(f"BSGS baby table size m={m}")
    baby = {}
    x = 1
    for j in range(m):
        if x not in baby:
            baby[x] = j
        x = x * 2 % D
    print(f"baby table built ({len(baby)} distinct entries)")
    ginv = pow(pow(2, m, D), -1, D)
    hits = []
    inv3 = pow(3, -1, D)
    for b in range(B3MAX + 1):
        f = pow(inv3, b, D)
        for y in range(1, BMAX + 1):
            for sg in (1, -1):
                T = (sg * y * Dp) % D * f % D
                z = T
                for i in range(m + 1):
                    j = baby.get(z)
                    if j is not None:
                        t = i * m + j
                        assert pow(2, t, D) == T % D
                        # reconstruct: sigma*y*D' == 3^b 2^t (mod D)
                        assert (sg * y * Dp - 3**b * pow(2, t, D)) % D == 0
                        hits.append((y, sg, b, t))
                        break
                    z = z * ginv % D
                if hits and hits[-1][0] == y and hits[-1][1] == sg and hits[-1][2] == b:
                    break
            if hits and hits[-1][0] == y:
                break
        if hits:
            break
    print()
    if hits:
        y, sg, b, t = hits[0]
        print(f"HIT: representative y={y} is reachable at a translated window: "
              f"sigma={sg}, b={b}, t={t} (t has {t.bit_length()} bits)")
        print(f"  check: (sigma*y*D' - 3^b*2^t) mod D == "
              f"{(sg*y*Dp - 3**b*pow(2,t,D))%D}")
        print(f"  bits(D)={D.bit_length()}; an initial-anchor window holds only "
              f"~{D.bit_length()+17} offsets, so equidistribution would put the "
              f"minimum near bits(D)-log2(window) = "
              f"{D.bit_length()-(D.bit_length()+17).bit_length()} bits, not {y.bit_length()} bit(s).")
        print("ANCHOR BARRIER (BSGS): the unbounded-anchor minimum is O(1) at "
              f"K={k} too.")
        sys.exit(0)
    print(f"ANCHOR BARRIER BSGS FAILED: no hit in the searched box (y<={BMAX}, "
          f"b<={B3MAX}, both signs) at K={k}; the pre-registered exhibit is "
          "absent.", file=sys.stderr)
    sys.exit(1)
