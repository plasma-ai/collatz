---
name: theory/wall/wallb/excursion
desc: |
  The excursion stratum of the wallb lane: the M1-G reduction of
  the all-ones open to a port statement (L288), the excursion
  ledger with its per-length window certificates (L297), the
  window extension to l = 20 (L306), the diagonal break at r = 22
  (L314), the post-break floor law and walk/excursion split
  (L324), and the sign-datum consumption battery (L333).
tags: []
sources: []
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallb/excursion

[[theory/wall/wallb/_index|..]]

[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_index|L288_m1g_reduction_legs/]]: L288 (M1-G reduction legs): the all-ones open B_1^c(r) = s r
reduced to a port statement. RX1 port identity, exact both
signs: 2^E = 3^r w_r prod(1 + c/(3 w_i)) on every INTO-1 chain
-- all-ones optimality IS port maximization at +1, the factor
floor at -1; RX2 cheap-letter tower (letter-1 runs live exactly
on the -1 mod 3^L tower); RX3 congruence-relaxation blindness
(weight-1 self-loop at -1 mod 3^k, every k). Named consequence:
the excursion reduction iff. Proved; map: Syracuse-type U_c.

[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297_excursion_ledger/]]: L297 (the excursion ledger): the excursion reduction made exact
and modular. EX0 -- every INTO-1 chain factors uniquely as
excursion then anchor ride, B_1(r) = min_l [X_c(l) + s(r-l)],
the reduction an iff; EX1 minus entry bank X_-(l) >= l + 2; VF1
value-floor reduction (sufficient only); VF2 finite window
dichotomy, B_cert(l) ~ 2.152 l. Census L <= 12, E <= 26: all
twelve windows empty, B_1^+(r) = 2r certified r <= 12 -- a
second, modular route. Proved; map: Syracuse-type U_c, q = 3.

[[theory/wall/wallb/excursion/L306_window_extension/_index|L306_window_extension/]]: L306 (the window extension): L297's per-length window
certificates executed l = 13..20. Windows 13/14 empty (branch
(i)); windows 15..20 nonempty (2/1/3/3/3/13 members), the first
live branch-(ii) instances, every deep state clearing t(l) by
exact integer comparison -- so X_+(l) >= 2l for l <= 20 and
B_1^+(r) = 2r certified r <= 20. Second route: direct backward
BFS, budget 40, min E = 2r at +1 and r at -1, cell-by-cell.
Margins compress to ~1.79 -- the l >= 21 watch. Proved.

[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314_diagonal_break/]]: L314 (the diagonal break at r = 22): the l = 21 window clears the
value floor, certifying B_1^+(r) = 2r through r = 21 -- the LAST
cell. Then X_+(22, 23, 24) = 43, 44, 45 < 2l: B_1^+(r) = 2r is
refuted from r = 22 (true values 43/44/45, slope 1). Mechanism:
the unique tight l = 21 member extends by letter-1 backward
steps, deep ray 377 -> 251 -> 167 -> 111, dying at 111 == 0 mod
3; the letter-1 fixed point is -c. Proved.

[[theory/wall/wallb/excursion/L324_post_break_floor_law/_index|L324_post_break_floor_law/]]: L324 (the post-break floor law and the walk/excursion split):
X_+(25..28) = 48/50/51/52 < 2l at every cell -- no
re-certification. The walk diagonal B_1^+ and the excursion floor
X_+ split at r = 25, 26 by anchor coasting (47 < 48, 49 < 50),
re-join at 27, 28. Decomposition lemma: B_1^c(r) = min(e_loop r,
min_l [e_loop (r-l) + X_c(l)]), e_loop(c) = v_2(3+c) -- the
anchor-letter sign datum. Toll re-entry, hard/soft deaths; the
minus floor also breaks, first at l = 26. Proved.

[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333_consumption_battery/]]: L333 (the consumption battery): the sign-consumption test made
machine-executable -- an instance CONSUMES the sign datum iff its
conclusion changes when the read's c is swapped. The four
committed sign-reads (anchor letter v_2(3+c), W1 entry germ
v_2(v_0+c), ray fixed point x* = -c, W2/W3 orientation) all
CONSUMING with named witnesses; the parity-word cylinder and the
2-3 lattice floor BLIND; planted cross-fed controls both
directions; cleaning shifts b(q,c) = c/(q-2). Proved.

***

The excursion stratum prices INTO-1 chains by factoring them at the
anchor: every INTO-1 chain splits uniquely, in orbit order, as an
off-anchor excursion followed by a pure anchor ride (L297), so the
diagonal question B_1^+(r) = 2r reduces to per-length excursion
floors X_+(l) >= 2l.
The stratum runs that reduction end to end: the port identity makes
the reduction exact and exposes why congruence data cannot decide it
(L288); the ledger converts it to one finite window certificate per
length and certifies r <= 12 (L297); the windows execute to l = 20
(L306) and then to l = 21, where the floor law breaks at l = 22 with
an exact contracting-ray mechanism (L314); past the break the floor
law continues broken through l = 28 and the walk diagonal splits from
the excursion floor by anchor coasting (L324); and the stratum's four
committed sign reads are tested for genuine consumption of the sign
datum by a machine-executable swap battery (L333). Past the minus-side
break, the surviving sign reads are the anchor loop letter and the
letter-1 ray fixed point (L324); per-length excursion floors break on
both signs in range.
