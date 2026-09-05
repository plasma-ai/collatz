#!/usr/bin/env python3
"""Independent checks for L433 (m5 survival lower bound).

Written from the L433 statement text alone, before reading its
PROOF.md or evidence (the exact c5 rational is INPUT later from the
evidence run; this file's own tail machinery is statement-driven).
All arithmetic exact (bigint + Fraction), no floats in any verdict.

Statement: f(k) = N5(k)/2^k non-increasing; with D the weight-
contraction tail bound (weight c = 17/13, jump census from
2^30 < 5^13, base k0 = 600) and c5 = f(600) - D, c5 > 0 and
f(k) >= c5 for EVERY k >= 1.

My independent quantifier closure (no use of the authors' D):
  * exact f(k) for k <= JMAX = 3000 via my g-recursion (monotone
    check + direct f(k) >= c5 check on that range);
  * my own exact tail bound beyond JMAX: potential
    Phi_j = sum_e g_j(e) (13/17)^e satisfies, per 30-level window
    (at most 13 jumps per window since floor((j+30)t')-floor(jt')
    <= 13, certified by 2^30 < 5^13):
       Phi_{j+30}/2^{j+30} <= rho30 * Phi_j/2^j,
       rho30 = 30^30 / (2^30 13^13 17^17) < 1  (exact bigint),
    and g_j(0) <= Phi_j, so
       sum_{j >= JMAX} g_j(0)/2^{j+1}
         <= (Phi_JMAX/2^JMAX) * (M/2) * 30 / (1 - rho30) =: TAIL
    with M = max over r < 30, o <= min(r, 13) of
    (30/17)^(r-o) (30/13)^o / 2^r (exact Fraction).
  Then f(k) >= f(JMAX) - TAIL for every k > JMAX, so the claim
  "f(k) >= c5 for EVERY k" holds iff it holds for k <= JMAX and
  f(JMAX) - TAIL >= c5.
"""

import sys
from fractions import Fraction

JMAX = 3000
K0 = 600


def nu_list(m, jmax):
    nus = [0] * (jmax + 1)
    a, ma, two = 0, 1, 1
    for j in range(jmax + 1):
        while ma <= two:
            a += 1
            ma *= m
        nus[j] = a
        two *= 2
    return nus


def g_run(m, jmax):
    """g_j via the (independently re-derived, L47-verified) recursion;
    returns (nus, list of dicts)."""
    nus = nu_list(m, jmax)
    g = {0: 1}
    out = [None, dict(g)]
    for j in range(1, jmax):
        s = nus[j + 1] - nus[j]
        ng = {}
        if s == 0:
            for e, c in g.items():
                ng[e] = ng.get(e, 0) + c
                ng[e + 1] = ng.get(e + 1, 0) + c
        else:
            for e, c in g.items():
                if e >= 1:
                    ng[e - 1] = ng.get(e - 1, 0) + c
                ng[e] = ng.get(e, 0) + c
        g = ng
        out.append(dict(g))
    return nus, out


def main(c5_num=None, c5_den=None):
    print("== census hinge and contraction certificates (exact) ==")
    assert 2 ** 30 < 5 ** 13, "census hinge 2^30 < 5^13 fails"
    assert 30 ** 30 < 2 ** 30 * 13 ** 13 * 17 ** 17, "rho30 >= 1"
    print("  2^30 < 5^13: PASS;  rho30 = 30^30/(2^30 13^13 17^17) < 1: PASS")

    nus, gs = g_run(5, JMAX)
    # jump census: at most 13 jumps in EVERY 30-level window (exact)
    jumps = [nus[j + 1] - nus[j] for j in range(1, JMAX)]
    worst = max(sum(jumps[i:i + 30]) for i in range(len(jumps) - 30))
    assert worst <= 13, f"census violated: {worst} jumps in a 30-window"
    print(f"  max jumps per 30-level window (j < {JMAX}): {worst} <= 13: PASS")

    print("== f non-increasing; exact f(600) ==")
    n5 = [None] + [sum(g.values()) for g in gs[1:]]
    f = [None] + [Fraction(n5[j], 2 ** j) for j in range(1, JMAX + 1)]
    assert all(f[j + 1] <= f[j] for j in range(1, JMAX)), "f not non-increasing"
    # drop identity: f(j+1) = f(j) - [s=1] g_j(0)/2^(j+1)
    for j in range(1, JMAX):
        s = nus[j + 1] - nus[j]
        drop = Fraction(gs[j].get(0, 0), 2 ** (j + 1)) if s == 1 else Fraction(0)
        assert f[j + 1] == f[j] - drop, f"drop identity fails at j={j}"
    print(f"  f non-increasing to {JMAX}: PASS; drop identity: PASS")
    print(f"  f(600) = {float(f[K0]):.7f} (exact rational held)")
    print(f"  f({JMAX}) = {float(f[JMAX]):.7f}")

    print("== my independent tail bound beyond JMAX ==")
    w = Fraction(13, 17)
    phi = sum(cnt * w ** e for e, cnt in gs[JMAX].items())
    rho30 = Fraction(30 ** 30, 2 ** 30 * 13 ** 13 * 17 ** 17)
    M = max(Fraction(30, 17) ** (r - o) * Fraction(30, 13) ** o / 2 ** r
            for r in range(30) for o in range(0, min(r, 13) + 1))
    tail = (phi / 2 ** JMAX) * (M / 2) * 30 / (1 - rho30)
    print(f"  Phi({JMAX})/2^{JMAX} ~ {float(phi / 2**JMAX):.3e}; "
          f"rho30 ~ {float(rho30):.4f}; M ~ {float(M):.3f}")
    print(f"  TAIL (all decay beyond {JMAX}) <= {float(tail):.3e}")
    floor_inf = f[JMAX] - tail
    print(f"  => f(k) >= {float(floor_inf):.7f} for every k (exact rational)")

    if c5_num is None:
        print("(no c5 supplied yet -- rerun with the evidence's exact c5)")
        return 0

    c5 = Fraction(c5_num, c5_den)
    print(f"== verifying the page's c5 = {float(c5):.7f} ==")
    assert c5 > 0, "c5 not positive"
    bad = [k for k in range(1, JMAX + 1) if f[k] < c5]
    assert not bad, f"f(k) < c5 at k in {bad[:5]}"
    print(f"  f(k) >= c5 for all k <= {JMAX}: PASS")
    assert floor_inf >= c5, (
        f"my independent floor {float(floor_inf)} does not dominate c5 "
        f"{float(c5)} -- their D must carry the tail; inspect")
    print(f"  f({JMAX}) - TAIL >= c5: PASS -- quantifier closed for ALL k "
          f"independently of the authors' D")
    margin = f[JMAX] - tail - c5
    print(f"  margin above c5: {float(margin):.3e}")
    print("ALL L433 INDEPENDENT LEGS PASS")
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 3:
        sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
    sys.exit(main())
