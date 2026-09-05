#!/usr/bin/env python3
"""CONVERGE 4.3 attack leg: band rigidity at the zero-entropy endpoint.

ATTRIBUTION FIRST.  The rigidity itself is NOT new: L320(c) (tier 0, wall/strips)
already records "WIDTH = L3: the boundary stratum is exactly the mechanical
(Sturmian) words of slope 1/L3 -- per phase a representative always exists and is
a.e. unique".  This script re-derives it as a self-contained exact certificate
because it is the hinge of the composition below, and cites it, never claims it.

RE-DERIVED (= L320(c)).  Let w be a binary word whose relative multiplier
a(t) = 3^{O(t)}/2^t stays in the band (1/3, 1] for every t <= L.  Then at every
step EXACTLY ONE letter is admissible, so w is determined by its starting
position: it is the mechanical word of slope 1/log2 3 at the intercept fixed by
a(0), i.e. exactly L261 THEOREM Z's certified adversary family (whose intercept
variation Theorem Z absorbs by its phase quantifier).

Proof (exact, no logarithms): with a(t) in (1/3, 1],
  - a 1 is admissible iff (3/2) a(t) <= 1 iff a(t) <= 2/3;
  - a 0 is admissible iff a(t)/2 > 1/3 iff a(t) > 2/3.
The two conditions partition the band at 2/3, so exactly one letter is legal.

CONSEQUENCE.  A clause-(iii) countermodel cannot dodge Theorem Z by choosing a
different thin-funding pad: keeping the odd steps inside a multiplicative band of
width <= 3 FORCES the mechanical word.  Escaping Theorem Z requires excursions
deeper than a factor 3 below the running high-water mark, and every such
excursion spends altitude, which L326's global cap prices at
#{odd j < N : A(j) <= theta} <= 5 theta x_r p^{1/9}.

THE CONTRIBUTION is the composition, not the rigidity: L320(c) + L261 THEOREM Z
says the Z-exposure of the L326-compatible fence family is STRUCTURAL, not a
choice of pad.  Widening the band past L3 to buy entropy is L320(d)'s regime
(h(B) >= (2B - L3)/L3 on (L3/2, 1]) and costs altitude, which the graded bound
prices.

Exit 0 iff the partition is exact and the forced word is the mechanical word.
"""
import argparse, json, sys
from fractions import Fraction as F


def forced_word(a0, L):
    """The unique word keeping a(t) in (1/3, 1]; None if a0 is out of band."""
    if not (F(1, 3) < a0 <= 1):
        return None, None
    w, a, both, none = [], a0, 0, 0
    for _ in range(L):
        one_ok = a * F(3, 2) <= 1
        zero_ok = a / 2 > F(1, 3)
        if one_ok and zero_ok:
            both += 1
        if not one_ok and not zero_ok:
            none += 1
        if one_ok:
            w.append(1); a *= F(3, 2)
        else:
            w.append(0); a /= 2
        if not (F(1, 3) < a <= 1):
            return w, ("LEFT THE BAND", len(w))
    return w, (both, none)


def mechanical_prefix(L):
    """u_t = e(t+1) - e(t), e(t) = max{a : 3^a <= 2^t} -- the a(0) = 1 case."""
    out, e = [], 0
    for t in range(L):
        nxt = e
        while 3 ** (nxt + 1) <= 2 ** (t + 1):
            nxt += 1
        out.append(nxt - e)
        e = nxt
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--length", type=int, default=2000)
    ap.add_argument("--intercepts", type=int, default=40)
    a = ap.parse_args()
    checks = []

    def rec(tag, ok, msg):
        checks.append((tag, bool(ok), msg))
        print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {msg}")

    # R1 the partition is exact: never both letters legal, never neither
    amb, dead, left = 0, 0, 0
    for i in range(1, a.intercepts + 1):
        a0 = F(1, 3) + F(2, 3) * F(i, a.intercepts)      # sweeps (1/3, 1]
        w, info = forced_word(a0, a.length)
        if info and info[0] == "LEFT THE BAND":
            left += 1
        else:
            amb += info[0]; dead += info[1]
    rec("R1 exactly one admissible letter at every step",
        amb == 0 and dead == 0 and left == 0,
        f"{a.intercepts} intercepts sweeping (1/3, 1] x {a.length} steps: "
        f"{amb} positions with both letters legal, {dead} with neither, "
        f"{left} words that left the band -- the band partitions at a = 2/3")

    # R2 the a(0) = 1 case IS the canonical mechanical word
    w1, _ = forced_word(F(1), a.length)
    mech = mechanical_prefix(a.length)
    rec("R2 the forced word at a(0)=1 is the canonical mechanical word",
        w1 == mech,
        f"forced word == u_t = e(t+1)-e(t) for all {a.length} letters "
        f"(ones: {sum(mech)}, density {sum(mech)/a.length:.6f}, "
        f"1/log2 3 = 0.630930)")

    # R3 runs are bounded by 2 and the word is never eventually periodic-ish
    #    (bounded runs is what keeps a pad's D3 scores negative)
    from collections import Counter
    runs, cur = Counter(), 0
    for b in w1:
        if b:
            cur += 1
        elif cur:
            runs[cur] += 1; cur = 0
    rec("R3 forced word has runs bounded by 2", max(runs) <= 2,
        f"1-run length census over {a.length} letters: {dict(runs)} -- so a "
        f"band-<=3 pad automatically has shallow depths (which is why the slow "
        f"model's pad keeps D3(s_m) = 0), and no choice of pad avoids this")

    # R4 widening the band past 3 is exactly where choice appears
    widths = {}
    for num, den in ((3, 1), (4, 1), (6, 1), (9, 1)):
        lo = F(den, num)
        a, cnt = F(1), 0
        # count positions with a genuine binary choice inside band (lo, 1]
        aa = F(1)
        for _ in range(200):
            one_ok = aa * F(3, 2) <= 1
            zero_ok = aa / 2 > lo
            if one_ok and zero_ok:
                cnt += 1
            aa = aa * F(3, 2) if one_ok else aa / 2
        widths[f"{num}/{den}"] = cnt
    rec("R4 choice appears only above band width 3", widths["3/1"] == 0
        and widths["4/1"] > 0,
        f"free positions on the greedy path over 200 steps, by band width: "
        f"{widths} -- zero at multiplicative width 3 = 2^L3 (L320(c)'s rigid "
        f"boundary stratum) and positive above (L320(d)'s regime)")

    npass = sum(1 for _, o, _ in checks if o)
    print(json.dumps(dict(checks_passed=npass, checks_total=len(checks),
                          all_pass=npass == len(checks)), indent=2))
    return 0 if npass == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
