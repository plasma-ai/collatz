---
name: theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip
desc: |
  L208 (point-fixed truth-flip at p_3 = -1/3): with the 2-adic
  point held fixed, its 1/2-shell S_3 = {x odd : x == 3 mod 4} is a
  single-letter ASCENT class for the +1 map and a DESCENT zone for
  the -1 map, and the first-exit comparison of integral orbits
  flips (exit above entry at +1 after exactly nu_2(x+1) - 1 steps,
  below entry at -1). Universal reversal iff q = 3; covariant
  controls sign-blind (x = 1 fence). NOT an OLA-2 kill. Proved;
  map: shortcut T on the charter family.
tags: []
sources: []
id: L208
statement: |
  Shortcut map T_{q,c}(x) = (qx + c)/2^{e_{q,c}(x)} with
  e_{q,c}(x) = nu_2(qx + c), on positive odd integers, q an odd
  prime power, c in {+1, -1}, under the conventions of L206.
  Coordinate identity: for the 2-adic point p_{q,c} = -c/q (the
  map's odd pole), v_2(x - p_{q,c}) = nu_2(qx + c) = e_{q,c}(x) --
  the letter IS the point coordinate. The 1/2-shell of a point p,
  S = {x odd : v_2(x - p) = 1}, is a set of 2-adic points,
  independent of any map. Fix p_3 = -1/3 (the pole of T_{3,+1});
  its 1/2-shell among positive odd integers is
  S_3 = {x odd : x == 3 mod 4}, one clopen coset 3 + 4 Z_2
  (Lemma S), and every climb anchor x = 2^t(2w+1) - 1 with t >= 2
  lies in it. THEOREM (q = 3 core, both sides exact, the point
  held fixed): (i) c = +1 on S_3: e = 1 and
  T_{3,+1}(x) = (3x+1)/2 > x -- a single-letter ASCENT class,
  per-step log-gain log 3 - log 2 > 0 (3 > 2). (ii) c = -1 on the
  SAME S_3: e >= 2 (3x+1 == 2 mod 4 forces 3x-1 == 0 mod 4), so
  T_{3,-1}(x) <= (3x-1)/4 < x for every x >= 1 -- a DESCENT zone,
  per-step log-gain <= log 3 - 2 log 2 < 0 (3 < 4).
  (iii) (forced-orbit consequence) For x = 2^s u - 1 in S_3
  (u odd, s = nu_2(x+1) >= 2): the T_{3,+1}-orbit stays in S_3 for
  exactly nu_2(x+1) - 1 steps (closed form
  x_i = 3^i 2^{s-i} u - 1) and exits with first-exit value > x;
  the T_{3,-1}-orbit exits S_3 in finitely many steps with
  first-exit value < x. The first-exit comparison against the
  entry value FLIPS with the point held fixed. GENERAL q
  (machine-checked at q in {3, 5, 9}, both signs): the letter
  statement "e = 1 on S_q" flips at EVERY odd q (e_{q,+1} = 1 by
  the shell definition, e_{q,-1} >= 2 by the mod-4 argument); the
  order statement "T > x on S_q" flips at every charted q (descent
  witnesses T_{5,-1}(5) = 3, T_{9,-1}(9) = 5); the UNIVERSAL
  REVERSAL of (ii) -- every shell
  point descends -- holds iff q = 3, since e >= 2 forces
  (qx-1)/4 < x for all x >= 1 iff q < 4 (in-shell ascent witnesses
  T_{5,-1}(17) = 21 > 17, T_{9,-1}(5) = 11 > 5). COVARIANT
  CONTROLS (no flip when the point transports): "e_{q,-1} = 1 on
  the 1/2-shell of +1/q" is TRUE at q in {3, 5, 9}, and at q = 3
  the map T_{3,-1} ascends on the shell of +1/3 for every shell
  member x > 1 -- x = 1 lies on that shell and is the trivial
  fixed point T_{3,-1}(1) = 1, the sole exception (fence). The
  core theorem's class S_3 excludes x = 1 (1 == 1 mod 4). Status:
  a SIGMA-VARIANT TRUTH-FLIP WITH FORCED-ORBIT CONSEQUENCE; NOT a
  kill of the nonlinear-observable door -- transport-covariant
  readings are sign-blind, and non-covariant instances exist [map:
  shortcut T on the charter family, full extraction]
status: proved
tier: 0
depends_on: [L206, L207]
created: 2026-07-24T03:10:00Z
updated: 2026-10-07T22:44:36Z
---

# theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_proof|_proof]]: Proof of L208: the coordinate identity in one line; Lemma S (the
shell as the clopen coset 3 + 4 Z_2); the q = 3 core (i)-(iii)
with the closed form and exit count; general-q scoping (universal
reversal iff q = 3, exact witnesses); the dual ball; the
covariant controls with the x = 1 fence; the mirror-control
delineation of bookkeeping from content; the absorption
statement.

[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/evidence/_index|evidence/]]: Machine evidence for L208, the full battery rebuilt: mirror
control first (family trap, mu-table, sign-blind transport),
letter and order flips on the fixed shell at q in {3, 5, 9},
first-exit legs with closed form and exact run count (big
members, edge s = 2), the dual ball, the FENCED covariant
controls with the x = 1 exhibit asserted positively, the
bookkeeping demonstrator, the absorption leg, and the Lemma S +
coordinate-identity legs vendored as re-derivations.

***

**Significance.** The first theorem of the point-coordinate reading:
a statement quantified over a FIXED set of 2-adic points whose truth
value flips under sign-swap of the map. The reference object
p_3 = -1/3 does not move when the map moves -- that is what
distinguishes this flip from the covariant dichotomy of
[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|L207]], whose index
-c/q transports with the map (the L147-schema contrast:
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]]'s
witnesses ride cycles, L207's dichotomy rides a covariant index,
this row holds the point fixed -- strictly new content). The flip is
carried by the order/orbit consequence at the fixed point: the same
shell is an ascent class for one sign and a descent zone for the
other, with the first-exit comparison of integral orbits reversing.
It resolves the flag raised at L207's cross-reference (b) -- the
point-coordinate reading does instantiate a point-fixed truth-flip.
It is NOT a kill of the door: every transport-covariant reading is
sign-blind (the covariant controls verify this), so the door neither
pivots nor folds on this row.

**Conventions.** The pair-protocol block and ORDER-COUPLING LINE of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]] bind every
tuple on this page. The map here is the shortcut form T_{q,c} on
positive odd integers with full extraction (the shared `tools`
package fixes the definitions); letters are the extraction exponents
e. Order-coupling compliance for this row: the shell hypothesis is a
2-adic SELECTION of the class studied; the conclusions are order
statements (archimedean comparisons along integral orbits) and
realization facts; no congruence coordinate is stacked into any
linear certificate, and no certificate is emitted.

**The coordinate identity and Lemma S.** For odd x,
v_2(x - p_{q,c}) = v_2(x + c/q) = nu_2(qx + c) = e_{q,c}(x), since q
is a 2-adic unit -- the next division depth of a map at x is the
2-adic distance from x to that map's own pole. This identity is
stated at [[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|L207]]'s
cross-reference (b) and consumed here (it is also a one-line 2-adic
fact, re-derived independently in this folder's evidence). Lemma S
is the citation form in the metric normalization |2|_2 = 1/2: the
shell {xi in Q_2 : |xi + 1/3|_2 = 1/2} is the single clopen coset
3 + 4 Z_2, whose positive odd integer points are exactly S_3, and
every climb anchor 2^t(2w+1) - 1 with t >= 2 belongs to it. The
mint of the coordinate formalism is owned upstream; this row
consumes the coordinate only.

**Mirror-control leg (delineation of bookkeeping from content).**
The battery runs the mirror control FIRST, because a family-indexed
mirror statement is the known trap: on the family
F_- = {2^t(2w+1) - 1} the naive swap quantity nu_2(3x - 1) is 2
uniformly for t >= 3 and w-varying at t = 2 (values {3, 4, 5}
occur: nu_2(3x - 1) = 3 + nu_2(3w + 1) there),
while the mu-mirrored family F_+ = {2^t(2w+1) + 1} restores
nu_2(3x - 1) = 1 uniformly. The full mu-table (map sign x family
tail) shows simultaneous mu preserves all letter/order data -- the
sign-blind transport. The delineation: "family F_- sits at distance
1/2 from p_3" mentions no map and flips under mu of the FAMILY
alone -- it is bookkeeping. The theorem quantifies over the FIXED
shell (no family occurs in its statement); its flip is under
map-swap with the point held fixed, and under simultaneous mu it
transports covariantly, as it must. The sign content is the
order/orbit consequence at the fixed point, not the family-pole
incidence.

**The absorption statement (bar language, exact).** The binding face
of the dsc1 kill -- the climb anchors with odd-step log-gain
+K(log 3 - log 2) (families per L167) -- lives inside S_3. At the
fixed point p_3, sign-swap does not transport that gain: it reverses
it (per-step response log 3 - log 2 > 0 becomes
<= log 3 - 2 log 2 < 0, both strict by the integer comparisons
2 < 3 < 4). A sign-consuming argument must read exactly this
pairing -- the orbit's order behavior relative to a fixed 2-adic
reference point; every transport-covariant reading is sign-blind.

**The x = 1 fence (custodial).** The covariant
control's ascent clause is fenced to x > 1: x = 1 lies on the
1/2-shell of +1/3 (v_2(3*1 - 1) = 1) and T_{3,-1}(1) = 1 is the
trivial fixed point -- it does not ascend. An earlier form of that
sentence carried no fence while the machine leg silently guarded
x > 1; an adversarial verification refuted the unfenced sentence at
exactly this point, and the fence was filed as the repair (the
boundary note follows the precedent of L234's x = 1 remark). x = 1
is the ONLY exception on that shell: for x == 1 mod 4 with x > 1,
e_{3,-1}(x) = 1 and (3x-1)/2 > x strictly. The core theorem
(i)-(iii) is unaffected -- its class S_3 = {x == 3 mod 4} excludes
x = 1 -- but the adjacency is stated loudly here because the
boundary sits one coset away from the theorem's hypothesis.

**Label discipline (fragment control).** Filed as SIGMA-VARIANT TRUTH-FLIP WITH
FORCED-ORBIT CONSEQUENCE: the flip (i)-(ii) plus the orbit consequence (iii) on
integral orbits. Whether the row takes the sign-consuming label is the
countersign call of the formalism's owner (the coordinate mint and its
four-formalism identification are upstream property; this row consumes the
coordinate only). That owner,
[[theory/wall/chains/L234_wall_datum_point/_index|L234]] (proved, tier 0),
files this shell flip in section 6 of its proof page as sigma-variant
confirmed, sign-consuming NOT ESTABLISHED (the selector is blind); the
[[research/wall/wallb/d4_d5/point_fixed_truth_flip_l208/doors/sign_consuming_label/_index|sign_consuming_label]]
door holds what would still move the label. What is NOT claimed: no kill of the door; the
associated raw scalar observable (the point coordinate consumed as a bare
potential, s4) FAILED the bar by reduction -- v_2(x -+ 1/q) = nu_2(qx -+ 1) are
nu_2 of affine forms, standard potentials of the killed class (the machine
verdict is row-adjacent data in
[[theory/wall/wallb/d4_d5/L209_word_only_kill/_index|L209]]'s evidence). The theorem is
terrain, not a certificate atom; no certificate is emitted.

**Scope and fences.** (i)-(iii) are complete proofs on their stated
classes -- no fence. The general-q clause is machine-checked at
q in {3, 5, 9} with grids to ~2^181 and is scoped by that window
(the "universal reversal iff q = 3" equivalence is proved for all q,
the flip instances are charted); the covariant control carries the
x = 1 fence above. The continuation of the point-coordinate program
-- the anchor-product law, the stabilization theorem, and the
flip-atom stratum -- is the business of L250, L251, L252 and
L255-L258, not of this row.

**Area frame.** [[theory/wall/_index|The wall chapter's one strictly-new
sign atom in the point formalism: a statement quantified over a FIXED
2-adic shell whose truth value flips under map sign-swap, forced-orbit
consequence included — held next to the honesty that every
transport-covariant reading stays sign-blind, so the door neither
pivots nor folds on this row]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. This card describes earlier independent
adversarial scrutiny, none of it with a record retained in this
repository (subject paths and date, scope, verdict, grade), so none
of it confers a tier: two verifications performed outside this
repository, described as run against the FENCED form this page
states; a fresh-context refutation attempt that re-derived the
closed form, the exit count, the descent leg, and Lemma S by hand,
swept every battery statement against small-x boundaries, and
returned a split verdict -- the core (i)-(iii) and the battery
REFUTATION-FAILED, the covariant control's then-unfenced ascent
SENTENCE refuted-as-written at x = 1, repaired by the custodial
fence this page carries; and a later from-scratch adversarial pass
on the fenced form that attacked the exit count at the off-by-one,
checked the edge s = 2, verified the big members 3*2^181 - 1 and
5*2^200 - 1, proved x = 1 is the only shell exception (grid to
10^5), and verified the machine guard is real. The coordinate
identity consumed from L207's cross-reference (b) was re-derived
independently in the last two passes as a one-line 2-adic fact, and
is re-derived again in this folder's evidence. The machine evidence
rebuilds the full battery (mirror-control leg first, then the letter,
order, exit, dual-ball, covariant-control, and bookkeeping legs) and
vendors the Lemma S legs as re-derivations; the fence's
counterexample is asserted positively (x = 1 on the shell, fixed).
On 2026-10-07 the proof's section 3 was completed: the "only if" half
of "universal reversal iff q = 3" was argued only by the failure of
the bound (qx-1)/4 < x for q > 4 and the ascents at q = 5, 9, and it
now exhibits an in-shell ascent at every odd q > 4
(x == 5 q^(-1) mod 8, x > 1, with e = 2 exactly); the statement is
unchanged.

## Roadmap

- [x] Proved: the point-fixed truth-flip at p_3 = -1/3 -- the same
  shell S_3 is a single-letter ascent class at +1 and a descent
  zone at -1, with the first-exit comparison of integral orbits
  reversing (the forced-orbit consequence).
- [x] General-q scoping delivered: the letter and order statements
  flip at every charted q; universal reversal iff q = 3; covariant
  controls sign-blind with the x = 1 fence stated loudly.
- [x] Evidence leg green: full battery rebuilt, mirror control
  first, big members to ~2^181, the fence counterexample asserted
  positively.
- [x] Adversarially hardened in the fenced form: the one real
  refutation ever found (the unfenced covariant-control sentence) is
  repaired by the custodial fence this page carries; no prior
  scrutiny transfers as tier.
- [ ]
  [[research/wall/wallb/d4_d5/point_fixed_truth_flip_l208/doors/sign_consuming_label/_index|sign_consuming_label]]
  -- dormant: the coordinate formalism's owner L234 (proof section 6) files
  this flip sigma-variant confirmed, sign-consuming NOT ESTABLISHED; only the
  flip-atom program could move that label.
- [ ] Tier re-grade: filed tier 0.

**Next:**

1. Area verification ceremony, after L206/L207 -- the row consumes
   both, and the fenced-form history gives the verifier the exact
   boundary (x = 1, the s = 2 edge, the exit-count off-by-one) to
   re-attack.
2. The label adjudication moves only through the continuation
   program (anchor-product law and stabilization, then the
   flip-atom stratum): a sign-consuming certificate schema built on
   the fixed-point pairing earns it; a reduction of every such
   schema to a covariant or affine reading refuses it.

## Research

Approaches and exploratory work concerning L208 are collected in
[[research/wall/wallb/d4_d5/point_fixed_truth_flip_l208/_index|its research collection]].
