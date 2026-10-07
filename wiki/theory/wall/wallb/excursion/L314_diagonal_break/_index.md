---
name: theory/wall/wallb/excursion/L314_diagonal_break
desc: |
  L314 (the diagonal break at r = 22): the l = 21 window clears the
  value floor, certifying B_1^+(r) = 2r through r = 21 -- the LAST
  cell. Then X_+(22, 23, 24) = 43, 44, 45 < 2l: B_1^+(r) = 2r is
  refuted from r = 22 (true values 43/44/45, slope 1). Mechanism:
  the unique tight l = 21 member extends by letter-1 backward
  steps, deep ray 377 -> 251 -> 167 -> 111, dying at 111 == 0 mod
  3; the letter-1 fixed point is -c. Proved.
tags: []
sources: []
id: L314
statement: |
  Setting as on L297 and L306 (the shared tools package fixes
  charter C, shortcut T, and Syracuse; step counts are never
  compared across maps): the odd full-extraction map U_c, excursions
  of length l with deep end u, excursion floors X_c(l), walk floors
  B_1^c(r), the VF1 threshold t(l) = 4^l/(2 3^l), the VF2 window
  W(l), and B_cert as in VF2. Walk words print anchor-first, in
  WALK order. Census: all excursions with length <= 24 and letter
  sum E <= 50 = B_cert(24) (1,185,295 excursions; complete for
  every window at l <= 24 by monotonicity of B_cert;
  B_cert(21..24) = 44, 46, 48, 50, each >= 2l - 1).

  THEOREM (the last cell). W(21) is NONEMPTY (16 members) and every
  member's deep state clears t(21) by the exact integer comparison
  deep * 2 * 3^21 >= 4^21, so X_+(21) >= 42; the census attains 42,
  hence X_+(21) = 42 = 2l. With L297 (l <= 12) and L306
  (l = 13..20), EX0's corollary certifies B_1^+(r) = 2r for all
  r <= 21. Exactly one member of W(21) has E = 42: deep state 377,
  walk word (4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2,1,2).

  THEOREM (the break). X_+(22) = 43 < 44, X_+(23) = 44 < 46,
  X_+(24) = 45 < 48: the excursion floor X_+(l) >= 2l FAILS at
  every l = 22, 23, 24. Via EX0, B_1^+(r) = 43, 44, 45 at
  r = 22, 23, 24 -- the diagonal B_1^+(r) = 2r is REFUTED from
  r = 22, and the true walk floor continues at slope 1. Two
  independent routes agree cell-by-cell: the window census above,
  and a direct backward BFS from 1 (loop edges included, budget 48)
  returning min E = 2r at every r <= 21 and 43/44/45 at
  r = 22/23/24. The SAME code at c = -1 returns min E = r for all
  r <= 24.

  VF1 STATUS. The min in-window deep states at l = 21, 22, 23, 24
  are 377, 251, 167, 111, with exact margins deep/t(l) =
  3943553157531/2199023255552 (~1.79),
  7876645961859/8796093022208 (~0.90),
  15721910864109/35184372088832 (~0.45),
  31349678549391/140737488355328 (~0.22): the hypothesis
  m(l) >= t(l) of VF1 fails for l = 22, 23, 24 (in-window minima
  upper-bound m(l)). VF1 is consumed as an implication whose
  hypothesis fails from l = 22 -- the lemma is NOT contradicted,
  its certification range is.

  MECHANISM (exact). At each l = 22, 23, 24 the minimum-deep window
  member is UNIQUE and equals the l = 21 tight member extended by
  letter-1 backward steps: word = the 21-letter word + (1,)*k,
  E = 42 + k = X_+(l), deep state contracting u -> (2u - 1)/3 along
  377 -> 251 -> 167 -> 111 (each intermediate state == 2 mod 3).
  The ray DIES at 111 == 0 (mod 3), a state with no U_+1
  predecessors of any letter. The death kills THIS ray only; it
  decides nothing at r >= 25.

  SIGN READ. The letter-1 backward step u -> (2u - c)/3 has fixed
  point x* = -c. At c = -1 the fixed point is the anchor 1 itself
  (the loop edge; hence B_1^-(r) = r for all r). At c = +1 it is
  -1, outside the positive states, so every plus-side slope-1 ride
  strictly descends ((2u - 1)/3 < u for all u >= 1) and ends by
  mod-3 integrality. The minus excursion floor does NOT break in
  range: X_-(l) >= 2l for ALL 1 <= l <= 24, with equality only at
  l = 24 (X_-(24) = 48). The states 5 and 7 form a U_{-1} 2-cycle
  disjoint from {1}, so they appear in NO backward excursion from
  1 at any length (the census corroborates: 0 of 12 minimum-E
  witnesses at l <= 12 visit {5, 7}).

  CONSEQUENCE. The all-ones optimality question at c = +1 -- the
  named open target B_1(r) = s r at general r (L272) -- is resolved
  NEGATIVELY: B_1^+(r) = 2r holds exactly for r <= 21 and fails
  from r = 22. Both sides of L288's excursion-reduction equivalence
  fail together from r = 22; the equivalence itself is unaffected.

  FENCES. Everything here is finite l <= 24 / r <= 24. No claim is
  made at r >= 25 in either direction.
status: proved
tier: 0
depends_on: [L297, L306]
created: 2026-07-24T01:05:00Z
updated: 2026-10-07T20:12:28Z
---

# theory/wall/wallb/excursion/L314_diagonal_break

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L314_diagonal_break/_proof|_proof]]: Proof of L314: census completeness at (24, 50), the l = 21 window
clearing t(21) exactly (last certified cell), the floor failure
X_+(22..24) = 43/44/45 by witness plus completeness, the walk-floor
cells through EX0, the unique letter-1 ray mechanism with its mod-3
death, and the fixed-point sign read x* = -c.

[[theory/wall/wallb/excursion/L314_diagonal_break/evidence/_index|evidence/]]: Machine evidence for L314: the (24, 50) censuses both signs
(1,185,295 / 1,025,548 excursions), the l = 21 clearance and the
l = 22..24 floor failure with exact margin fractions, the unique
letter-1 ray mechanism and its mod-3 death, the fixed-point sign
read, the direct-BFS second route both signs, the minus floor row
(equality only at l = 24), the {5,7} exclusion, and a planted
violator through the same predicate object. Full ~4 s, --quick
~1 s; both exit 0.

***

**Significance.** The watch named on
[[theory/wall/wallb/excursion/L306_window_extension/_index|L306]] resolves by
crossing: the
margin band that compressed to ~1.79 crashes through 1 at l = 22, and
the floor law itself -- not just its sufficient value-floor criterion
-- fails. This is the sharpest sign-asymmetry result of the excursion
stratum: the minus side rides slope 1 forever AT the anchor (the
letter-1 fixed point is +1 itself), while the plus side, whose
letter-1 fixed point -1 lies outside the positive states, can only
rent slope-1 descent along a finite ray that integrality kills. The
break is not a census accident with an unknown cause: the witnesses
are unique, they form a single letter-1 ray off the last certified
tight member, and the ray's death at 111 == 0 mod 3 is a one-line
theorem. The certified diagonal ends exactly at r = 21, and the walk
floor continues at slope 1 on 22 <= r <= 24.

**Conventions.** Map: the odd full-extraction (Syracuse-type) U_c at
q = 3, both signs c = +-1, as fixed by the shared tools package and
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]]'s setting;
letters are 2-adic valuations of 3u + c; walk words
print anchor-first in WALK order. All floor and margin comparisons
are exact integer or rational arithmetic; decimal margins are
displays only.

**Scope.** Finite: l <= 24, r <= 24, census budget E <= 50. The ray
death at 111 terminates one mechanism instance; no extrapolation to
r >= 25 is claimed in either direction. The minus-side floor
statement is a floor on 1 <= l <= 24, not a certification beyond it.

**Area frame.** [[theory/wall/_index|The wall chapter's crossing resolved
exactly: the certified diagonal ends at r = 21 and the refutation from r
= 22 arrives with its mechanism — a unique letter-1 ray whose death at
111 == 0 mod 3 is a one-line theorem — the stratum's sharpest sign
asymmetry, the ray fixed point -c reading the sign directly]].

**Standing.** Proved at the stated ranges; the evidence suite re-runs the
(24, 50) censuses at both signs, both branch conclusions at l = 21..24, the
exact margin fractions, the unique-witness mechanism and its mod-3 death, the
fixed-point algebra, the direct-BFS second route at both signs, the minus floor
row with its single equality cell, the {5, 7} exclusion (theorem plus census
corroboration), and a planted in-window violator through the same predicate
object that reads the live windows. The l = 1 minus cell reads X_-(1) = 3 >= 2:
the floor X_-(l) >= 2l holds on the FULL range 1 <= l <= 24, and no stronger
per-cell claim is made there. The minus floor statement is range-fenced:
[[theory/wall/wallb/excursion/L324_post_break_floor_law/_index|L324]]'s (28, 59)
census finds the minus excursion floor breaking first at l = 26
(X_-(26) = 51 < 52), so the sign reads that outlive the range are the
walk-level contrast B_1^-(r) = r and the fixed point x* = -c. On 2026-10-07 the
statement's {5, 7} clause was corrected from "T_{-1} 2-cycle" to "U_{-1}
2-cycle": the setting reserves T for the shortcut map, under which the cycle
reads 5 -> 7 -> 10 -> 5, while the full-extraction map gives U_{-1}(5) = 7 and
U_{-1}(7) = 5 (the proof page's section 5; L272's q = 3 cycle inventory). This
page resolves the named open of L272 negatively at c = +1; L272 and the minus
baseline L284 are cited as context, not consumed. The mechanism's portability to
anchors other than 1 is the open face recorded at
[[research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template/_index|doors/mechanism_template]].

## Roadmap

- [x] Proved at the stated ranges: the last cell (X_+(21) = 42,
  certifying B_1^+(r) = 2r through r = 21) and the break
  (X_+(22..24) = 43/44/45, refuting the diagonal from r = 22 with
  the walk floor continuing at slope 1).
- [x] Mechanism exact: the unique minimum-deep members form one
  letter-1 ray off the l = 21 tight member, dying at 111 == 0 mod
  3; the sign read (fixed point x* = -c) explains the asymmetry --
  the minus floor does not break in range.
- [x] Evidence green: both-sign (24, 50) censuses, the direct-BFS
  second route agreeing cell-by-cell, exact margin fractions, the
  {5, 7} exclusion, and the planted-violator control.
- [x] L272's named open resolved negatively at c = +1; both sides
  of L288's equivalence fail together from r = 22, the iff intact.
- [ ]
  [[research/wall/wallb/excursion/diagonal_break_l314/doors/mechanism_template/_index|mechanism_template]]
  open: run the ray-and-death template at the eleven frontier rungs; portability
  bounded by the missing loop edge -- only the ray arithmetic ports verbatim.
- [ ] Tier 0: author-recorded; independent verification is due, and
  L324 already consumes this row.

**Next:**

1. Independent fresh-context verification to earn tier 1 -- this
   row is the stratum's sharpest result and already load-bearing
   for L324's floor law.
2. Run the mechanism template at the frontier rungs, stating the
   portability bound before reading any run; the DP feasibility
   leg is recorded on L324's frontier_rung_dp door.
3. r >= 25 is undecided in either direction here -- the post-break
   terrain belongs to L324 and its successors.

## Research

Approaches and exploratory work concerning L314 are collected in
[[research/wall/wallb/excursion/diagonal_break_l314/_index|its research collection]].
