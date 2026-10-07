#!/usr/bin/env python3
"""Independent reviewer legs for L594 (refutation review, cycle 3).

Structurally distinct from the author's evidence program:

  census    walks every orbit of the author's stated census corpus with the
            ACCELERATED anchor-to-anchor hop map (x -> d = v2(x+1),
            m = (x+1)/2^d, y = 3^d m - 1, g = v2(y), x' = y/2^g), never
            materialising the T-orbit or a parity list, and checks THEOREM U,
            the cofactor law gcd(m, m') | 2^g - 1, coprimality on every g = 1
            hop, and the wrong-divisor control gcd | 2^g + 1 per hop.  It
            recounts the anchor hops and the regime/exit classification the
            statement and driver pin.
  witness   rebuilds the per-window family (d = 6, 10, 20, 40, 80) and the
            near-critical staircase (depths 3, 5, 8, ..., d_{i+1} =
            ceil(d_i log2 3), eight hops) by BACKWARD 3-adic CRT on the last
            mantissa (the author's route is a forward 2-adic parity lift),
            replays each seed under plain T, re-reads the anchors and asserts
            g = 1, the landing depths, and m_{i+1} < m_i < 4 m_{i+1} on every
            hop.
  bracket   exhaustive algebraic sweep: for d = 1..60 and the first 200 odd
            m' with 2^{d'+1} m' == 1 (mod 3^d), at d' = ceil(d log2 3) the
            bracket m' < m < 4 m' holds; the mutation controls d' = ceil + 1
            (upper side) and d' = ceil - 2 (lower side, d >= 3) must fail.
  regime    for every g = 1 hop with d <= 40 and odd m <= 4001, with
            c = ceil(d log2 3): d' >= c forces m' < m, d' = c - 1
            gives m' <= m < 2 m' + 1 (such hops occur), and d' <= c - 2 forces
            m' > m.  So at g = 1 the regime (m' <= m) is exactly d' >= c - 1:
            wider than the witness families' landing depth d' = c, which is
            where the statement claims its bracket.

Every verdict is an exact integer comparison.  Run from any directory:

    python3 independent_check.py            # all legs, seconds
    python3 independent_check.py --skip-census

Exit 0 iff every leg is green.
"""

from __future__ import annotations

import sys
from math import gcd


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def ceil_dl3(d: int) -> int:
    """Least k with 2^k >= 3^d (never equal for d >= 1)."""
    p = 3 ** d
    k = p.bit_length() - 1
    while (1 << k) < p:
        k += 1
    return k


# ----------------------------------------------------------------- census leg
def corpus() -> list[int]:
    seeds = set(range(1, 100_000))
    seeds |= {27, 703, 26_623, 908_577_341, 670_617_279, 2**20 - 1, 2**20 - 3,
              2**20 - 5, 2**24 - 3, 2**24 - 5, 2**31 - 1, 2**61 - 1, 2**89 - 1,
              2**101 - 1, 2**127 - 1, 46_856_990_301_342_269}
    for n in range(2, 201):
        for off in (1, 3, 5):
            s = 2**n - off
            if s >= 1 and s & 1:
                seeds.add(s)
    return sorted(seeds)


def census() -> bool:
    seeds = corpus()
    hops = g1_hops = viol_u = viol_cof = viol_coprime = 0
    exits = cls_g2 = cls_joint = cls_bank = 0
    wrong_div_fires = gcd_gt1 = wrong_div_silent_on_gcd_gt1 = 0
    for seed in seeds:
        x = seed
        while not x & 1:                 # opening even segment: no block
            x >>= 1
        while x != 1:                    # anchor at x; hop to next anchor
            d = v2(x + 1)
            m = (x + 1) >> d
            y = 3 ** d * m - 1
            g = v2(y)
            xn = y >> g
            dn = v2(xn + 1)
            mn = (xn + 1) >> dn
            hops += 1
            c = (1 << g) - 1
            if mn << (dn + g) != 3 ** d * m + c:
                viol_u += 1
            s = gcd(m, mn)
            if c % s:
                viol_cof += 1
            if s > 1:
                gcd_gt1 += 1
                if ((1 << g) + 1) % s:
                    wrong_div_fires += 1
                else:
                    wrong_div_silent_on_gcd_gt1 += 1
            if g == 1:
                g1_hops += 1
                if s != 1:
                    viol_coprime += 1
            if not (g == 1 and mn <= m):
                exits += 1
                up = mn > m
                if g >= 2 and up:
                    cls_joint += 1
                elif g >= 2:
                    cls_g2 += 1
                else:
                    cls_bank += 1
            x = xn
    print(f"census: seeds={len(seeds)} anchor_hops={hops} g1_hops={g1_hops}")
    print(f"  THEOREM U violations={viol_u} cofactor violations={viol_cof} "
          f"g=1 non-coprime={viol_coprime}")
    print(f"  generalized exits={exits} g>=2 only={cls_g2} joint={cls_joint} "
          f"bank-increase g=1={cls_bank}")
    print(f"  gcd>1 hops={gcd_gt1} wrong-divisor fires={wrong_div_fires} "
          f"silent={wrong_div_silent_on_gcd_gt1}")
    ok = (len(seeds) == 100_554 and hops == 1_888_645 and viol_u == 0
          and viol_cof == 0 and viol_coprime == 0 and exits == 1_354_874
          and cls_g2 == 790_842 and cls_joint == 197_827
          and cls_bank == 366_205 and wrong_div_fires > 0
          and wrong_div_silent_on_gcd_gt1 == 0)
    print("census", "GREEN" if ok else "RED")
    return ok


# ---------------------------------------------------------------- witness leg
def backward_seed(depths: list[int]) -> int:
    """Seed whose first len(depths) anchors have these depths, every gap 1.

    Hop i (gap 1): 2^{d_{i+1}+1} m_{i+1} = 3^{d_i} m_i + 1.  Solve for the
    last mantissa m_k modulo 3^{D}, D = sum(d_0..d_{k-1}), by lifting the
    integrality of m_{k-1}, ..., m_0 one 3-power at a time; then choose the
    odd representative and push backward.
    """
    k = len(depths) - 1
    # residue of m_1 modulo 3^{d_0} making m_0 integral, then lift
    mod = 1
    res = 0                       # m_{i} == res (mod mod), starting at i = 0
    for i in range(k):
        e = depths[i + 1] + 1
        # m_i = (2^e m_{i+1} - 1)/3^{d_i};  need m_i == res (mod mod)
        new_mod = mod * 3 ** depths[i]
        res = ((res * 3 ** depths[i] + 1) * pow(2, -e, new_mod)) % new_mod
        mod = new_mod
    mk = res if res & 1 else res + mod      # odd representative (mod is odd)
    ms = [mk]
    for i in range(k - 1, -1, -1):
        num = (1 << (depths[i + 1] + 1)) * ms[0] - 1
        assert num % 3 ** depths[i] == 0
        ms.insert(0, num // 3 ** depths[i])
    assert all(m & 1 for m in ms)
    return (1 << depths[0]) * ms[0] - 1


def replay_anchors(seed: int, count: int) -> list[tuple[int, int, int]]:
    """(depth, mantissa, gap-to-next) for the first `count` anchors, read from
    the plain T-orbit of an odd seed."""
    out = []
    x = seed
    t = 0
    xs = [x]
    while len(out) < count:
        # run of odd steps from an anchor
        assert x & 1
        d = v2(x + 1)
        m = (x + 1) >> d
        run = 0
        while x & 1:
            x = T(x)
            run += 1
        assert run == d
        g = 0
        while not x & 1:
            x = T(x)
            g += 1
        out.append((d, m, g))
    return out


def witness() -> bool:
    ok = True
    fams = {f"per_window_d{d}": [d, ceil_dl3(d)] for d in (6, 10, 20, 40, 80)}
    stair = [3]
    for _ in range(8):
        stair.append(ceil_dl3(stair[-1]))
    fams["staircase"] = stair
    for name, depths in fams.items():
        seed = backward_seed(depths)
        rows = replay_anchors(seed, len(depths))
        for i in range(len(depths) - 1):
            d, m, g = rows[i]
            dn, mn, _ = rows[i + 1]
            good = (d == depths[i] and dn == depths[i + 1] and g == 1
                    and mn << (dn + 1) == 3 ** d * m + 1
                    and gcd(m, mn) == 1 and mn < m < 4 * mn)
            ok &= good
            if not good:
                print(f"  FAIL {name} hop {i}: {rows[i]} -> {rows[i + 1]}")
        print(f"witness {name}: depths={depths} seed_bits={seed.bit_length()} "
              f"bank_bits={[r[1].bit_length() for r in rows]} "
              f"{'ok' if ok else 'FAIL'}")
    print("witness", "GREEN" if ok else "RED")
    return ok


# ---------------------------------------------------------------- bracket leg
def bracket() -> bool:
    ok = True
    upper_mut_fail = lower_mut_fail = 0
    upper_mut_n = lower_mut_n = 0
    for d in range(1, 61):
        P = 3 ** d
        for dp, kind in ((ceil_dl3(d), "true"), (ceil_dl3(d) + 1, "upper"),
                         (ceil_dl3(d) - 2, "lower")):
            if dp < 1:
                continue
            r = pow(2, -(dp + 1), P)            # m' == r (mod 3^d)
            cnt = 0
            mp = r if r & 1 else r + P
            while cnt < 200:
                m = ((mp << (dp + 1)) - 1) // P
                assert m * P == (mp << (dp + 1)) - 1 and m & 1
                holds = mp < m < 4 * mp
                if kind == "true":
                    ok &= holds
                elif kind == "upper":
                    upper_mut_n += 1
                    upper_mut_fail += not (m < 4 * mp)
                else:
                    if d >= 3:
                        lower_mut_n += 1
                        lower_mut_fail += not (mp < m)
                cnt += 1
                mp += 2 * P
    print(f"bracket: true side holds on all; upper mutation fails "
          f"{upper_mut_fail}/{upper_mut_n}; lower mutation fails "
          f"{lower_mut_fail}/{lower_mut_n}")
    ok &= upper_mut_fail == upper_mut_n and lower_mut_fail == lower_mut_n
    print("bracket", "GREEN" if ok else "RED")
    return ok


# ----------------------------------------------------------------- regime leg
def regime() -> bool:
    ok = True
    n = mid_down = mid_up = 0
    for d in range(1, 41):
        P = 3 ** d
        c = ceil_dl3(d)
        for m in range(1, 4002, 2):
            y = P * m + 1                       # g = 1 iff v2(P m + 1) >= 2
            if y & 3:
                continue
            dp = v2(y) - 1
            mp = y >> (dp + 1)
            n += 1
            if dp >= c:
                ok &= mp < m
            elif dp <= c - 2:
                ok &= mp > m
            else:
                mid_down += mp <= m < 2 * mp + 1
                mid_up += not (mp <= m < 2 * mp + 1)
    ok &= mid_down > 0 and mid_up == 0
    print(f"regime: {n} g=1 hops checked; at d' = c - 1: {mid_down} with "
          f"m' <= m < 2m'+1, {mid_up} otherwise")
    print("regime", "GREEN" if ok else "RED")
    return ok


def main() -> int:
    ok = True
    if "--skip-census" not in sys.argv:
        ok &= census()
    ok &= witness()
    ok &= bracket()
    ok &= regime()
    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
