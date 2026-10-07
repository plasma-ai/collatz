---
name: theory/g2_divergence/L396_carry_deep_sat_reduction
desc: |
  L396 (the CARRY depth split, re-scoped -- kill(CARRY) <=
  kill(CARRY-DEEP) AND kill(CARRY-SAT(D))): the CARRY face splits
  exhaustively by whether orbit depths are bounded, and any
  realization carries (F1) ramp density (ascent share > 2 - log2 3
  eventually); the deep-entry floor (F2), the patched telescope
  (F3), the survivor-class reading, the census value D(6) = 6 and
  the companions are its open part, not proved in this tree. The
  CARRY program's carrier row; the conditional template L566 shares
  its depth split by classical logic and consumes none of its
  results. Map: T.
tags: []
sources: []
id: L396
statement: |
  Setting as in L325: the CARRY face is the never-cofinally-tame
  branch of the G2' working decomposition -- the hypothetical
  divergent positive T-orbits that, for every W, have only finitely
  many W-tame times. (DEPTH SPLIT): kill(CARRY) <= kill(CARRY-DEEP)
  AND kill(CARRY-SAT(D)) over all D: if no hypothetical divergent
  T-orbit realizing the CARRY face has unbounded orbit depths
  (CARRY-DEEP killed) and, for every depth bound D, none has all
  orbit depths <= D (CARRY-SAT(D) killed), then kill(CARRY) holds
  -- the split is exhaustive by logic. (F1) RAMP DENSITY: any
  CARRY realization, with n1_p = #{j < p : v_j = 1} its ascent
  steps among its first p odd points, has n1_p/p > 2 - log2 3 for
  all large p; in particular its ascent-step density is
  >= 2 - log2 3 cofinally. OPEN (not proved in this tree): (F2)
  the deep-entry floor and (F3) the discounted telescope with its
  boundary term patched, as forced structure on every CARRY
  realization; the survivor-class reading -- the reduction's
  windowed survivor R_S is A survivor, not THE survivor, the
  run-count windows Q_S and the class {s_2(x+1) <= S} also passing
  both fences; the census correction of the D(sigma) = 1 + R(sigma)
  law at sigma = 6 (D(6) = 6); and the companions (the updraft
  cluster -- the U-R equivalence theorem and the ascent horizon --
  and the germ-ledger cluster -- the depth floors).
status: proved
tier: 0
depends_on:
  - L325
created: 2026-07-24T12:10:00Z
updated: 2026-10-07T20:23:52Z
---

# theory/g2_divergence/L396_carry_deep_sat_reduction

[[theory/g2_divergence/_index|..]]

***

**Significance.** This is the carrier row of the CARRY program:
the depth dichotomy every downstream CARRY object rides. The CARRY
face itself is
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e)'s
never-cofinally-tame residual, consumed as the face definition. The
conditional branch template
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (refuted
as stated and re-scoped in place) shares its depth split by classical logic
and consumes none of its results; the conditional funnel transfer
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]]
(refuted as stated and re-scoped in place, with no funnel identification
asserted) is posed on the DEEP side this claim names. The split
itself is logically exhaustive (bounded or not); the claim's
proved content beyond it is (F1), with the rest of the forced
structure and the repaired survivor reading in its open part.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L396 as the carrier row of its CARRY program: the exhaustive depth
dichotomy with its repaired forced structure, which every downstream
CARRY object rides]].

**Standing (a repaired reduction proposal, recorded honestly).**
Recorded by its author; tier 0. The source row was a reduction
PROPOSAL that survived one repair round: the telescope's boundary
term was patched, the survivor-uniqueness over-claim was refuted
and re-stated (R_S is A survivor -- the fences do not single it
out), and the census law was corrected at sigma = 6. The
forced-structure legs (F1)/(F2) are three-line arguments that
were never given a fresh independent pass -- the cheapest owed
item on the CARRY board, and this claim's first door. (F1)'s
argument is written out in the tree: under the CARRY hypothesis
the odd-point arrival times are W-tame for W = 0 exactly when
R_p <= 1, so R_p > 1 eventually and e_p < p log2 3, while
e_p >= n1_p + 2(p - n1_p) gives n1_p > (2 - log2 3) p; (F2) and
(F3) have no argument in the tree. On 2026-10-07 the statement
was re-scoped to what the tree proves, the depth split and (F1),
moving (F2), (F3), the survivor-class reading, the census value
D(6) = 6 and the companions clause into its open part.

**Doors.**
[[research/g2_divergence/carry_deep_sat_reduction_l396/doors/forced_structure_pass/_index|forced_structure_pass]]
(the (F1)/(F2) fresh pass) and
[[research/g2_divergence/carry_deep_sat_reduction_l396/doors/survivor_gate/_index|survivor_gate]]
(the survivor-class gate: target a CLASS, with its two named items, the gate
lemma and the sigma-indexed census statement).

**How to verify.** The claim's warrant is compositional over its
named inputs; no machine leg can add content to a quotation, so
this page carries none. The reader's checklist: (1) the DEPTH
SPLIT is exhaustive by propositional logic alone — orbit depths
are bounded by some D or they are not; check the statement claims
nothing stronger for it. (2) (F1) is the only
forced-structure clause asserted; check the counting in Standing
(R_p > 1 eventually, and every non-ascent odd step carries
v_j >= 2). (3) (F2), (F3), the survivor reading (NON-uniqueness:
Q_S and {s_2(x+1) <= S} also pass both fences — the weaker, honest
form of the refuted over-claim), the census correction and the
companions sit in the statement's OPEN part — confirm the statement
asserts none of them.
(4) The owed fresh pass on (F1)/(F2) is carried as the
forced_structure_pass door; the conditional template
([[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]])
cites this row as read context only and consumes none of its results.

**What this claim does NOT assert.** No branch is killed and no
survivor is unique. The split does not by itself make progress on
kill(CARRY): its value is that the SAT branch inherits the
saturation/occupancy forcing at this row's recorded standing, and the
DEEP branch is where L567's conditional funnel transfer is posed (no
funnel identification survives its refutation); the conditional template
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] cites this
row as read context, not consumption.

## Roadmap

- [ ]
  [[research/g2_divergence/carry_deep_sat_reduction_l396/doors/forced_structure_pass/_index|forced_structure_pass]]
  -- (F1)/(F2) are three-line arguments never given an independent pass; (F1)'s
  is written out in Standing, while (F2) and (F3) stay in the statement's open
  part until an argument for them lands.
- [ ]
  [[research/g2_divergence/carry_deep_sat_reduction_l396/doors/survivor_gate/_index|survivor_gate]]
  -- the gate lemma and the sigma-indexed census statement, designed against the
  survivor CLASS, not R_S alone.

**Next:**

1. forced_structure_pass -- the cheapest owed item on the CARRY
   board; landing it gives (F1)/(F2) their first independent pass (L566's
   template consumes none of them).
2. survivor_gate -- state its two named items against the class
   (R_S, Q_S, {s_2(x+1) <= S} all pass both fences).

## Research

Approaches and exploratory work concerning L396 are collected in
[[research/g2_divergence/carry_deep_sat_reduction_l396/_index|its research collection]].
