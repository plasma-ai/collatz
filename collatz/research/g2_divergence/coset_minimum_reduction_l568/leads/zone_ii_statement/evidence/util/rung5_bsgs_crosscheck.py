"""Independent BSGS cross-check of the rung-5 deep-threshold cells.

Shares no code with rung5_exact_deep.py and reaches the same cells by a
different route:

  * class membership by COMPLETE baby-step/giant-step: a found dlog is
    verified by pow(2, t, D) == z (a certificate); a not-found verdict is
    rigorous because the giant sweep covers every exponent in [0, P);
  * Zone status by orbit walk against the raw anchor VALUES;
  * M_{k,j}(v,W) exactly, as a set of absolute window starts, for
      class [7, 21]           at v=36 (M(63) = 126: S2 and its repair dead)
      class [13, 23]          at v=36 (mixed: one Zone-I head; M(62) = 62,
                                       S2 dead, the repair attained)
      class [11,19,33,57,99]  at v=34 (M(63) = 315: S2 and its repair dead)
  * the identity M(W) = W * N^II for every W = 1..rho at these classes;
  * consistency with the four-rung certificate cell (class [7]: M(2) = 2
    at v=37 against bound 1).

Stdlib only.  Exit 0 iff all checks pass.  Expected runtime: about one
minute.  Writes nothing.
"""

import sys
from math import gcd, isqrt

D = 1738366812781          # |2^46 - 3^29|, factored 39409 * 44110909
P = 36215055468            # ord_D(2), certified in resolve_verify.py
RHO = 63
K5 = 29
A4 = 27                    # A_{k-1} for the mediant translate shift

FAILURES = []


def check(label, ok):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)
    return ok


# ---- raw anchor values (Q_5, gamma < 29, eta = +-1, + mediant translate) ----
Q5 = [1, 5, 13, 139, 7153, 5077565]
vals = set()
for q in Q5:
    assert gcd(q, D) == 1
    t = q % D
    for _ in range(K5):
        vals.add(t)
        vals.add(D - t)
        t = t * 3 % D
shift = pow(2, -A4, D)     # step (19,12) = s_3, so the translate is present
vals |= {v * shift % D for v in set(vals)}
check(f"anchor value census is 662 (matches both inherited passes)",
      len(vals) == 662)

# ---- complete BSGS ----
m = isqrt(P - 1) + 1
check(f"BSGS step m={m} covers [0,P): m*m >= P", m * m >= P)
baby = {}
y = 1
for i in range(m):
    baby.setdefault(y, i)
    y = y * 2 % D
giant = pow(2, -m, D)


def dlog(z):
    """Exact dlog base 2 mod D, or None (rigorously: z not in <2>)."""
    w = z % D
    for j in range(m + 1):
        i = baby.get(w)
        if i is not None:
            t = (j * m + i) % P
            assert pow(2, t, D) == z % D      # certificate
            return t
        w = w * giant % D
    return None


def zone_hits(x, radius):
    """Relative offsets s in [-radius, radius] with x*2^s an anchor value."""
    hits = []
    y = x * pow(2, -radius, D) % D
    for s in range(-radius, radius + 1):
        if y in vals:
            hits.append(s)
        y = y * 2 % D
    return hits


def exact_M(base, cands, v, radius_extra):
    """Partition cands by <2>-membership relative to base; return
    (class_heads, per-head zone flags, dict W -> exact M for the class)."""
    heads = [(base, 0)]
    for c in cands:
        if c == base:
            continue
        t = dlog(c * pow(base, -1, D) % D)
        if t is not None:
            heads.append((c, t if t <= P - t else t - P))
    zone2 = {}
    hitmap = {}
    for h, rel in heads:
        hits = zone_hits(h, RHO + radius_extra)
        hitmap[h] = set(hits)
        zone2[h] = not any(abs(s) <= RHO for s in hits)
    Ms = {}
    for W in range(1, RHO + 1):
        starts = set()
        for h, rel in heads:
            for e in range(-(W - 1), 1):
                # window [e, e+W-1] around l(h): all Zone II iff no anchor
                # hit in [e - RHO, e + W - 1 + RHO]
                if any(e - RHO <= s <= e + W - 1 + RHO for s in hitmap[h]):
                    continue
                starts.add((rel + e) % P)
        Ms[W] = len(starts)
    return heads, zone2, Ms


def s2_bound(v, W):
    return min(P, -(-(P * W) // (1 << v)))


def s2p_bound(v, W):
    return min(P, W * (-(-P // (1 << v))))


# ---- v=36: candidates are the odd x with 2^36 x < D  (x <= 25) ----
cand36 = [x for x in range(1, 26, 2) if (x << 36) < D]
check("v=36 candidate heads are the 13 odd values 1..25",
      cand36 == [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25])

print("class of 7 at v=36:")
heads, z2, Ms = exact_M(7, cand36, 36, RHO)
check("  class [7, 21] (21 = 7*3 with 3 in <2>; the other 11 candidates "
      "rigorously not in this coset)",
      sorted(h for h, _ in heads) == [7, 21])
check("  both heads Zone II", all(z2.values()))
check("  M(63) = 126 exactly (= W * N^II with N^II = 2)", Ms[63] == 126)
check("  S2 dead: 126 > min(P, ceil(63P/2^36)) = 34",
      Ms[63] > s2_bound(36, 63) == 34)
check("  S2' (repair) dead: 126 > 63*ceil(P/2^36) = 63",
      Ms[63] > s2p_bound(36, 63) == 63)
check("  identity M(W) = W * N^II for every W = 1..63",
      all(Ms[W] == W * 2 for W in range(1, 64)))

print("class of 13 at v=36 (mixed):")
heads, z2, Ms = exact_M(13, cand36, 36, RHO)
check("  class [13, 23]", sorted(h for h, _ in heads) == [13, 23])
n2 = sum(z2.values())
check("  exactly 1 of 2 heads Zone II", n2 == 1)
check("  M(62) = 62 exactly; S2 dead: 62 > bound 33",
      Ms[62] == 62 and Ms[62] > s2_bound(36, 62) == 33)
check("  S2' attained, not violated, at every W (Zone-I head contributes 0)",
      all(Ms[W] <= s2p_bound(36, W) for W in range(1, 64)))
check("  identity M(W) = W * N^II for every W = 1..63",
      all(Ms[W] == W * n2 for W in range(1, 64)))

# ---- v=34: candidates are the odd x with 2^34 x < D  (x <= 101) ----
cand34 = [x for x in range(1, 102, 2) if (x << 34) < D]
check("v=34 candidate heads are the 51 odd values 1..101", len(cand34) == 51)

print("class of 11 at v=34:")
heads, z2, Ms = exact_M(11, cand34, 34, RHO)
check("  class [11, 19, 33, 57, 99]",
      sorted(h for h, _ in heads) == [11, 19, 33, 57, 99])
check("  all 5 heads Zone II", all(z2.values()))
check("  M(63) = 315 exactly (= 63 * 5)", Ms[63] == 315)
check("  S2 dead: 315 > min(P, ceil(63P/2^34)) = 133",
      Ms[63] > s2_bound(34, 63) == 133)
check("  S2' (repair) dead: 315 > 63*ceil(P/2^34) = 189",
      Ms[63] > s2p_bound(34, 63) == 189)
check("  identity M(W) = W * N^II for every W = 1..63",
      all(Ms[W] == W * 5 for W in range(1, 64)))

# ---- consistency with the W=2 certificate at v=37 ----
print("class of 7 at v=37 (the certificate's cell):")
cand37 = [x for x in range(1, 13, 2) if (x << 37) < D]
heads, z2, Ms = exact_M(7, cand37, 37, RHO)
check("  class [7] alone among v=37 candidates",
      sorted(h for h, _ in heads) == [7])
check("  M(2) = 2 exactly, matching the certificate's M >= 2 at bound 1",
      Ms[2] == 2 and s2_bound(37, 2) == 1)

print()
if FAILURES:
    print(f"RUNG5 BSGS CROSSCHECK: {len(FAILURES)} FAILURES")
    for f_ in FAILURES:
        print(f"  - {f_}")
    sys.exit(1)
print("RUNG5 BSGS CROSSCHECK: ALL CHECKS PASS")
sys.exit(0)
