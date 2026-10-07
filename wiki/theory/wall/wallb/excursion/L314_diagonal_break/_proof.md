---
name: theory/wall/wallb/excursion/L314_diagonal_break/_proof
desc: |
  Proof of L314: census completeness at (24, 50), the l = 21 window
  clearing t(21) exactly (last certified cell), the floor failure
  X_+(22..24) = 43/44/45 by witness plus completeness, the walk-floor
  cells through EX0, the unique letter-1 ray mechanism with its mod-3
  death, and the fixed-point sign read x* = -c.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T19:53:05Z
---

# theory/wall/wallb/excursion/L314_diagonal_break/_proof

[[theory/wall/wallb/excursion/L314_diagonal_break/_index|..]]

***

Setting, notation, and the consumed lemmas EX0, VF1, VF2 are L297's;
the l = 13..20 cells are L306's. Everything below is exact
arithmetic on a finite census.

## 1. Census completeness

B_cert is monotone and B_cert(21..24) = 44, 46, 48, 50 (each
>= 2l - 1, as VF2 guarantees). The census of all excursions with
length <= 24 and letter sum E <= 50 = B_cert(24) therefore contains
every window candidate at every l <= 24: a member of W(l) has
E <= B_cert(l) <= 50. It also decides every floor value X_+(l) that
does not exceed 50, since an excursion realizing X_+(l) <= 50 lies
in the census. The census holds 1,185,295 excursions
(1,374 / 468 / 137 / 39 of lengths 21..24; window sizes
16 / 19 / 26 / 39).

## 2. The last cell: l = 21

W(21) has 16 members and every member's deep state u clears the VF1
threshold by the exact integer comparison u * 2 * 3^21 >= 4^21, so
the length-21 value minimum m(21) >= t(21) -- VF2's branch (ii) --
and X_+(21) >= 42. The census attains E = 42 at length 21, so
X_+(21) = 42 = 2l. Composing with L297 (l <= 12) and L306
(l = 13..20), every excursion length l <= 21 satisfies
X_+(l) >= 2l, and EX0's corollary yields B_1^+(r) = 2r for all
r <= 21. This is the LAST certified cell. The E = 42 member of
W(21) is unique: deep state 377, walk word
(4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2,1,2) (anchor-first).

## 3. The break: l = 22, 23, 24

The census returns X_+(22) = 43, X_+(23) = 44, X_+(24) = 45. Upper
bounds are witnessed by explicit excursions (section 4); lower
bounds hold because the census is complete for all E <= 50 at these
lengths. Since 43 < 44, 44 < 46, 45 < 48, the excursion floor
X_+(l) >= 2l fails at every l = 22, 23, 24.

EX0 turns the floor table into walk floors:
B_1^+(r) = min_l [X_+(l) + 2(r - l)] over realized 0 <= l <= r
(l = 0 the pure ride, X_+(0) = 0). At r = 22 the minimum is
X_+(22) = 43 (every shorter l, the pure ride included, pays
X_+(l) + 2(22 - l) >= 44); at r = 23 it is X_+(23) = 44; at r = 24
it is X_+(24) = 45. So B_1^+(22, 23, 24) = 43, 44, 45: the diagonal
B_1^+(r) = 2r is refuted from r = 22, and the walk floor continues
at slope 1 across the swept cells.

The value-floor criterion fails with the floor: the minimum
in-window deep states at l = 21..24 are 377, 251, 167, 111, and the
exact margins deep * 2 * 3^l / 4^l are
3943553157531/2199023255552 (~1.79) at l = 21, then
7876645961859/8796093022208 (~0.90),
15721910864109/35184372088832 (~0.45),
31349678549391/140737488355328 (~0.22). In-window minima
upper-bound m(l), so m(l) < t(l) for l = 22, 23, 24: VF1's
hypothesis fails there. VF1 is an implication and is consumed as
one; the failed hypothesis retires its certification route from
l = 22, and nothing in it is contradicted.

A second, window-free route confirms every cell: a direct backward
BFS from 1 with loop edges included and budget 48 (complete for
every value at stake, since all min E <= 45 < 48) returns
min E = 2r at every r <= 21 and 43/44/45 at r = 22/23/24. The same
code at c = -1 returns min E = r at every r <= 24.

## 4. The mechanism: one ray, one death

At each l = 22, 23, 24 the census's minimum-deep window member is
UNIQUE, and it is the l = 21 tight member extended by letter-1
backward steps: the walk word is the 21-letter word followed by k
ones (k = l - 21), the letter sum is E = 42 + k = X_+(l), and the
deep state contracts along the letter-1 backward map
u -> (2u - 1)/3:

377 -> 251 -> 167 -> 111.

Each intermediate state is == 2 (mod 3) (the letter-1 backward step
exists exactly on that residue class). The ray dies at 111: a state
== 0 (mod 3) has no U_+1 predecessors of ANY letter (2^e x - 1 == -1
(mod 3) when x == 0 (mod 3), never divisible by 3), so 111 is a
terminal state of the backward tree. The death terminates this ray
only -- it is not an obstruction argument, and it decides nothing at
r >= 25.

## 5. The sign read: the fixed point x* = -c

The letter-1 backward step is u -> (2u - c)/3; its fixed point
solves 3x = 2x - c, i.e. x* = -c.

At c = -1: x* = +1, the anchor itself. The loop edge 1 -> 1 with
letter 1 exists (3 * 1 - 1 = 2 = 2^1), and riding it r times gives
a depth-r walk of letter sum r; every backward step costs at least
one letter, so r is also a lower bound and B_1^-(r) = r for all r --
the minus side realizes slope 1 forever AT the anchor.

At c = +1: x* = -1 lies outside the positive states, and
(2u - 1)/3 < u for every u >= 1, so every plus-side slope-1 ride
strictly descends through positive integers on the residue class
2 mod 3 and must leave it in finitely many steps -- slope-1 travel
is a bounded rental, never a residence. This asymmetry is the
wall-facing content of the break: the sign enters through where the
letter-1 fixed point sits relative to the state space.

The minus excursion floor does not break in range: the census at
c = -1 (1,025,548 excursions at (24, 50)) gives
X_-(l) = 3, 7, 10, 12, 14, 16, 18, 19, 20, 23, 24, 25, 27, 30, 32,
34, 35, 38, 39, 41, 43, 45, 47, 48 for l = 1..24, so X_-(l) >= 2l
on the FULL range with equality only at l = 24. (At l = 1 the cell
reads 3 >= 2; the floor statement is per-length >= 2l and nothing
stronger.) The states 5 and 7 form a U_{-1} 2-cycle
(5 -> 7 -> 5) disjoint from {1}: neither reaches 1 forward, so
neither appears in any backward excursion from 1, at any length --
a one-line theorem, corroborated by the census (0 of the 12
minimum-E witnesses at l <= 12 visit {5, 7}).

## 6. Consequence

B_1^+(r) = 2r holds exactly for r <= 21 and fails from r = 22: the
all-ones optimality target at c = +1 (the named open of L272) is
resolved negatively. In L288's excursion-reduction equivalence both
sides fail together from r = 22 -- the equivalence stands, its
all-r reading is settled false.
