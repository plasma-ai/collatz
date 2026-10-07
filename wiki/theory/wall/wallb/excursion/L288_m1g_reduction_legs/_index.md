---
name: theory/wall/wallb/excursion/L288_m1g_reduction_legs
desc: |
  L288 (M1-G reduction legs): the all-ones open B_1^c(r) = s r
  reduced to a port statement. RX1 port identity, exact both
  signs: 2^E = 3^r w_r prod(1 + c/(3 w_i)) on every INTO-1 chain
  -- all-ones optimality IS port maximization at +1, the factor
  floor at -1; RX2 cheap-letter tower (letter-1 runs live exactly
  on the -1 mod 3^L tower); RX3 congruence-relaxation blindness
  (weight-1 self-loop at -1 mod 3^k, every k). Named consequence:
  the excursion reduction iff. Proved; map: Syracuse-type U_c.
tags: []
sources: []
id: L288
statement: |
  Setting (the odd full-extraction map, both signs; the shared
  tools package fixes charter C, shortcut T, and Syracuse, and
  step counts are never compared across maps): for c in {+1, -1},
  U_c(u) = (3u + c) / 2^{e(u)} on odd u >= 1, with letter
  e(u) = v_2(3u + c). An INTO-1 chain of depth r is a sequence
  w_r -> w_{r-1} -> ... -> w_0 = 1 with w_{i-1} = U_c(w_i),
  letters e_i = e(w_i), letter sum E = e_1 + ... + e_r. B_1^c(r)
  is the minimum letter sum over depth-r INTO-1 chains; the loop
  letter is s = v_2(3 + c) (2 at c = +1, 1 at c = -1), realized by
  the fixed point U_c(1) = 1.

  RX1 (PORT IDENTITY, both signs). For every depth-r INTO-1 chain,
  exactly 2^E = 3^r w_r prod_{i=1}^{r} (1 + c/(3 w_i));
  equivalently, cleared to integers,
  2^E prod_{i=0}^{r-1} w_i = prod_{i=1}^{r} (3 w_i + c) with
  w_0 = 1. At c = +1 every factor 1 + 1/(3 w_i) <= 4/3 with
  equality iff w_i = 1, and w_r >= 1, so an undercut E <= 2r - 1
  exists iff some integer-realized depth-r chain has
  w_r prod_{i}(1 + 1/(3 w_i)) <= (4/3)^r / 2, with equality
  exactly at E = 2r - 1 (strict inequality characterizes
  E <= 2r - 2): all-ones optimality B_1^+(r) = 2r is exactly the
  statement that the pure anchor ride maximizes w_r-adjusted port
  mass among integer-realized chains. At c = -1 the all-ones
  factor 1 - 1/3 = 2/3 is the factor floor; the all-ones rides
  realize 2^E = (3 + c)^r exactly at both signs, so the two signs'
  baseline rides occupy OPPOSITE ends of the port range
  (B_1^-(r) = r vs B_1^+(r) = 2r, machine-verified r <= 8 both
  signs by independent breadth-first search).

  RX2 (CHEAP-LETTER TOWER, stated at c = +1 only). An odd u_0
  admits L consecutive letter-1 predecessor steps iff
  u_0 == -1 (mod 3^L); oddness forces u_0 = 3^L t - 1 with t even,
  and the run is then exactly u_j = 2^j 3^{L-j} t - 1
  (j = 0, ..., L), all letters 1. The deep end u_L = 2^L t - 1 is
  the SMALL end -- each letter-1 backward step contracts by 2/3 --
  and the run continues past L iff 3 divides t. The letter-1 mass
  lives on the -1 mod 3^L tower: the 3-adic mirror, at the other
  prime, of the v_2(n + 1) ladder at n == -1 mod 2^K.

  RX3 (CONGRUENCE-RELAXATION BLINDNESS, stated at c = +1 only).
  In the sound level-k congruence relaxation of INTO-1 chain
  pricing (nodes = units mod 3^k -- multiples of 3 have no
  predecessors, so the units cover every interior state; edge
  a -> b of weight m iff some odd integer lift of a admits a
  backward step of letter m landing in class b; relaxed prices
  lower-bound true prices), the class -1 mod 3^k carries a
  weight-1 SELF-LOOP at EVERY level k: the odd lifts
  u = 2 3^{k+1} s - 1 admit the letter-1 predecessor
  w = 4 3^k s - 1 == -1 (mod 3^k) with U_+(w) = u exactly, for
  every s >= 1. Hence no fixed-3-adic-level congruence relaxation
  certifies a chain-mean letter bound above 1, while the certified
  truth on real chains is mean 2 (r <= 10; bare cite L272, whose
  named open this claim reduces): all-ones optimality is INVISIBLE
  to congruence data at every finite level, and any all-r proof
  would have had to consume magnitude data (moot: the all-r
  reading is refuted from r = 22, L314) -- RX1's port factors are
  exactly the magnitude data the relaxation discards.

  NAMED CONSEQUENCE (the excursion reduction, an iff):
  B_1^+(r) = 2r for all r iff every excursion of length l (a
  backward chain segment leaving 1 and staying off 1) has letter
  sum >= 2l. The iff is proved as the excursion-decomposition
  corollary of L297. [Resolution bracket: the all-r reading
  is resolved NEGATIVELY at r = 22 (L314); the iff
  itself remains true -- both sides fail together from r = 22 --
  and it is not a live all-r target.]

  FENCES: nothing beyond r <= 10 is claimed by this row's own
  finite legs; RX2 and RX3 are stated at c = +1 ONLY (the c = -1
  mirrors would live at +1 mod 3^L -- unclaimed; the RX2 mirror
  run is probe data only, L <= 8 on L297's evidence); RX3
  kills exactly the DEFINED format class (fixed-level 3-adic
  congruence relaxations), no other format; the port
  reformulation is an equivalence, not progress on truth. [map:
  Syracuse-type U_c at q = 3, INTO-1 anchoring, orbit-order
  letters, both signs as stated]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallb/excursion/L288_m1g_reduction_legs

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_proof|_proof]]: Proof of L288: RX1 by clearing the step relation and
telescoping (three lines), with the exact equality analysis at
both port ends; RX2 by the evolution (u_j + 1) = 2^j 3^(L-j) t of
the 3-adic part along letter-1 backward steps; RX3 by exhibiting
the weight-1 self-loop lifts at -1 mod 3^k and capping the
relaxation's min mean cycle weight at 1.

[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/evidence/_index|evidence/]]: Machine evidence for L288: the port identity on the completed
window (r <= 5, E <= 40, e <= 24; 6,303 + 6,413 chains) with the
mispaired-sign control (468 witnesses), independent BFS baselines
both signs (r <= 8), the 36-tower RX2 battery with sharpness and
maximality controls, and the RX3 self-loop legs (k <= 8) with the
mod-9 exclusivity control. Exact integers; ~0.1 s in --quick and
full (identical); exit 0 = green.

***

**Significance.** The reduction row of the excursion stratum: it
converts the all-ones open — is the pure anchor ride the cheapest
depth-r backward chain at c = +1? — into a statement about one exact
multiplicative object, the port product
prod(1 + c/(3 w_i)). RX1 shows the question IS port maximization;
RX2 locates the only cheap-letter supply (letter-1 runs exist
exactly on the -1 mod 3^L tower, and their deep ends are small — the
saving must be repaid on the descent from the large attach state);
RX3 closes the format door: congruence data at any fixed 3-adic
level carries a weight-1 self-loop and therefore certifies nothing
above chain-mean letter 1, so any proof of all-ones optimality must
consume magnitude data. The named consequence — the excursion
reduction iff — is made exact and modular by the excursion ledger
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]], whose
window certificates carry the certification forward; its all-r
reading was resolved negatively at r = 22, and the resolution
bracket in the statement records that with the iff intact.

**Conventions.** The map is the odd full-extraction (Syracuse-type)
step U_c(u) = (3u + c)/2^{v_2(3u + c)} at q = 3, both signs; the
shared tools package fixes the definitions (this is `syr_step` with
parameters (3, c)), and step counts are never compared across maps.
Chains are read INTO-1 (backward from the anchor 1), letters in
orbit order (deep to shallow). L272 (the named open this row
reduces) and the port-identification terrain it rides in are other
rows' surfaces, cited bare.

**Scope.** RX1 is proved for every INTO-1 chain at both signs (the three-line
telescoping on [_proof.md](_proof.md)); the finite enumeration (r <= 5, E <= 40,
single letters e <= 24, both signs: 6,303 chains at +1, 6,413 at -1,
mispaired-sign control 468 witnesses) is corroboration, not the warrant. RX2's
iff and run form are proved exactly; the tower battery (36 towers, L <= 12) and
the sharpness control (6/6 off-tower starts break in-run) are corroboration.
RX3's self-loop is proved for every level k; the machine leg checks k <= 8 with
three lifts per level plus the exclusivity control (the letter-1 self-loop class
mod 9 is exactly {8} = -1). The sign fence is deliberate: the -1 mirrors of
RX2/RX3 are recorded as a probe only (see the
[[research/wall/wallb/excursion/m1g_reduction_legs_l288/doors/minus_mirror/_index|minus_mirror]]
door) and claimed nowhere.

**Area frame.** [[theory/wall/_index|The wall chapter's reduction discipline:
the all-ones open becomes one exact multiplicative object, the only
cheap-letter supply is located on a single 3-adic tower, and the
congruence format door is closed — any optimality proof must consume the
magnitude data the relaxation provably discards]].

**Standing.** Proved; recorded by the author (tier 0). The proofs
of all three legs are rewritten in full on
[_proof.md](_proof.md); machine evidence re-runs the port identity on
the completed enumeration window, the independent BFS baselines at
both signs, the tower battery with its sharpness control, and the
self-loop legs with the exclusivity control, in exact integer
arithmetic. The excursion reduction's certification story continues
on [[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]] and
its successors in this stratum. On 2026-10-07 the statement's RX3 clause
was corrected from "any proof must consume magnitude data" to "any all-r
proof would have had to consume magnitude data (moot: the all-r reading
is refuted from r = 22, L314)", since
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]] (THEOREM
(the break)) refutes the all-r reading the clause presupposed open. On 2026-10-07 the
FENCES gloss "untested, unclaimed" for the c = -1 mirrors was corrected to
"unclaimed", the RX2 mirror run being probe data only (L <= 8, on the
evidence suite of L297).

## Roadmap

- [x] Proved: RX1 (port identity, both signs, three-line
  telescoping), RX2 (cheap-letter tower iff and exact run form),
  RX3 (weight-1 self-loop at -1 mod 3^k, every level — congruence
  relaxations certify nothing above chain-mean letter 1).
- [x] Evidence green: the completed enumeration window (6,303 +
  6,413 chains, 468 mispaired-sign controls), independent BFS
  baselines to r <= 8 both signs, the 36-tower RX2 battery, and
  the RX3 self-loop legs with the mod-9 exclusivity control.
- [x] Named consequence carried with its resolution bracket: the
  excursion reduction iff is proved (via L297); the all-r reading
  is resolved negatively at r = 22 (L314), both sides failing
  together — the iff is intact, not a live target.
- [ ]
  [[research/wall/wallb/excursion/m1g_reduction_legs_l288/doors/minus_mirror/_index|minus_mirror]]
  dormant: the c = -1 mirrors of RX2/RX3 at +1 mod 3^L — probe data replays the
  run at L <= 8; nothing claimed, nothing downstream consumes it.
- [ ] Tier 0: author-recorded; verification is due before any other
  line of work consumes this row.

**Next:**

1. Independent fresh-context verification to earn tier 1; the
   attack surfaces are the three exact legs and the BFS baselines.
2. Port maximization for all r is refuted from r = 22
   ([[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]]);
   its certification through r = 21 consumed magnitude data (the
   value floor of L297 and L314), as RX3 requires of any proof.
   Nothing on this row remains to attempt in that direction.
3. The minus mirror stays dormant until something downstream
   consumes it — closing it means restating RX2/RX3 at c = -1 with
   proofs and sharpness controls.

## Research

Approaches and exploratory work concerning L288 are collected in
[[research/wall/wallb/excursion/m1g_reduction_legs_l288/_index|its research collection]].
