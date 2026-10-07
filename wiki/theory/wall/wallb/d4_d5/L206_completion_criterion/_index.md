---
name: theory/wall/wallb/d4_d5/L206_completion_criterion
desc: |
  L206 (completion criterion): on the INTO-1 odd domain of the
  charter family at odd prime power q, the blind bar
  bar_q(r) = (q^r - 2^r)/(q - 2) is attained iff
  2^E == c*bar_q(r) mod q^r solves, iff u* = -c(q-2)^{-1} mod q^r
  lies in <2> (explicit witness construction). Theorem D: at
  non-Wieferich bases every cell is bar-attained or empty -- the
  hunted gap object g_q(r; c) is confined to Wieferich-type bases.
  144-cell chart, three legs per cell. Proved; map: charter family.
tags: []
sources: []
id: L206
statement: |
  Charter family at an odd prime power q with sign c in {+1, -1}:
  odd v maps to (q v + c)/2^e with e = nu_2(q v + c) (full
  extraction; e >= 1 on the odd domain; at (q, c) = (3, +1) this is
  the Syracuse map of the shared tools package). An INTO-1 chain is
  a realized forward orbit v_0 -> ... -> v_r = 1 with every value
  odd; words are read in ORBIT order (v_0's letter first);
  E_i = e_0 + ... + e_i, E = E_{r-1};
  rho(V) = sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}} (E_{-1} = 0); the
  margin is m'(V) = 2^E - q^r v_0 = c rho(V); the blind bar is
  bar_q(r) = (q^r - 2^r)/(q - 2). Then: (i) LEMMA A (blind bar):
  rho(V) >= bar_q(r), with equality iff the word has the all-ones
  PREFIX e_0 = ... = e_{r-2} = 1 (rho does not read the last
  letter; at r = 1 the condition is vacuous); on realized chains
  the unfolding identity 2^E = q^r v_0 + c rho(V) holds exactly.
  (ii) LEMMA B (completion criterion): the bar is attained at
  (q, r, c) -- some realized INTO-1 chain of length r has
  rho(V) = bar_q(r) -- iff there is E with 2^E == c bar_q(r)
  (mod q^r), iff u*_q(c) := -c (q-2)^{-1} mod q^r lies in the
  cyclic subgroup <2> of (Z/q^r)^*; the converse is an explicit
  witness construction: shift E in its coset mod ord_{q^r}(2) so
  that E >= r and 2^E - c bar_q(r) >= q^r, and set
  v_i = (2^{E-i} - c bar_q(r-i))/q^{r-i}; the chain realizes the
  word ORBIT (1^{r-1}, E-(r-1)). Membership is decidable by
  u*^d == 1 mod q^r with d = ord_{q^r}(2). (iii) LEMMA C
  (threshold): attainment is downward-closed in r; each (q, c)
  failure set is a final segment [r*_q(c), infinity).
  (iv) THEOREM D (dichotomy at non-Wieferich bases): for q = p^a
  with w_p := nu_p(2^{ord_p(2)} - 1) = 1, c = +1 attains at EVERY
  r >= 1; c = -1 attains at every r >= 1 if -1 in <2> mod q, and
  otherwise the INTO-1 inventory at (q, -1) is EMPTY at every
  r >= 1 (the final step of any chain forces 2^e == c mod q).
  (v) CONSEQUENCE: a genuine gap g_q(r; c) in (0, infinity) -- a
  nonempty depth-r INTO-1 inventory whose rho-infimum exceeds the
  bar -- occurs at NO (r, c) when q is a non-Wieferich odd prime
  power; the hunted object is confined to Wieferich-type bases
  (w_p >= 2; the two known 2-Wieferich primes are 1093 and 3511,
  named as exemplars, their cells not decided here). At empty
  cells g_q(r; c) is UNDEFINED (an infimum over an empty
  inventory), never "positive". (vi) THE CHART: on the 144 cells
  q in {3, 5, 7, 9, 11, 13, 17, 25, 27} x r <= 8 x c = +-1, with
  three independent legs per cell (criterion membership; minimal-E
  witness by discrete log with full forward replay; on FAIL cells
  a group-theory-free full-period scan), exactly the column
  (7, r, -1) FAILS with EMPTY inventory and every other cell
  ATTAINS; Theorem D upgrades every charted row to all r >= 1.
  Fence: witness replays are capped at E <= 120000 bits -- 87
  cells fully replayed, 49 attaining cells carried by the exact
  congruence certificate with E_min listed, 8 FAIL cells; FAIL
  verdicts carry no fence (complete period scans, at most
  3*7^7 = 2470629 states) [map: charter family, INTO-1 odd
  domain, ORBIT words]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T19:30:10Z
---

# theory/wall/wallb/d4_d5/L206_completion_criterion

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L206_completion_criterion/_proof|_proof]]: Proof of L206: Lemma A by term-by-term valuation counting and
unfolding, Lemma B by the unfolding identity forward and an
explicit witness construction backward (two bridging bar
identities), Lemma C by congruence reduction, Theorem D by
level-1 reduction plus the LTE order lift, and the gap-terrain
confinement by combining the three.

[[theory/wall/wallb/d4_d5/L206_completion_criterion/evidence/_index|evidence/]]: Machine evidence for L206: the 144-cell completion chart with
three independent legs per cell (criterion membership, minimal-E
witness with full forward replay under the stated cap, full-period
scans on FAIL cells), the Lemma B/C identity batteries, the
Theorem D inputs (non-Wieferich window, -1-in-<2> table, Wieferich
exemplar sanity), pair-data cross-checks, and the canonical
checker gate imported at runtime from L167's landed evidence.

***

**Significance.** The root row of the door-5 program (nonlinear 2-adic
observables) and the completion-reader terrain it prices. The wall's
sign-consumption hunt asks whether any observable reads realization
structure the linear certificates cannot; the first candidate family
(s1, completion readers) asks at each (q, r, c) whether the blind bar
is attained by a realized INTO-1 chain. This page settles the question
wholesale: attainment is EXACTLY a power-residue condition (Lemma B),
its failure sets have threshold structure (Lemma C), and at every
non-Wieferich odd prime power the answer is a clean dichotomy
(Theorem D) -- every cell is bar-attained or inventory-empty, so the
hunted gap object g_q(r; c), a positive gap between a nonempty
inventory and its bar, has nowhere to live except over Wieferich-type
bases. That confinement is the door's central terrain datum: it is
priced at the known Wieferich primes by
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]], and the
remaining Wieferich prime-power cells are closed by
[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|L251]]'s
stabilization theorem (attain-or-empty there too, under the
known-primes fence). The q = 3 case of Lemma A is
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]]'s clause (I)
(the blind bar, with its margin identity); the general-q proof is the
same word arithmetic.

**Conventions (binding on every tuple of this page and its door-5
siblings).** Charter family at odd prime power q, sign c in {+1, -1}:
odd v maps to (q v + c)/2^e with e = nu_2(q v + c) -- full extraction,
so e >= 1 on the odd domain. INTO-1 chains are REALIZED forward
orbits v_0 -> ... -> v_r = 1, every value odd. Words are read in
ORBIT order. E_i = e_0 + ... + e_i and E = E_{r-1};
rho(V) = sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}} with E_{-1} = 0; on
realized chains the margin identity m'(V) = 2^E - q^r v_0 = c rho(V)
holds exactly. The blind bar is bar_q(r) = (q^r - 2^r)/(q - 2). No
display decimal participates in any arithmetic statement. The door-5
sibling rows [[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|L207]],
[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]],
[[theory/wall/wallb/d4_d5/L209_word_only_kill/_index|L209]], and
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]] consume this
block by reference.

**Order coupling (stated once here for every door-5 row, with per-row
compliance on each page).** Every datum in this stratum reads
REALIZATION/ATTAINMENT structure -- which valuation-words complete to
realized INTO-1 chains -- never a congruence coordinate stacked into a
linear certificate. The power-residue conditions DECIDE realizability;
they are not observables' coordinates. Compliance for this row: the
datum is realizability of word classes (order structure of the
backward tree at 1); no congruence coordinate enters any certificate;
no certificate is emitted.

**Scope and fences.** The chart's ATTAINS verdicts inside the replay
cap carry fully replayed explicit witnesses; the 49 attaining cells
whose minimal witness exceeds 120000 bits carry the exact congruence
certificate pow(2, E_min, q^r) == c bar_q(r) plus Lemma B's
construction, with every capped cell and its E_min listed in the
evidence artifact -- fence data, never non-existence data. The FAIL
verdicts carry no fence at all: leg C scans complete periods (at most
3*7^7 = 2470629 states at the largest FAIL cell), and Theorem D makes
the (7, -1) emptiness a theorem at every r. The Wieferich exemplars
1093 and 3511 are named, not charted: their cells are decided at
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]]. Inventory
discipline, binding on every consumer: at empty cells g_q(r; c) is
undefined, never "positive".

**Area frame.** [[theory/wall/_index|The wall chapter's confinement verdict
at the root of door 5: whether a completion reader can find a gap
between inventory and bar becomes a power-residue dichotomy, and the
hunted gap object is squeezed into Wieferich-type bases — terrain the
sibling rows price cell by cell, open exactly as far as unknown
2-Wieferich primes are]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The claim survived two prior independent
adversarial verifications rebuilt away from here: a fresh-context
refutation attempt (the source record's frozen verification
report; a parallel grading record files the same subjects under
letters one ahead throughout) whose strongest attack ran an
independent criterion evaluator against an independent full-period
scan and an independent backward-tree inventory with three-way
cell-by-cell agreement; and a later from-scratch adversarial pass
that re-derived every lemma, rebuilt the witness construction
independently, replayed all 9 window bases at both signs through
r <= 4, and confirmed the fence arithmetic (87 + 49 + 8 = 144) and
the exemplar reading of the parenthetical "(1093, 3511)" -- no
over-claim. Neither verdict transfers tier here; the machine evidence
of this folder re-establishes the chart from scratch on this tree
(criterion, witnesses, scans, pair cross-checks against
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]]'s committed
minimal witnesses v_0 = 1, 3, 151, 26512143, and the canonical
checker gate imported at runtime from
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]]'s
landed evidence -- custody cited, never copied). A retired program
label for the hunted object (W-R7) survives only as this historical
note: its retirement remained conditional in the prior corpus's
audit; the timeless content is the g_q(r; c) confinement stated in
clause (v).

## Roadmap

- [x] Proved: Lemmas A/B/C and Theorem D -- attainment is exactly a
  power-residue condition, failure sets are final segments, and
  every non-Wieferich odd prime power is bar-attained or
  inventory-empty; the hunted gap object is confined to
  Wieferich-type bases.
- [x] The 144-cell chart established with three independent legs per
  cell; exactly the column (7, r, -1) FAILS with empty inventory,
  and Theorem D upgrades every charted row to all r >= 1.
- [x] Evidence leg green: criterion, witnesses under the 120000-bit
  replay cap (fence data listed per cell), complete-period scans on
  FAIL cells, pair cross-checks against L185, the canonical checker
  gate consumed at runtime.
- [x] Survived two prior independent adversarial passes (three-way
  cell agreement; from-scratch lemma re-derivation) -- neither
  transfers as tier.
- [ ]
  [[research/wall/wallb/d4_d5/completion_criterion_l206/doors/wieferich_gap_terrain/_index|wieferich_gap_terrain]]
  -- the confined region's emptiness is not a theorem: open exactly as far as
  unknown 2-Wieferich primes are.
- [ ] Tier re-grade: filed tier 0; the door-5 sibling rows
  (L207-L210) consume this page's conventions block by reference.

**Next:**

1. Area verification ceremony -- the conventions block and Theorem D
   are consumed by every door-5 sibling, so this root row grades
   first.
2. Close wieferich_gap_terrain structurally: a proof covering all
   Wieferich-type bases at once (the L210/L251 mechanisms are the
   candidate ingredients) or a theorem bounding such bases away;
   the known-primes fence is consumed as a fence, never as
   non-existence.

## Research

Approaches and exploratory work concerning L206 are collected in
[[research/wall/wallb/d4_d5/completion_criterion_l206/_index|its research collection]].
