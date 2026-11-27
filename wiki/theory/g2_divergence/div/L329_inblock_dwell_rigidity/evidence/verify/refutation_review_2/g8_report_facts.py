#!/usr/bin/env python3
"""Grade check g8 -- factual sentences of the report not covered by its legs' printed output.

What this checks
----------------
1. Correlated samples (report part (b)): the T-orbit of 26623 first meets
   the orbit of 27 at 182 and then shares 61 T-values with it; the orbits
   of 82411 and 26623 first meet at 638; all four reference orbits
   (27, 26623, 82411, 2^20 - 1) pass through 20.
2. The 22 control (report part (d)): 481 -> 361 -> 271 are consecutive
   odd points with letters 2, 2, all in B_8.
3. b_2 = 4, so B_2's low odd region {odd x : 4 <= x <= b_2} is empty.

Which input would make it fail
------------------------------
A different meeting point or shared count, an orbit that misses 20, a
22 witness whose steps are not v = 2 inside B_8, or b_2 != 4.

Rerun
-----
    python3 g8_report_facts.py

Standard library only; exact integers; deterministic. Exit 0 iff every
check passes. Runtime under 1 s.
"""

import sys

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def t_orbit(seed):
    out = [seed]
    while out[-1] != 1:
        x = out[-1]
        out.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return out


orbits = {s: t_orbit(s) for s in (27, 26623, 82411, 2**20 - 1)}
o27, o26623, o82411 = orbits[27], orbits[26623], orbits[82411]
set27 = set(o27)
meet = next(x for x in o26623 if x in set27)
shared = len(o26623) - o26623.index(meet)
print(f"     26623 meets 27 at {meet}; shared T-values from there: {shared}")
check("26623 joins the orbit of 27 at 182 with 61 shared T-values",
      meet == 182 and shared == 61 and o27[o27.index(182):] == o26623[o26623.index(182):])
set26623 = set(o26623)
meet2 = next(x for x in o82411 if x in set26623)
print(f"     82411 meets 26623 at {meet2}")
check("82411 and 26623 meet at 638", meet2 == 638)
check("all four reference orbits pass through 20", all(20 in o for o in orbits.values()))

x, points = 481, [481]
for _ in range(2):
    z = 3 * x + 1
    v = (z & -z).bit_length() - 1
    x = z >> v
    points.append((x, v))
check("481 -> 361 -> 271 is an in-block 22 in B_8",
      points == [481, (361, 2), (271, 2)]
      and all(256 <= p <= 511 for p in (481, 361, 271)))
check("b_2 = 4, so B_2 has no odd x <= b_2", (2**4 - 2) // 3 == 4 and not [
    y for y in range(5, 8, 2) if y <= 4])

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
