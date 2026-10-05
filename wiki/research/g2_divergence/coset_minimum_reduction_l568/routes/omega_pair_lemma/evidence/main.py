#!/usr/bin/env python3
"""The corrected Omega-PAIR base-event catalog at the base rung (19,12).

Self-contained, stdlib-only, exact integer arithmetic.  At D = |2^19 -
3^12| = 7153 (P = ord_D(2) = 1705), the recorded 14-member plus-hover
census is the base calibration corpus of the pair equation: for census
members y_1, y_2 with dlog gap g (the minimal direction of the pair),
the wrap w is the exact integer (y_1 * 2^g - y_2) / D.  The pre-registered
"exactly three base events" calibration was FALSIFIED: the complete
91-pair spectrum carries exactly FIVE wraps <= 2^20, namely

    {5, 7, 481, 42805, 229857},

with 42805 = (73 -> 27, gap 22) and 229857 = (49 -> 47, gap 25) the two
events the earlier prefix enumeration missed.  This driver recomputes the
whole spectrum from scratch and exits 0 only if the catalog reproduces
exactly.  Any filing citing the base-event prefix must cite this
five-event catalog, never the falsified three-event one.
"""

from __future__ import annotations

D = 2**19 - 3**12
assert D == -7153
D = -D
P = 1705
assert pow(2, P, D) == 1
for r in (5, 11, 31):
    assert pow(2, P // r, D) != 1

dlog = {}
x = 1
for t in range(P):
    dlog[x] = t
    x = 2 * x % D
assert x == 1

CENSUS = [1, 3, 9, 13, 25, 27, 35, 39, 47, 49, 73, 75, 81, 105]
assert len(CENSUS) == 14
for y in CENSUS:
    assert y in dlog, y  # every census member lies in <2>

WRAP_BOUND = 2**20

events = []
pairs = 0
for i, a in enumerate(CENSUS):
    for b in CENSUS[i + 1 :]:
        pairs += 1
        gap_ab = (dlog[b] - dlog[a]) % P
        # minimal direction of the pair
        if gap_ab <= P - gap_ab:
            frm, to, gap = a, b, gap_ab
        else:
            frm, to, gap = b, a, P - gap_ab
        numerator = frm * 2**gap - to
        assert numerator % D == 0, (frm, to, gap)
        wrap = numerator // D
        if wrap <= WRAP_BOUND:
            events.append((frm, to, gap, wrap))

assert pairs == 91
catalog = sorted(w for *_rest, w in events)
assert catalog == [5, 7, 481, 42805, 229857], catalog
by_wrap = {w: (frm, to, gap) for frm, to, gap, w in events}
assert by_wrap[42805] == (73, 27, 22)
assert by_wrap[229857] == (49, 47, 25)

print(f"91-pair base spectrum at (19,12): wraps <= 2^20 are exactly "
      f"{catalog}")
for frm, to, gap, wrap in sorted(events, key=lambda e: e[3]):
    print(f"  {frm} -> {to}, gap {gap}, wrap {wrap}")
print("CATALOG REPRODUCED -- five events, not three")
