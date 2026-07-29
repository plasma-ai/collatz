"""The cofactor law on the anchor stream: gcd(m, m') divides the carry.

Claim (mine, two lines from THEOREM U, tier 0):
  Write consecutive anchor mantissas m -> m' and the ratio m'/m = b/a in lowest
  terms (a, b odd, coprime), so a | m, b | m', and the COFACTOR s := m/a = m'/b.
  THEOREM U  m' 2^{d'+g} = 3^d m + (2^g - 1)  becomes, after substituting
  m = a s and m' = b s,

        s * ( b 2^{d'+g} - a 3^d ) = 2^g - 1 ,

  hence  s | 2^g - 1  and  s <= 2^g - 1 < 2^g,  i.e.  g > log2 s.
  And s IS the gcd: a = m/gcd(m, m') and b = m'/gcd(m, m'), so s = gcd(m, m').
  The law is therefore:   gcd(m_n, m_{n+1})  divides  2^{g_n} - 1.

Consequences checked here:
  (a) the identity and the divisibility, on every anchor hop of every seed;
  (b) equal mantissa (m' = m) is the case a = b = 1, s = m, so
      m | 2^g - 1 and g > log2 m -- FRESHNESS IS QUANTIFIED: the anchor stream
      can freeze a mantissa only at a hop whose gap exceeds log2 of it;
  (c) with all gaps 1, equal mantissa forces m = 1 and 2^{d'+1} = 3^d + 1,
      whose only positive solution is d = d' = 1 (the trivial cycle), because
      v_2(3^d + 1) is 1 for even d and 2 for odd d -- never more.
Mutation controls: the carry sign reversed, and s | 2^g + 1 instead.
Exact integers only.
"""

from __future__ import annotations

import json
import sys
from math import gcd


def v(x: int) -> int:
    return (x + 1 & -(x + 1)).bit_length() - 1


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(n: int, tail: int = 8) -> list[int]:
    xs = [n]
    while xs[-1] != 1:
        xs.append(step(xs[-1]))
    return xs + [2, 1] * tail


def main() -> int:
    ok = {k: True for k in ("identity", "divisibility", "gap_exceeds_log2_s",
                            "equal_mantissa_is_s_eq_m", "v2_3d_plus_1_in_12",
                            "cofactor_is_the_gcd")}
    counts = {"hops": 0, "equal_mantissa_hops": 0, "s_gt_1_hops": 0, "g1_hops": 0}
    fires = {"carry_sign_reversed": False, "s_divides_2g_plus_1": False}
    examples = {"equal_mantissa": [], "largest_s": None}
    for n in range(1, 4000):
        xs = orbit(n)
        L = len(xs)
        ancs = [r for r in range(L) if v(xs[r]) >= 1 and (r == 0 or v(xs[r - 1]) == 0)]
        for r, rp in zip(ancs, ancs[1:]):
            d, dp = v(xs[r]), v(xs[rp])
            if rp + dp >= L:
                continue
            g = rp - (r + d)
            m, mp = (xs[r] + 1) >> d, (xs[rp] + 1) >> dp
            gg = gcd(m, mp)
            a, b = m // gg, mp // gg      # m'/m = b/a in lowest terms
            s = m // a
            counts["hops"] += 1
            ok["cofactor_is_the_gcd"] &= s == gg == gcd(m, mp)
            ok["identity"] &= s * (b * 2 ** (dp + g) - a * 3**d) == 2**g - 1
            ok["divisibility"] &= (2**g - 1) % s == 0
            ok["gap_exceeds_log2_s"] &= 2**g > s
            if s > 1:
                counts["s_gt_1_hops"] += 1
                if examples["largest_s"] is None or s > examples["largest_s"][0]:
                    examples["largest_s"] = [s, {"anchor": xs[r], "d": d, "m": m,
                                                 "g": g, "next": xs[rp], "m_next": mp,
                                                 "a": a, "b": b, "two_g_minus_1": 2**g - 1}]
            if m == mp:
                counts["equal_mantissa_hops"] += 1
                ok["equal_mantissa_is_s_eq_m"] &= a == 1 and b == 1 and s == m and (2**g - 1) % m == 0
                if len(examples["equal_mantissa"]) < 6:
                    examples["equal_mantissa"].append(
                        {"anchor": xs[r], "d": d, "m": m, "g": g, "next": xs[rp],
                         "two_g_minus_1": 2**g - 1}
                    )
            if g == 1:
                counts["g1_hops"] += 1
                # (c): with g = 1, s | 1 so s = 1; equal mantissa would force m = 1
                ok["equal_mantissa_is_s_eq_m"] &= s == 1
            # mutations
            fires["carry_sign_reversed"] |= s * (b * 2 ** (dp + g) - a * 3**d) != -(2**g - 1)
            fires["s_divides_2g_plus_1"] |= (2**g + 1) % s != 0 if s > 1 else False
    # (c)'s arithmetic core: v_2(3^d + 1) is 1 (d even) or 2 (d odd), never more
    for d in range(0, 400):
        w = v(3**d)  # v_2(3^d + 1)
        ok["v2_3d_plus_1_in_12"] &= w == (2 if d % 2 else 1)
    # and hence 2^k = 3^d + 1 only at (k, d) in {(1, 0), (2, 1)}
    sols = [(d, v(3**d)) for d in range(0, 400) if 2 ** v(3**d) == 3**d + 1]
    out = {"checks": ok, "counts": counts, "mutations_that_fire": fires,
           "examples": examples, "two_pow_k_eq_three_pow_d_plus_one": sols}
    print(json.dumps(out, indent=2, sort_keys=True))
    bad = [k for k, ok_ in ok.items() if not ok_]
    if bad:
        print("FAILED:", bad)
        return 1
    if not all(fires.values()):
        print("NOTE: mutations not firing on this domain:",
              [k for k, f in fires.items() if not f])
    print("COFACTOR-LAW CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
