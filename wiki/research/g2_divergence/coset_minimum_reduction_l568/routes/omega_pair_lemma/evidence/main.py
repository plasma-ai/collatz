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
if D != -7153:
    raise AssertionError(f'expected D == -7153, got {D}')
D = -D
P = 1705
if pow(2, P, D) != 1:
    raise AssertionError('2^P != 1 (mod D)')
for r in (5, 11, 31):
    if pow(2, P // r, D) == 1:
        raise AssertionError(f'2^(P/{r}) == 1 (mod D)')

dlog = {}
x = 1
for t in range(P):
    dlog[x] = t
    x = 2 * x % D
if x != 1:
    raise AssertionError(f'expected cycle closure x == 1, got {x}')

CENSUS = [1, 3, 9, 13, 25, 27, 35, 39, 47, 49, 73, 75, 81, 105]
if len(CENSUS) != 14:
    raise AssertionError(f'expected 14 census members, got {len(CENSUS)}')
for y in CENSUS:
    if y not in dlog:  # every census member lies in <2>
        raise AssertionError(f'census member {y} not in <2>')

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
        if numerator % D != 0:
            raise AssertionError(f'indivisible pair {(frm, to, gap)}')
        wrap = numerator // D
        if wrap <= WRAP_BOUND:
            events.append((frm, to, gap, wrap))

if pairs != 91:
    raise AssertionError(f'expected 91 pairs, got {pairs}')
catalog = sorted(w for *_rest, w in events)
if catalog != [5, 7, 481, 42805, 229857]:
    raise AssertionError(f'unexpected wrap catalog: {catalog}')
by_wrap = {w: (frm, to, gap) for frm, to, gap, w in events}
if by_wrap[42805] != (73, 27, 22):
    raise AssertionError(f'unexpected event for 42805: {by_wrap[42805]}')
if by_wrap[229857] != (49, 47, 25):
    raise AssertionError(f'unexpected event for 229857: {by_wrap[229857]}')

print(f'91-pair base spectrum at (19,12): wraps <= 2^20 are exactly {catalog}')
for frm, to, gap, wrap in sorted(events, key=lambda e: e[3]):
    print(f'  {frm} -> {to}, gap {gap}, wrap {wrap}')
print('CATALOG REPRODUCED -- five events, not three')
