"""Exhaustive signed guard-admissible denominator census -- route checker.

Statement checked (the page's scoped denominator-census paragraph): at each
of the seven recorded consecutive pairs, each sign, and each offset t of the
natural strictly guarded beta-erased window, every alternative representing
denominator z = [delta 3^i 2^j D_p]_D with shifted witness 3^i 2^{t+j} < D
is enumerated -- the strict guard makes the exponent domain finite, so the
enumeration is complete, both multiplier signs delta included -- and the best
legitimate lower bound over the whole family, maximized per offset then
minimized over the window, must equal the z = D_p floor in every recorded
(pair, sign) cell: zero aggregate improvements.

Two invariants are asserted on every candidate: it represents the same
section (y z === sigma delta 3^i 2^{t+j} mod D) and its bound is a genuine
lower bound (bound <= y).  No statement about unrecorded rungs, all S-unit
conductors, or a different denominator mechanism is checked or made.

Every check is exit-determining.
"""

from __future__ import annotations

import sys
from math import gcd


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
PAIRS = [(SPINE[i - 1], SPINE[i]) for i in range(2, len(SPINE))]

EXPECTED_PER_PAIR = [58, 1304, 5880, 32128, 92328, 191268, 1257096]
EXPECTED_TOTAL = 1_580_062


def cond(z):
    return abs((1 << z[0]) - 3 ** z[1])


def ceil_div(a, b):
    return -((-a) // b)


def multipliers_below(limit):
    """Every 3^i 2^j < limit, i, j >= 0, exactly once."""
    power_three = 1
    while power_three < limit:
        value = power_three
        while value < limit:
            yield value
            value <<= 1
        power_three *= 3


total = 0
improvements = 0
per_pair_rows = []
invariants_ok = True
for previous, current in PAIRS:
    dp, d = cond(previous), cond(current)
    inv_dp = pow(dp, -1, d)
    pair_candidates = 0
    pair_improvements = 0
    for sigma in (1, -1):
        base_window = d
        exhaustive_window = d
        for t in range(d.bit_length()):
            u = 1 << t
            y = sigma * u * inv_dp % d
            base = (ceil_div(d + u, dp) if sigma == 1
                    else max(1, ceil_div(d - u, dp)))
            if base > y:
                invariants_ok = False
            best = base
            # strict guard: multiplier * 2^t < D, so the domain is finite
            limit = (d - 1) // u + 1
            for multiplier in multipliers_below(limit):
                shifted_u = multiplier * u
                for delta in (1, -1):
                    z = delta * multiplier * dp % d
                    shifted_sigma = sigma * delta
                    if z <= 1 or gcd(z, d) != 1 or shifted_u % z == 0:
                        continue
                    pair_candidates += 1
                    total += 1
                    if (y * z - shifted_sigma * shifted_u) % d:
                        invariants_ok = False
                    bound = (ceil_div(d + shifted_u, z) if shifted_sigma == 1
                             else max(1, ceil_div(d - shifted_u, z)))
                    if bound > y:
                        invariants_ok = False
                    best = max(best, bound)
            base_window = min(base_window, base)
            exhaustive_window = min(exhaustive_window, best)
        improved = exhaustive_window > base_window
        pair_improvements += int(improved)
        improvements += int(improved)
    per_pair_rows.append((previous, current, pair_candidates, pair_improvements))

check(invariants_ok,
      "CENSUS(i) every candidate represents the same section and every "
      "candidate bound is a genuine lower bound",
      f"{total} candidates, both invariants asserted on each")
check([row[2] for row in per_pair_rows] == EXPECTED_PER_PAIR,
      "CENSUS(ii) per-pair candidate counts match the recorded census",
      "; ".join(f"{p}->{c}: {n}" for p, c, n, _ in per_pair_rows))
check(total == EXPECTED_TOTAL,
      "CENSUS(iii) total signed guard-admissible candidates",
      f"{total} == {EXPECTED_TOTAL}")
check(improvements == 0,
      "CENSUS(iv) zero aggregate window improvements in all fourteen "
      "(pair, sign) cells",
      "the z = D_p floor is the best of the whole displayed family")

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("DENOMINATOR_CENSUS_PASS")
