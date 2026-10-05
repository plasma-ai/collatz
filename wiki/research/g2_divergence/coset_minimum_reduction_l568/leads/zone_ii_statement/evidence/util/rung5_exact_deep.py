"""Exact deep-threshold S2 cells at rung 5 -- the first rung exhaustive
enumeration cannot reach (3.6e10 states per coset).

The reduction makes it feasible anyway: at threshold v the chain heads are the
odd units below D/2^v, so for v near floor(log2 D) there are only a few dozen.
Their coset partition and relative offsets come from baby-step/giant-step
discrete logs (P_5 = 36,215,055,468, so sqrt(P) ~ 1.9e5 -- cheap), and their
zone geometry from the P-free test  x * 2^delta in the anchor cover.

That is enough to compute M_{5,j}(v,W) EXACTLY for deep v, and so to decide
both the posed S2 bound and the repaired candidate

    S2':  M_{k,j}(v,W) <= min(P_k, W * ceil(P_k / 2^v))

at the third rung.  Stdlib only; exact integers.
"""

import sys
from math import gcd, isqrt

A5, K5 = 46, 29
D = abs(2 ** A5 - 3 ** K5)
P = 36215055468                     # verified in s2_refutation_certificate.py
RHO = 63                            # ceil(log2(D_5 * D_4))
Q = [1, 5, 13, 139, 7153, 5077565]  # Q_5, all units
A4 = 27                             # mediant translate offset shift


def anchor_cover():
    anchors = set()
    for q in Q:
        for eta in (1, -1):
            for gam in range(K5):
                anchors.add((eta * q * pow(3, gam, D)) % D)
    shift = pow(pow(2, A4, D), -1, D)
    anchors |= {(a * shift) % D for a in set(anchors)}
    inv2 = pow(2, -1, D)
    cover = set()
    for a in anchors:
        y = a
        for _ in range(RHO + 1):
            cover.add(y)
            y = (2 * y) % D
        y = a
        for _ in range(RHO + 1):
            cover.add(y)
            y = (y * inv2) % D
    return cover, len(anchors)


def build_bsgs():
    s = isqrt(P) + 1
    step = pow(2, s, D)
    table, cur = {}, 1
    for i in range(s):
        table.setdefault(cur, i)
        cur = (cur * step) % D
    return s, table


def dlog2(u, s, table):
    """Least m >= 0 with 2^m = u (mod D), or None if u is not in <2>."""
    inv2 = pow(2, -1, D)
    cur = u % D
    for j in range(s):
        hit = table.get(cur)
        if hit is not None:
            m = (hit * s + j) % P
            if pow(2, m, D) == u % D:
                return m
        cur = (cur * inv2) % D
    return None


def main():
    cover, n_anchor = anchor_cover()
    inv2 = pow(2, -1, D)
    print(f"rung 5:  D = {D}   P = {P}   rho = {RHO}")
    print(f"  2^P mod D = {pow(2, P, D)} (must be 1)")
    print(f"  anchors {n_anchor}, Zone-I cover {len(cover)} residues")
    s, table = build_bsgs()
    print(f"  BSGS built: step size {s}, table {len(table)} entries")
    print()

    vmax = D.bit_length() - 1
    found_s2 = found_s2p = False
    for v in range(vmax, 33, -1):
        thr_ok = lambda x: x * (1 << v) < D
        heads = [x for x in range(1, 1 + D // (1 << v)) if x % 2 == 1
                 and thr_ok(x) and gcd(x, D) == 1]
        # partition the heads into <2>-cosets, recording relative offsets
        classes = []                       # list of dicts {head: rel offset}
        for x in heads:
            placed = False
            for cl in classes:
                base = next(iter(cl))
                m = dlog2((x * pow(base, -1, D)) % D, s, table)
                if m is not None:
                    cl[x] = (cl[base] + m) % P
                    placed = True
                    break
            if not placed:
                classes.append({x: 0})
        print(f"v={v}: {len(heads)} heads {heads}")
        print(f"       partitioned into {len(classes)} coset classes:"
              f" {[sorted(c) for c in classes]}")

        for cl in classes:
            # zone status of every offset within RHO of each head
            zone2 = {}
            for x, off in cl.items():
                y = x
                for d in range(0, RHO + 2):
                    zone2[(off + d) % P] = y not in cover
                    y = (2 * y) % D
                y = x
                for d in range(0, RHO + 2):
                    zone2[(off - d) % P] = y not in cover
                    y = (y * inv2) % D
            headoffs = sorted(off for off in cl.values())
            worst2 = worst2p = None
            for W in range(1, RHO + 1):
                # exact M: starts s in [t-W+1, t] for each head t, deduped,
                # keeping those whose whole window is Zone II
                starts = set()
                for t in headoffs:
                    for st in range(t - W + 1, t + 1):
                        if all(zone2.get((st + i) % P, False)
                               for i in range(W)):
                            starts.add(st % P)
                m = len(starts)
                b2 = min(P, -(-P * W // (1 << v)))
                b2p = min(P, W * (-(-P // (1 << v))))
                if m > b2 and (worst2 is None or m - b2 > worst2[2]):
                    worst2 = (W, m, m - b2, b2)
                if m > b2p and (worst2p is None or m - b2p > worst2p[2]):
                    worst2p = (W, m, m - b2p, b2p)
            zc = sum(1 for x in cl if x not in cover)
            print(f"       class {sorted(cl)}: {zc} of {len(cl)} heads in"
                  f" Zone II; ceil(P/2^v) = {-(-P // (1 << v))}")
            if worst2:
                found_s2 = True
                print(f"          S2  VIOLATED: W={worst2[0]} M={worst2[1]}"
                      f" > bound {worst2[3]}   (margin {worst2[2]})")
            else:
                print("          S2  holds on every W = 1..rho")
            if worst2p:
                found_s2p = True
                print(f"          S2' VIOLATED: W={worst2p[0]} M={worst2p[1]}"
                      f" > bound {worst2p[3]}   (margin {worst2p[2]})")
            else:
                print("          S2' holds on every W = 1..rho")
        print()

    # exit-determining decision: this probe's claim is that BOTH the posed S2
    # bound and the repaired S2' candidate are violated at deep rung-5 cells
    print(f"exit decision: S2 violated = {found_s2}, S2' violated = {found_s2p}")
    return 0 if (found_s2 and found_s2p) else 1


if __name__ == '__main__':
    sys.exit(main())
