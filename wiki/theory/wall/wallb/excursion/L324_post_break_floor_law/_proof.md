---
name: theory/wall/wallb/excursion/L324_post_break_floor_law/_proof
desc: |
  Proof of L324: census completeness at (28, 59), the broken floor
  cells by witness plus completeness, the decomposition lemma from
  only-loop-into-1 (one line, both signs), the split cells as
  coasting arithmetic, the toll re-entry and death classification,
  and the minus-side break at l = 26.
tags: []
sources: []
created: 2026-07-24T01:20:00Z
updated: 2026-10-07T20:18:06Z
---

# theory/wall/wallb/excursion/L324_post_break_floor_law/_proof

[[theory/wall/wallb/excursion/L324_post_break_floor_law/_index|..]]

***

Setting and the consumed lemmas EX0/VF1/VF2 are L297's; the l <= 20
and l = 21..24 cells are L306's and L314's. All comparisons are
exact.

## 1. Census completeness

B_cert(25..28) = 52, 54, 57, 59, monotone, so the (28, 59) census
contains every window candidate at every l <= 28, and every
per-length minimum X_c(l) that does not exceed 59 is decided by it.
Every observed minimum is <= 55 < 59, so the X-tables are exact on
1 <= l <= 28 at both signs (15,787,892 excursions at c = +1;
13,657,201 at c = -1).

## 2. The post-break floor

The census returns X_+(25..28) = 48, 50, 51, 52; upper bounds are
witnessed by the explicit tight excursions of section 5, lower
bounds by completeness. Against 2l = 50, 52, 54, 56 the floor law is
broken at every cell -- no re-certification anywhere in 25 <= l <=
28. The windows are live (50/57/185/258 members) and each carries
below-floor members (3/3/4/7), so VF1's hypothesis m(l) >= t(l)
fails throughout: the min in-window deeps 297/395/263/175 sit at
exact margins ~0.45/~0.45/~0.22/~0.11 of t(l) (fractions in the
statement; in-window minima upper-bound m(l)). VF1 is an implication
consumed as one -- nothing in it is contradicted.

## 3. The decomposition lemma

Claim: the only backward edge into 1 is the loop, at both signs. A
predecessor relation 1 in preds(x) means fwd(1) = x; fwd(1, c) is
determined by 3 + c = y 2^k with y odd, and 3 + c = 4 = 1 * 2^2 at
c = +1, 3 + c = 2 = 1 * 2^1 at c = -1 -- in both cases y = 1, so
fwd(1) = 1 and the edge is the loop, with letter e_loop(c) =
v_2(3 + c) (2 at +1, 1 at -1).

Consequently a depth-r backward walk from 1 is k >= 0 loop edges
followed by at most one proper excursion (once the walk leaves 1 it
can never return to it backward), giving

B_1^c(r) = min(e_loop(c) r, min over 1 <= l <= r of
[e_loop(c)(r - l) + X_c(l)]).

At c = -1 this makes B_1^-(r) = r immediate: every letter is >= 1,
so any depth-r walk costs >= r, and the all-loop walk costs exactly
r. At c = +1 it prices coasting at 2 per step. The identity is also
verified numerically at every r <= 28, both signs, from the census
X-table and an independently computed walk-floor table (state-deduped
level DP -- a different algorithm family from path enumeration,
sound because letter sums are prefix-monotone, so keeping the
minimum letter sum per state per depth preserves per-depth minima;
its budget 56 exceeds every observed value <= 52).

## 4. The split

Within 1 <= r <= 24 the exact tables give B_1^+(r) = X_+(r) only at
r in {18, 20, 21, 22, 23, 24} (at the other cells coasting into a
shorter excursion is strictly cheaper; e.g. X_+(13) = 28 while
B_1^+(13) = 26). From r = 25 the objects split: the l = 24
excursion X_+(24) = 45 plus one loop edge gives
2 * 1 + 45 = 47 < 48 = X_+(25), and plus two loop edges
2 * 2 + 45 = 49 < 50 = X_+(26); so B_1^+(25, 26) = 47, 49 sit
strictly below the excursion floor. At r = 27, 28 the fresh
excursion is again optimal and the tables re-join (51, 52). L314's
two routes agree cell-by-cell on r <= 24 because its census route
reads walk floors through EX0's corollary, which is this identity;
the walk and excursion tables themselves coincide only on the
equality cells -- the decomposition identity is what holds always.

## 5. The mechanism: stem, toll, deaths

The tight (minimum-E) witnesses at l = 21..28 are unique and all
carry the 19-letter stem (4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2).
The l = 22..24 witnesses are L314's letter-1 ray, which dies HARD at
111 (== 0 mod 3: a state divisible by 3 has no predecessors of any
letter). Two continuations organize l = 25..28:

- l = 25: a separate stem branch, word = stem + (3,1,1,1,1,2), deep
  297 == 0 mod 3 -- hard-dead immediately (no deeper extension).
- l = 26..28: TOLL RE-ENTRY off the l = 23 node: from 167 the steps
  167 -(3)-> 445 -(2)-> 593 -(1)-> 395 cost letters 3, 2, 1 (+6 over
  three lengths), pricing X_+(26) = X_+(23) + 6 = 50; the family
  then rides the letter-1 ray 395 -> 263 -> 175 (via (2x - 1)/3,
  states == 2 mod 3), ending SOFT at 175 == 1 mod 3: the letter-1
  ray dies (2 * 175 - 1 is not divisible by 3) but the letter-2
  continuation exists (175 -(2)-> 233).

Death classification, claimed at the named states only: 111 and 297
are HARD (== 0 mod 3, no predecessors); 175 is SOFT (== 1 mod 3,
letter-2 continuation). The underlying mod-3 dichotomy is general,
which makes the named-states restriction a safe underclaim. The
9-letter prefix (4,5,1,1,3,4,2,2,4) carries every tight witness
through l = 28 and 13/50, 16/57, 39/185, 54/258 of the window
members.

## 6. The minus side

The (28, 59) census at c = -1 gives X_-(21..28) = 43, 45, 47, 48,
50, 51, 54, 55: the floor X_-(l) >= 2l survives through l = 25
(equality at 24 and 25) and BREAKS at l = 26 (51 < 52), again at
l = 28 (55 < 56, equality at 27 between). L314's l <= 24 statement
is range-fenced and unaffected; it is re-verified here at the bigger
budget. Both signs' excursion floors therefore break by finite-ray
deaths, and the surviving sign reads of the family are the anchor
loop letter e_loop(c) = v_2(3 + c) and the ray fixed point x* = -c
-- not per-length excursion floors.

## 7. Forecast (no claim)

The soft continuation 175 -(2)-> 233 and the ray 233 -> 155 -> 103
(soft at 103) witness excursions that CEIL the next cells:
X_+(29..32) <= 54/55/56/58. These are ceilings read off one branch;
other branches may undercut, and no claim is made past l = 28.
