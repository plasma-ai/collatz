#!/usr/bin/env python3
"""V8 original attack on L89 -- CLEANED companion to attack_L89_fix2.py.

Independent legs beyond the filed evidence:

1. UPPER Collatz-Wielandt certificate for rho(T_sigma*): my own
   implementation; upper max(Tv/v) <= 191/250 AND lower
   superseded by attack_L89_fix2.py's trace certificates)
   that the quoted 191/250 has real slack.
2. (removed -- naive min-ratio lower bound cannot separate on reducible T;
   LOWER bound min_i (Tw)_i/w_i > 191/250 -- proving sigma* is the
   unique schedule certifiable at 191/250 (the filed sweep only
   compares upper bounds).
3. CAP CONSTANT independent: C0/(59/250)^2 from my own vector; must
   be <= 907. Report exact value.
4. CENSUS MARGIN STABILITY: frontier margins 9/4, 4, 16 at
   y in {907, 5000, 20000}: counts must be monotone in margin and
   N_lb <= y at all; report whether counts stabilize (corroborates
   near-completeness at small y without claiming it).
5. RIGIDITY at k = 6, 7 (beyond evidence's k <= 5), both signs; and
   independent recompute of both integer-power decimals.
6. STRUCTURE: under sigma* the odd-chain length is <= 2
   (1 -> 4 -> 0 dead; 7 -> 2 unavailable), so the minimum element
   size is (2*(2*907+1)/3+1)/3 = 1211/3; verify by deep census that
   no element is smaller.

Exit 0 iff the attack fails to kill.
"""

import sys
from fractions import Fraction

LAM = Fraction(191, 250)
ROOT = Fraction(907)


def lifts(a, k, eps):
    m = 3 ** k
    c = (2 * a - eps) % m
    assert c % 3 == 0
    return [(c // 3 + j * 3 ** (k - 1)) % m for j in range(3)]


def t_apply(v, sigma):
    w = [Fraction(0)] * 9
    for a in range(9):
        w[(2 * a) % 9] += Fraction(1, 2) * v[a]
        if a in sigma:
            w[sigma[a]] += Fraction(3, 2) * v[a]
    return w


def converge(sigma, iters):
    v = [Fraction(1)] * 9
    for _ in range(iters):
        w = t_apply(v, sigma)
        mx = max(w)
        v = [x / mx for x in w]
        # exact Fractions blow up; round to limit denominators
        v = [Fraction(x).limit_denominator(10 ** 12) for x in v]
        v = [x if x > 0 else Fraction(1, 10 ** 12) for x in v]
    return v


def bracket(sigma, iters=120):
    v = converge(sigma, iters)
    w = t_apply(v, sigma)
    ratios = [w[a] / v[a] for a in range(9)]
    return min(ratios), max(ratios)


def main():
    ok = True
    av = [1, 4, 7]
    sigma_star = {1: 4, 4: 0, 7: 2}

    # leg 1: two-sided bracket for sigma*
    lo, hi = bracket(sigma_star)
    print(f"[1] sigma* bracket: rho in [{float(lo):.6f}, {float(hi):.6f}]"
          f" (exact {lo} .. {hi})")
    # lower side of the naive min-ratio is invalid on reducible T
    # (the {3,6} even 2-cycle floors it at 1/2); the honest lower
    # bracket lives in attack_L89_fix2.py's live-block route.
    ok &= hi <= LAM


    # leg 3: cap constant from my own vector
    v = converge(sigma_star, 120)
    w = t_apply(v, sigma_star)
    assert all(w[a] <= LAM * v[a] for a in range(9)), "not certified"
    c0 = sum(v) / v[1]
    cap = c0 / (1 - LAM) ** 2
    print(f"[3] my cap constant = {float(cap):.4f} (exact {cap}); "
          f"<= 907: {cap <= ROOT}")
    ok &= cap <= ROOT

    # leg 4: census margin stability
    def census(y, margin):
        cap_size = margin * y
        out = []
        stack = [(1, ROOT)]
        while stack:
            a, s = stack.pop()
            out.append((a, s))
            if 2 * s <= cap_size:
                stack.append(((2 * a) % 9, 2 * s))
            if a in sigma_star:
                sd = (2 * s + 1) / 3
                if sd <= cap_size:
                    stack.append((sigma_star[a], sd))
        return [s for _a, s in out]

    for y in (907, 5000, 20000):
        counts = []
        for margin in (Fraction(9, 4), Fraction(4), Fraction(16)):
            sizes = census(y, margin)
            n = sum(1 for s in sizes if s <= y)
            counts.append(n)
            ok &= n <= y
        stable = counts[0] == counts[1] == counts[2]
        mono = counts[0] <= counts[1] <= counts[2]
        print(f"[4] y={y}: N_lb at margins 9/4,4,16 = {counts}; "
              f"monotone {mono}, stable {stable}; all <= y: "
              f"{all(c <= y for c in counts)}")
        ok &= mono

    # leg 5: rigidity k=6,7 + decimals
    rig = True
    for eps in (+1, -1):
        for k in (6, 7):
            for a in range(3 ** k):
                if a % 3 != (2 * eps) % 3:
                    continue
                ls = lifts(a, k, eps)
                rig &= len({b % 3 ** (k - 1) for b in ls}) == 1
    print(f"[5] rigidity k=6,7 both signs: {rig}")
    ok &= rig
    d1 = 191 ** 10000 < 125 ** 10000 * 2 ** 6118
    d2 = 191 ** 1000 > 125 ** 1000 * 2 ** 283
    d3 = not (191 ** 10000 < 125 ** 10000 * 2 ** 6116)  # tightness probe
    print(f"[5] decimals: theta < 0.6118: {d1}; theta > 0.283: {d2}; "
          f"theta not < 0.6116 (quoted decimal near-tight): {d3}")
    ok &= d1 and d2

    # leg 6: minimum element size = 1211/3 via deep census
    sizes = census(2000, Fraction(64))
    mn = min(sizes)
    want = (2 * ((2 * ROOT + 1) / 3) + 1) / 3
    print(f"[6] min element size in deep census = {mn} "
          f"(want {want} = 1211/3): {mn == want == Fraction(1211, 3)}")
    ok &= mn == want == Fraction(1211, 3)

    print("ATTACK SURVIVED (claim holds)" if ok
          else "ATTACK KILLED SOMETHING")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
