---
name: theory/wall/wallb/excursion/L324_post_break_floor_law
desc: |
  L324 (the post-break floor law and the walk/excursion split):
  X_+(25..28) = 48/50/51/52 < 2l at every cell -- no
  re-certification. The walk diagonal B_1^+ and the excursion floor
  X_+ split at r = 25, 26 by anchor coasting (47 < 48, 49 < 50),
  re-join at 27, 28. Decomposition lemma: B_1^c(r) = min(e_loop r,
  min_l [e_loop (r-l) + X_c(l)]), e_loop(c) = v_2(3+c) -- the
  anchor-letter sign datum. Toll re-entry, hard/soft deaths; the
  minus floor also breaks, first at l = 26. Proved.
tags: []
sources: []
id: L324
statement: |
  Setting as on L297, L306, and L314 (the shared tools package fixes
  charter C, shortcut T, and Syracuse; step counts are never
  compared across maps): the odd full-extraction map U_c, excursions
  and their floors X_c(l), walk floors B_1^c(r), t(l), W(l), B_cert
  as in VF2; walk words anchor-first in WALK order. Census: all
  excursions with length <= 28 and letter sum E <= 59 = B_cert(28)
  (15,787,892 at c = +1; 13,657,201 at c = -1; complete for every
  window at l <= 28 by monotonicity; B_cert(25..28) = 52, 54, 57,
  59, each >= 2l - 1; per-length minima are exact since every
  observed minimum <= 55 < 59).

  THEOREM (post-break floor). X_+(25..28) = 48, 50, 51, 52 against
  2l = 50, 52, 54, 56: the excursion floor law stays BROKEN at
  every l = 25..28, with no re-certification anywhere in range.
  The windows are nonempty (50/57/185/258 members) with below-floor
  members at every l (counts 3/3/4/7); min in-window deeps
  297/395/263/175, exact margins deep/t(l) =
  251644717004571/562949953421312 (~0.45),
  1004037002189955/2251799813685248 (~0.45),
  2005532138551581/9007199254740992 (~0.22),
  4003438679618175/36028797018963968 (~0.11) -- VF1's hypothesis
  fails throughout; the lemma is consumed as an implication and is
  NOT contradicted, its certification range is.

  THEOREM (the split). The walk diagonal B_1^+(r) (minimum letter
  sum over ALL depth-r backward walks from 1, loop edges included)
  and the excursion floor X_+(r) (proper excursions only) are equal
  within 1 <= r <= 24 exactly at r in {18, 20, 21, 22, 23, 24}.
  From r = 25 they SPLIT: B_1^+(25..28) = 47, 49, 51, 52, strictly
  below X_+ at r = 25 (47 < 48) and r = 26 (49 < 50), re-joined at
  27, 28. Mechanism: COASTING AT THE ANCHOR -- one or two loop
  edges (letter 2 each at c = +1) followed by the l = 24 excursion:
  2 * 1 + 45 = 47 < 48 = X_+(25) and 2 * 2 + 45 = 49 < 50 =
  X_+(26).

  DECOMPOSITION LEMMA (self-contained; proof a one-liner). The only
  backward edge into 1 is the loop, at BOTH signs: y 2^k = 3 + c
  has the unique odd solution (y, k) = (1, 2) at c = +1 and (1, 1)
  at c = -1, so 1 is a predecessor of x iff x = 1. Hence every
  backward walk from 1 is k >= 0 loop edges followed by at most one
  proper excursion, and B_1^c(r) = min(e_loop(c) r,
  min_{1<=l<=r} [e_loop(c)(r - l) + X_c(l)]) with e_loop(c) =
  v_2(3 + c): letter 2 at c = +1, letter 1 at c = -1. THE ANCHOR
  LOOP LETTER IS THE SIGN DATUM IN THIS FAMILY: it makes
  B_1^-(r) = r a one-liner (every letter >= 1; the all-loop walk
  attains r) and prices plus-side coasting at 2 per step -- exactly
  what the split cells read. The identity is verified exactly at
  every r <= 28, both signs, from independently computed B and X
  tables.

  MECHANISM (post-break tight structure). All eight tight (min-E)
  witnesses at l = 21..28 are UNIQUE and share the 19-letter stem
  (4,5,1,1,3,4,2,2,4,1,1,1,3,1,1,1,1,1,2). After the hard death at
  111 (== 0 mod 3, no predecessors), the family pays a TOLL
  RE-ENTRY off the l = 23 node: 167 -(3)-> 445 -(2)-> 593 -(1)->
  395, cost +6 over three lengths (X_+(26) = X_+(23) + 6 = 50),
  then rides the 395-ray (395 -> 263 -> 175 via (2x - 1)/3) to a
  SOFT end at 175 (== 1 mod 3: the letter-1 ray dies but the
  letter-2 continuation exists, 175 -(2)-> 233). The l = 25 witness
  is a separate stem branch (stem + (3,1,1,1,1,2), deep 297 == 0
  mod 3, hard-dead immediately). DEATH CLASSIFICATION at the NAMED
  states only: deep == 0 mod 3 = HARD (111, 297); deep == 1 mod 3 =
  SOFT (175). The 9-letter prefix (4,5,1,1,3,4,2,2,4) carries every
  tight witness through l = 28 (window carriers 13/50, 16/57,
  39/185, 54/258).

  HONEST MINUS UPDATE. The minus-side excursion floor ALSO breaks:
  X_-(21..28) = 43, 45, 47, 48, 50, 51, 54, 55 -- X_-(l) >= 2l
  holds through l = 25, the FIRST MINUS BREAK is at l = 26
  (51 < 52), again at l = 28 (55 < 56); equality at 24, 25, 27.
  L314's minus statement (no break at l <= 24) is range-fenced and
  re-verified here at the bigger budget. Consequence: the naive
  form "the plus excursion floor breaks, the minus holds" is DEAD
  two cells past where it was coined. The surviving sign reads are
  the WALK-level contrast forced by the anchor loop letter
  (B_1^-(r) = r trivially, vs B_1^+(r) a nontrivial
  coast-vs-excurse competition) and the ray fixed point x* = -c
  (L314); both excursion floors break by finite-ray deaths.

  ROUTES. Route 1 = the window census at (28, 59). Route 2 =
  STATE-DEDUPED LEVEL DP (a different algorithm family from path
  enumeration: min letter-sum per state per depth preserves minima
  because letter sums are prefix-monotone; budget 56 exceeds every
  observed value <= 52). The decomposition identity reconciles the
  two OBJECTS exactly at every r <= 28, both signs -- route
  agreement is identity-mediated, not coincidence.

  FENCES (loud). Everything finite l <= 28 / r <= 28. The soft
  continuation 175 -(2)-> 233 -> 155 -> 103 yields candidate
  CEILINGS X_+(29..32) <= 54/55/56/58 -- ceilings only, NO CLAIM;
  other branches may undercut. Hard/soft classification is claimed
  at the named states only. No asymptotic-slope claim on any
  object. The minus values are census facts; no minus-side law is
  claimed.
status: proved
tier: 0
depends_on: [L297, L306, L314]
created: 2026-07-24T01:20:00Z
updated: 2026-10-07T20:18:06Z
---

# theory/wall/wallb/excursion/L324_post_break_floor_law

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L324_post_break_floor_law/_proof|_proof]]: Proof of L324: census completeness at (28, 59), the broken floor
cells by witness plus completeness, the decomposition lemma from
only-loop-into-1 (one line, both signs), the split cells as
coasting arithmetic, the toll re-entry and death classification,
and the minus-side break at l = 26.

[[theory/wall/wallb/excursion/L324_post_break_floor_law/evidence/_index|evidence/]]: Machine evidence for L324: both (28, 59) censuses (15,787,892 /
13,657,201 excursions), the broken floor cells with exact margins,
the state-deduped DP walk floors both signs, the split's exact
equality quantifier and coasting arithmetic, the decomposition
identity, the stem/toll/death mechanism, the minus row with its
first break at l = 26, and planted controls at l = 25 AND l = 27
plus a bound re-cut. Full ~36 s, --quick ~5 s; both exit 0.

***

**Significance.** Four cells past the break, the floor law does not
recover -- and the first genuinely new object distinction of the
stratum appears. Up to r = 24 the walk diagonal and the excursion
floor could be conflated because they happened to agree on the cells
anyone quoted; the equality quantifier here is exact -- within
1 <= r <= 24 the two objects agree ONLY at r in {18, 20, 21, 22, 23,
24} -- and from r = 25 anchor coasting drives them apart. (An earlier
display of this row quantified the agreement as "on r <= 24"; that
was false as literally quantified -- the corpus's own X_+(13) = 28
against B_1^+(13) = 26 contradicts it -- and the statement above
carries the corrected quantifier.) The
decomposition lemma (the walk-floor corollary of L297's EX0, restated
with its one-line proof at both signs) is the page's durable tool: it
reduces every walk floor to loop-coasting against the excursion table,
exposes the anchor loop letter e_loop(c) = v_2(3 + c) as THE sign
datum of the family, and turns two-route agreement into an identity
rather than a coincidence. The honest minus update retires a tempting sign
contrast: both excursion floors break; what survives as sign reads
are the anchor letter and the ray fixed point.

**Conventions.** Map: the odd full-extraction (Syracuse-type) U_c at
q = 3, both signs c = +-1, as fixed by the shared tools package and
the settings of
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]] (the
ledger), [[theory/wall/wallb/excursion/L306_window_extension/_index|L306]]
(the extended windows), and
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]] (the break
this row continues past); letters are 2-adic valuations of 3u + c;
walk words print anchor-first in WALK order. All floor, margin, and identity
comparisons are exact integer or rational arithmetic; decimal
margins are displays only.

**Scope.** Finite: l <= 28, r <= 28, census budget E <= 59. The
forecast ceilings for l = 29..32 are upper bounds read off one soft
continuation, not values. Death classification at the named states
111, 297, 175 only (the general mod-3 dichotomy -- states == 0 mod 3
have no predecessors, states == 1 mod 3 lose only the letter-1
continuation -- makes the named-states restriction a safe
underclaim).

**Area frame.** [[theory/wall/_index|The wall chapter's object honesty four
cells past the break: the walk diagonal and the excursion floor are
proved distinct with the corrected equality quantifier disclosed, the
anchor loop letter v_2(3 + c) is exposed as the family's sign datum, and
the tempting sign contrast is retired — both floors break]].

**Standing.** Proved at the stated ranges; the evidence suite re-runs both
censuses at (28, 59), the post-break floor cells with exact margin fractions,
the state-deduped DP at both signs, the split's equality quantifier and coasting
arithmetic, the decomposition identity from independent B and X tables (with the
only-loop-into-1 sweep), the unique tight witnesses on the 19-letter stem, the
toll re-entry pricing, the hard/soft deaths at the named states, the
prefix-family carrier counts, the minus row with its first break at l = 26, and
planted-violator controls at l = 25 AND l = 27 (the 26..28-range control cell
that the frozen record had left owed) plus a bound re-cut. Two authoring house
rules carried from this row's verification history: transcribe machine numerics
VERBATIM into prose (every display slip in this row's history came from
paraphrase-time embellishment, none from the recorded facts), and attest
byte-stability from stdout only (a harness may write timing to stderr by design;
a 2>&1 capture false-alarms the attestation). The open faces are recorded at
[[research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp/_index|doors/frontier_rung_dp]]
and
[[research/wall/wallb/excursion/post_break_floor_law_l324/doors/floor_law_extension/_index|doors/floor_law_extension]].

## Roadmap

- [x] Proved at the stated ranges: the post-break floor cells
  (X_+(25..28) = 48/50/51/52, no re-certification), the
  walk/excursion split at r = 25, 26 by anchor coasting, and the
  decomposition lemma exposing e_loop(c) = v_2(3 + c) as the
  family's sign datum.
- [x] Mechanism pinned: unique tight witnesses on the 19-letter
  stem, the toll re-entry off the l = 23 node, hard/soft deaths at
  the named states; the honest minus update (first minus break at
  l = 26) retires the naive sign contrast.
- [x] Evidence green: both (28, 59) censuses, the state-deduped DP
  second route reconciled by the decomposition identity, planted
  controls at l = 25 and l = 27, and a bound re-cut.
- [x] Disclosed repair carried: the equality quantifier within
  r <= 24 is corrected to exactly r in {18, 20, 21, 22, 23, 24}.
- [ ]
  [[research/wall/wallb/excursion/post_break_floor_law_l324/doors/floor_law_extension/_index|floor_law_extension]]
  open: deciding l >= 29 needs a fresh census at B_cert(32) -- the forecast
  prints ceilings only, author work for a new claim.
- [ ]
  [[research/wall/wallb/excursion/post_break_floor_law_l324/doors/frontier_rung_dp/_index|frontier_rung_dp]]
  open: seed the state-deduped DP at the eleven frontier rungs, both signs,
  r <= 26; gate 0 is the committed r <= 7 rung tables.
- [ ] Tier 0: author-recorded; verification is due before any other
  line of work consumes this row.

**Next:**

1. Independent fresh-context verification to earn tier 1; the
   recorded pressure points are the equality quantifier and the
   census completeness at (28, 59).
2. Run the frontier-rung DP with gate 0 first -- the cheapest new
   terrain this stratum opens, feeding L314's mechanism-template
   question.
3. Extend the floor law past l = 28 as a new claim, carrying the
   stratum's control discipline (planted violators at the new
   lengths, a bound re-cut, a preds-independent second route).

## Research

Approaches and exploratory work concerning L324 are collected in
[[research/wall/wallb/excursion/post_break_floor_law_l324/_index|its research collection]].
