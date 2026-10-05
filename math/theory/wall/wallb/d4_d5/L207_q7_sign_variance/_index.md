---
name: theory/wall/wallb/d4_d5/L207_q7_sign_variance
desc: |
  L207 (q = 7 sign-variance): the completion-failure set is
  asymmetric in the sign -- (7, +1) attains the bar at EVERY r
  (index-2 subgroup = squares, u* = 4 a square, Hensel), while the
  (7, -1) INTO-1 inventory is EMPTY at every r (2^e mod 7 never 6;
  complete proof, no fence). General law: at a non-Wieferich odd
  prime power, sign-variance iff ord_q(2) is odd -- in the window
  exactly q = 7. q = 3 is symmetric (2 a primitive root): the s1
  reader is constant there. Proved; map: charter family.
tags: []
sources: []
id: L207
statement: |
  Charter family at odd prime power q, sign c in {+1, -1}, on the
  INTO-1 odd domain with ORBIT words and blind bar
  bar_q(r) = (q^r - 2^r)/(q - 2), under the conventions of L206.
  Then: (i) (q, c) = (7, +1): the bar bar_7(r) = (7^r - 2^r)/5 is
  attained at EVERY r >= 1. Proof mechanism: ord_7(2) = 3 and 7 is
  non-Wieferich, so ord_{7^r}(2) = 3*7^{r-1} and the index of <2>
  in (Z/7^r)^* is 2 at every level; in a cyclic group the unique
  index-2 subgroup is the squares; u*_7(+1) = -5^{-1} == 4 = 2^2
  mod 7 is a unit square and Hensel-lifts (p odd) to a square mod
  7^r for every r, so u* in <2> and L206's Lemma B attains.
  Minimal witnesses: r = 1: 1 -> 1 (7 + 1 = 2^3); r = 2:
  167 -> 585 -> 1, ORBIT (1, 12), rho = 9 = bar_7(2), margin
  2^13 - 49*167 = 9; witnesses through r <= 6 replay in full;
  r = 7, 8 carry the exact congruence certificate with
  E_min = 189039 and 541987 (fence stated). (ii) (q, c) =
  (7, -1): the INTO-1 inventory is EMPTY at every r >= 1 -- the
  final step of any chain gives 7 v_{r-1} - 1 = 2^e, forcing
  2^e == 6 mod 7, while 2^e mod 7 cycles {2, 4, 1}. COMPLETE
  proof, all r, NO FENCE; emptiness is strictly stronger than
  bar-failure. (iii) Hence the s1 completion-failure reader is
  SIGN-VARIANT BY TRUTH VALUE at q = 7. General law: at a
  non-Wieferich odd prime power q, sign-variance of the
  completion-failure set occurs iff ord_q(2) is ODD (equivalently
  -1 not in <2> mod q; then c = +1 attains everywhere and c = -1
  is empty everywhere). In the window {3, 5, 7, 9, 11, 13, 17,
  25, 27} the orders are (2, 4, 3, 6, 10, 12, 8, 20, 18): exactly
  q = 7 qualifies. (iv) q = 3 symmetry: both signs attain at
  every r (2 is a primitive root mod 3^r, so <2> is everything;
  c = +1 is L185's attainment theorem, c = -1 the all-ones
  1-loop) -- the s1 reader is CONSTANT at q = 3. Label
  discipline: this row is SIGMA-VARIANT only; the sign-consuming
  label additionally requires a forced-orbit-consequence step,
  which this row does not claim (that object is L208(iii)) [map:
  charter family, INTO-1 odd domain, ORBIT words]
status: proved
tier: 0
depends_on: [L206]
created: 2026-07-24T03:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L207_q7_sign_variance

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_proof|_proof]]: Proof of L207: (i) by the index-2/squares argument at 7^r with
Hensel lifting and L206's Lemma B; (ii) by the final-step
congruence against the period-3 cycle of 2 mod 7; (iii) by the
unique-involution criterion in cyclic groups combined with
Theorem D; (iv) by 2 generating (Z/3^r)^*.

[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/evidence/_index|evidence/]]: Machine evidence for L207, the q = 7 legs vendored as
re-derivations: the order lift ord_{7^r}(2) = 3*7^{r-1}, index-2
and square-membership criterion legs, both committed witness
replays with margin, the r = 7, 8 fence certificates
(E_min = 189039, 541987), full-period emptiness scans for
(7, -1), the ord-odd law equivalence at all 9 window bases, the
q = 3 symmetry legs, and the point-coordinate identity.

***

**Significance.** The door-5 program's sign-variance verdict: the
first exhibit of a completion reader whose TRUTH VALUE distinguishes
the two signs of the charter family. At q = 7 the same word class
(all-ones prefix, any depth) completes INTO 1 on the +1 side and has
literally no INTO-1 realization on the -1 side. The general law
reduces the phenomenon to one bit of group theory -- the parity of
ord_q(2) -- via
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]'s
Theorem D. The q = 3 clause localizes why the margin program's
cycle-3 gap object died sign-blind: 2 generating (Z/3^r)^* is an
arithmetical accident of the base 3, not a structural sign-blindness
of completion readers -- at q = 7 the identical reader is maximally
sign-variant.

**Conventions.** The pair-protocol block and ORDER-COUPLING LINE of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]] bind every
tuple on this page. Order-coupling compliance for this row: the datum
is realizability of word classes; the power-residue condition decides
realizability and is stacked into no certificate; no certificate is
emitted.

**Fragment control (mandatory bracket on the asymmetry source).** The
source of the asymmetry is exponent-constrained solvability of
2^e == c mod q^r -- group theory about <2>, decidable at port-depth
zero. The label on this row is SIGMA-VARIANT only: the sign-consuming
label's forced-orbit-consequence step is NOT claimed here; that
statement is
[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]](iii), a
separate object.

**Cross-references.** (a)
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]]'s fence set {q :
q - 1 a 2-power} = {3, 5, 9, 17, 33, ...} is a subset of the symmetric side
here: q - 1 = 2^s forces 2^s == -1 mod q, so -1 in <2> -- the same arithmetic
gate reached from the opposite face (its schema-failure witnesses ride cycles;
this row's object is INTO-1 realization). The cross-reference carries no proof
load. (b) Point-coordinate reading (consumed, not owned): in these conventions
the letter IS a point coordinate -- e(v) = nu_2(q v + c) = v_2(v + c/q), the
2-adic distance from v to the map's odd pole -c/q (at q = 3, c = +1: -1/3); the
all-ones word class is the 1/2-shell |v + c/q|_2 = 1/2. Whether the dichotomy of
this page instantiates a point-fixed truth-flip was flagged upward as candidate
input rather than claimed; the flag is resolved by
[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]], which proves the
flip with the point held fixed. The
[[research/wall/wallb/d4_d5/q7_sign_variance_l207/doors/point_coordinate_reading/_index|point_coordinate_reading]]
door records the graduation. (c) Clause (ii) is door-relevant on L147's side:
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence/_index|L147's q7_cycle_existence door]]
records that no M_{7,-1} cycle is known, with the r = 1 emptiness its
only proved datum independent of this row; the all-r INTO-1 emptiness
of (ii) bars any integral cycle of M_{7,-1} from passing through 1,
so the door's open question reduces to anchor-free cycles. The door's certified
consumption set for S_cyc stays {3, 5} either way -- this edge, like
(a), carries no proof load.

**Scope and fences.** Clause (ii) carries no fence: the emptiness
proof is unconditional at every depth. Clause (i)'s replays are
fenced exactly as L206's chart (the r = 7, 8 cells carry the exact
congruence certificate, E_min = 189039 and 541987, in place of a
replay). The general law of (iii) is scoped to non-Wieferich odd
prime powers -- at Wieferich bases the completion terrain is
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]]'s object.

**Area frame.** [[theory/wall/_index|The wall chapter's first sign-variance
exhibit in the completion terrain: one reader whose truth value
splits the two signs — bar-attained at every depth on the plus side,
inventory-empty at every depth on the minus side — carried with the
label discipline kept loud: sigma-variant only, never sign-consuming;
the forced-orbit flip is the sibling row's object]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The claim survived two prior independent
adversarial verifications rebuilt away from here: a fresh-context
refutation attempt (the source record's frozen verification
report; a parallel grading record files the same subject under another
letter) whose
strongest attack was witness surgery on the committed replays
hunting an arithmetic slip, all exact, plus an independent backward
scan of the emptiness; and a later from-scratch adversarial pass
that re-derived the order lift, ran full-period scans through
r <= 8, verified the law equivalence at all 9 window bases, and
confirmed the no-fence claim on (ii) is honest. That pass also
called the label delineation exemplary -- the sigma-variant /
sign-consuming distinction is kept loud here. Neither verdict
transfers tier. The machine evidence of this folder vendors the
q = 7 legs as re-derivations (criterion membership, full-period
scans, both witness replays, the fence values, the law equivalence,
the q = 3 symmetry, and the coordinate identity of (b)); the
144-cell chart context lives in
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]'s
evidence.

## Roadmap

- [x] Proved: (7, +1) attains the bar at every r (index-2/squares
  plus Hensel); the (7, -1) INTO-1 inventory is empty at every r --
  complete proof, no fence.
- [x] The general law delivered: at non-Wieferich odd prime powers,
  sign-variance iff ord_q(2) is odd -- exactly q = 7 in the window;
  q = 3 is symmetric, localizing why the cycle-3 gap object died
  sign-blind.
- [x] Label discipline kept loud: SIGMA-VARIANT only; the
  sign-consuming forced-orbit-consequence step is L208(iii)'s
  object, not claimed here.
- [x] Evidence leg green (all q = 7 legs vendored as
  re-derivations); adversarially hardened, with no prior scrutiny
  transferring as tier.
- [ ]
  [[research/wall/wallb/d4_d5/q7_sign_variance_l207/doors/point_coordinate_reading/_index|point_coordinate_reading]]
  -- dormant: the flip question graduated to L208; what remains is the
  coordinate-as-atom continuation, owned by the flip-atom stratum outside this
  row.
- [ ] Tier re-grade: filed tier 0; consumes L206 and is read by the
  door's sign-variance verdict.

**Next:**

1. Area verification ceremony, after the root row L206 -- this row
   consumes its conventions block and Theorem D.
2. Any push on the point-coordinate reading belongs to the
   flip-atom stratum (L255-L258); record it there, not on this
   dormant door.

## Research

Approaches and exploratory work concerning L207 are collected in
[[research/wall/wallb/d4_d5/q7_sign_variance_l207/_index|its research collection]].
