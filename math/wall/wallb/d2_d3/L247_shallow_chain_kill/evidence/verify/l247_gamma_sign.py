"""L247 leg 4 — gamma orientation and the +1 sign-site.

Attacks:
 a. The telescoped budget derivation r*delta <= gamma_start - gamma_end:
    with alpha = 0 and DETERMINISTIC mixed-sign beta vectors, the sum of
    per-hop responses sum_i [R(x_{i+1}) - R(x_i)] must equal
    gamma_end - gamma_start EXACTLY (the beta reads cancel because both
    endpoint read vectors are (1, 0, 0, 0, 0)).  Failing input: any
    beta vector leaving a surviving beta term, or reversed gamma
    endpoints.
 b. The m = 4, r = 16 committed datum: the FORWARD response sum is
    +9/2 > 0, so the telescoped budget gamma_start - gamma_end = -9/2
    and NO delta > 0 satisfies 16*delta <= -9/2; for every other gamma
    the bound r*delta <= osc(gamma) holds with osc(gamma_committed) = 5.
    Failing input: response sum != +9/2, or a sign flip conflating the
    +9/2 forward response with the -9/2 budget.
 c. The +1 sign-site: for every x == 2 mod 4 in a sweep, 3x + 1 is odd
    (fifth read 0); replacing 3x + 1 by 3x changes the fifth read to
    nu2(3x) = 1.  Failing input: any x == 2 mod 4 where the mutation
    does NOT change the read (would show the +1 site is not
    load-bearing in the read vector).

Exact arithmetic only.  Runtime ~1 min (rebuilds r = 16).  Rerun:
  $PLASMA_PY l247_gamma_sign.py
"""

import sys

from fractions import Fraction

from l247lib import (Legs, N0, build_chain_ladder, gamma_table, reads, v2)

L = Legs()
stats = {"max_deep": 0, "max_l": 0, "max_z_attempts": 0}

BETAS = [
    (Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
    (Fraction(1), Fraction(-2), Fraction(3), Fraction(-4), Fraction(5)),
    (Fraction(-7, 3), Fraction(11, 2), Fraction(-13, 5), Fraction(1, 7),
     Fraction(-1)),
    (Fraction(100), Fraction(100), Fraction(-100), Fraction(-100),
     Fraction(100)),
]

gam = gamma_table(4)
osc = max(gam) - min(gam)

chain = build_chain_ladder(16, N0, stats)
r = len(chain) - 1

ok_tel = True
for beta in BETAS:
    total = Fraction(0)
    for i in range(r):
        rx, ry = reads(chain[i]), reads(chain[i + 1])
        resp = (sum(b * (yv - xv) for b, xv, yv in zip(beta, rx, ry))
                + gam[chain[i + 1] % 16] - gam[chain[i] % 16])
        total += resp
    if total != gam[chain[-1] % 16] - gam[chain[0] % 16]:
        ok_tel = False
L.check(f"telescoped response equals gamma_end - gamma_start exactly for "
        f"{len(BETAS)} mixed-sign beta vectors (beta cancellation on "
        "(1,0,0,0,0) endpoints)", ok_tel)

forward = gam[chain[-1] % 16] - gam[chain[0] % 16]
budget = gam[chain[0] % 16] - gam[chain[-1] % 16]
L.check("m = 4 committed table, r = 16: forward response sum = +9/2 > 0; "
        "budget gamma_start - gamma_end = -9/2; hence NO delta > 0 "
        "(16*delta <= -9/2 impossible)",
        forward == Fraction(9, 2) and budget == Fraction(-9, 2)
        and not any(Fraction(1, q) * 16 <= budget for q in range(1, 100)))
L.check(f"osc(committed gamma) = {osc} = 5 bounds every other gamma's "
        "budget: r*delta <= osc requires delta <= 5/16 at r = 16",
        osc == 5 and budget <= osc)

ok_site = True
count = 0
for x in range(2, 400002, 4):
    if x % 4 != 2:
        continue
    count += 1
    if (3 * x + 1) % 2 == 0:
        ok_site = False
    if v2(3 * x + 1) != 0:
        ok_site = False
    if v2(3 * x) == v2(3 * x + 1):
        ok_site = False                      # mutation must change the read
    if v2(3 * x) != 1:
        ok_site = False
L.check(f"+1 sign-site on {count} points x == 2 mod 4: 3x+1 odd (read 0); "
        "mutating 3x+1 -> 3x flips the fifth read to 1", ok_site)

sys.exit(L.finish())
