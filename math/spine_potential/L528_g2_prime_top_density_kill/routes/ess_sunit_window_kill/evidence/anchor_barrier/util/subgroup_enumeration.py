#!/usr/bin/env python3
"""Anchor-barrier leg 1: exact subgroup enumeration at every enumerable rung.

The route's finiteness conclusion is proved only for windows anchored at
t = 0 (offsets 3^b 2^t <= 2^c B D).  Because 2^t mod D is periodic, letting
the anchor t_0 range freely over all heights makes the reachable residue
set the whole subgroup H = <2,3> mod D, so

  an event with representative y is reachable by SOME translated window
  <=>  sigma*y*D' in H  for some sigma in {+-1}.

This driver decides that membership exactly, by enumerating H, at every
rung whose conductor is small enough to enumerate (D <= 6,000,000, i.e.
K <= 17), and asserts the pre-registered findings it recomputes: the
unbounded-anchor minimum representative is 1,1,1,1,13 at K = 3,5,7,12,17
while bits(D) grows 3,4,8,13,23.  The minimum does not grow with D.
Expected runtime: under twenty seconds.
"""
import sys
from math import gcd

EXPECTED = {3: 1, 5: 1, 7: 1, 12: 1, 17: 13}
LIMIT = 6_000_000  # enumerate H only when D <= LIMIT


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


print(f"{'K':>6} {'bits(D)':>8} {'D':>10} {'|H|':>9} {'idx':>6} "
      f"{'min y over ALL anchors':>23} {'y=1 reachable?':>16}")
rows = []
prev = None
for a, k in spine(400):
    d = abs((1 << a) - 3**k)
    if prev is None:
        prev = (a, k, d)
        continue
    ap, kp, dp = prev
    prev = (a, k, d)
    if d > LIMIT:
        break
    # enumerate H = <2,3> mod d
    H = {1 % d}
    frontier = [1 % d]
    while frontier:
        x = frontier.pop()
        for g in (2, 3):
            z = x * g % d
            if z not in H:
                H.add(z)
                frontier.append(z)
    # event y satisfies  y*dp = sigma*3^b*2^t mod d, so sigma*y*dp in H.
    best = None
    one = False
    for y in range(1, d):
        if (y * dp) % d in H or ((-y * dp) % d) in H:
            best = y
            one = (y == 1)
            break
    phi_units = sum(1 for u in range(1, d) if gcd(u, d) == 1)
    idx = phi_units // len(H) if len(H) else 0
    print(f"{k:>6} {d.bit_length():>8} {d:>10} {len(H):>9} {idx:>6} "
          f"{best:>23} {str(one):>16}")
    rows.append((k, d, len(H), idx, best, one))

print()
found = {r[0]: r[4] for r in rows}
if found != EXPECTED:
    print(f"ANCHOR BARRIER ENUMERATION FAILED: minima {found} differ from the "
          f"pre-registered {EXPECTED}", file=sys.stderr)
    sys.exit(1)
bits_span = (rows[0][1].bit_length(), rows[-1][1].bit_length())
print(f"rungs tested: {len(rows)} (K = {sorted(found)}); unbounded-anchor "
      f"minima {[found[k] for k in sorted(found)]}; bits(D) grows "
      f"{bits_span[0]} -> {bits_span[1]}")
print("ANCHOR BARRIER (ENUMERATION): at every enumerable rung the minimal "
      "representative over UNBOUNDED anchors is <= 13 and does not grow with "
      "D; at K = 3,5,7,12 it is 1, so the route's finiteness conclusion "
      "fails outright for translated windows there. The initial anchor is "
      "load-bearing.")
sys.exit(0)
