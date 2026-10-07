---
name: theory/wall/sign_datum/L159_sign_datum_fragment_entailment
desc: |
  L159 (fragment entailment): the raw 2-adic sign datum -- mod-8
  dichotomy of 3^N and the LTE cap v2(3^N + 1) <= 2 against
  unbounded v2(3^N - 1) -- is ENTAILED at port depth zero by any
  fragment with exponent-inventory induction (zero port instances);
  every fixed-N instance is decided by bare congruence arithmetic.
  The wall content is EXPRESSIBILITY, not provability: the sharp
  line is exponent-inventory induction. Includes the fenced two-cut
  generation lemma. Proved; map: charter family at q = 3.
tags: []
sources: []
id: L159
statement: |
  Map convention: F = M_{3,c} of the charter-form family of L146
  (c in {+1, -1}; the shared tools package fixes the definitions).
  THE RAW DATUM R (c-free exponent arithmetic, two facets):
  R1 (mod-8 dichotomy): for all N >= 1, 3^N mod 8 in {1, 3} --
  equivalently -1 is not in the 2-adic closure of the semigroup
  <3> in Z_2^x, while +1 is (v2(3^{2^k} - 1) = 2 + k -> infinity
  for k >= 1).
  R2 (LTE cap/growth): v2(3^N + 1) = 2 for N odd, 1 for N even
  (so <= 2 always); v2(3^N - 1) = 1 for N odd, 2 + v2(N) for N
  even (so unbounded along N = 2^k). THE ATTACHED SCHEMA
  S_att(F), c interpreted as the map's own constant: "there is a
  bound B with v2(3^N + c) <= B for all N" -- true over M_{3,+1}
  (B = 2 by R2), false over M_{3,-1} (R2's growth leg): S_att
  consumes the additive sign datum in the sense of L146. REFERENCE
  FRAGMENTS (the fragment parameter of L146's grades,
  instantiated): A0 = per-instance congruence arithmetic (closed
  numerals only: decides 3^N mod 2^k for each FIXED numeral N and
  every fixed-modulus congruence among closed terms; no quantifier
  over exponents, no induction schema -- the arithmetic every
  committed grammar's finite tables visibly carry); A1 = A0 +
  exponent-inventory induction (quantifier over N plus induction
  over the EXPONENT inventory: N ranges over standard naturals as
  exponents of the fixed base 3, a map-independent inventory,
  distinct from the orbit-generation inventory of L146's port);
  F1 = parity-word statistics only (no 2-adic order data in the
  language). THEOREM 1 (fragment collapse): in any fragment
  containing A1, the universal raw datum R and both attached
  verdicts -- S_att(M_{3,+1}) provable, S_att(M_{3,-1}) refutable
  -- are provable with ZERO port instances: verdict (A1, d* = 0),
  degenerately port-bounded (no port used). THEOREM 2
  (per-instance floor): every fixed-N instance of R and of
  S_att's matrix is decided in A0 at depth 0. LEMMA 4 (fenced
  two-cut generation step): on the fenced inventory 2^{sigma} v
  EVEN (equivalently sigma >= 1 or v even; on the realized
  odd-value tree sigma >= 1 is parity-forced at odd parents), the
  backward generation step v' = (2^{sigma} v - c)/3 exists as an
  odd positive integer iff (i) the CONGRUENCE cut 2^{sigma} v == c
  (mod 3) and (ii) the AFFINE cut 2^{sigma} v >= 3 + c; child
  oddness is AUTOMATIC on the fence, so there is no independent
  parity cut there. OFF the fence the iff is FALSE and the parity
  cut is independent: at odd parents with sigma = 0 the failure
  set is exactly {odd x == c (mod 6), x >= 3 + c} (least instance
  at c = +1: (v, sigma, c) = (7, 0, +1), cuts (i)-(ii) hold,
  child (7 - 1)/3 = 2 is even; across both signs the least
  off-fence instance is (5, 0, -1), child (5 + 1)/3 = 2). The
  fence is load-bearing in the
  statement, not a convention: the chain inventory of L146 (P2)
  admits sigma >= 0. On the fence, for 3 not | v, the congruence
  cut FORCES the parity of sigma given (v mod 3, c), since
  2 == -1 (mod 3); at 3 | v no admissible sigma exists.
  VERDICT TABLE for S_att over M_{3,+1}: at A1 or stronger,
  PORT-BOUNDED at (A1, 0) degenerately; at A0, per-instance only
  (Theorem 2) -- whether the universal S_att is unprovable at
  every port depth over A0 is Proposition 3, an OPEN model
  construction (door), so the A0 verdict is CONDITIONAL; at F1,
  INEXPRESSIBLE (the wall is the language, not the proof).
  READING: the 2-adic sign datum is ENTAILED-BY-FRAGMENT -- a
  theorem of exponent arithmetic, not a consequence of the
  dynamics' port -- and its entire sign-seeing content rides on
  which arithmetic fragment a grammar carries; the sharp line is
  exponent-inventory induction. CONJECTURE 5.1 (stated for the
  record, both directions open as filtration EQUALITY): for each
  K >= 1 the filtration of backward-tree cylinders induced by the
  P3 channel mod 2^K coincides with the filtration induced by
  per-generation affine-cut transition data; Lemma 4 proves the
  cheap type match (each generation instance is exactly two cuts,
  each carrying the additive constant c -- one new 3-power and
  one new c-multiple per generation on each side), NOT the
  filtration equality; the tower-identity development and the
  refutation of one inclusion are claim L176. [map: charter-form
  family M_{q,c} at q = 3; the shared tools package fixes the
  definitions]
status: proved
tier: 0
depends_on:
  - L146
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T20:12:34Z
---

# theory/wall/sign_datum/L159_sign_datum_fragment_entailment

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_proof|_proof]]: Proof of L159 (fragment entailment): Theorem 1 by the mod-8
cycle induction and the product-split LTE computation, entirely
in exponent arithmetic (zero port instances); Theorem 2 by
finite computation with numerals; Lemma 4 both halves -- the
fenced two-cut iff with automatic child oddness, and the exact
failure-set characterization off the fence -- plus the
sigma-parity forcing remark.

[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/_index|evidence/]]: Machine evidence for L159 (exact arithmetic, exit 0 = green;
--quick ~0.1 s, full ~0.15 s): the mod-8 dichotomy sweep; both
LTE legs by the mod-8 route and direct bigint valuation with
the product-split identity and the growth leg; the S_att swap
flip with explicit growth witnesses N = 2^B; per-instance A0
decidability spot checks; Lemma 4's fenced two-cut iff on both
strata with the exact off-fence failure-set characterization;
and the sigma-parity forcing law.

***

**Significance.** The first full run of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s grade machinery on a
concrete consuming statement, and the page where the wall's center of gravity
moves from provability to EXPRESSIBILITY. The natural candidate for a
"beyond-port" sign fact -- the operator's 2-adic datum, packaged as the
bounded-valuation schema S_att -- turns out to be a theorem of pure exponent
arithmetic: any fragment with exponent-inventory induction proves it with zero
port instances (Theorem 1), and bare congruence arithmetic decides every fixed
instance (Theorem 2). The consuming schema is real (its truth flips under the
sign swap) but nothing about the dynamics is needed to settle it -- what varies
across certificate families is whether their language can even STATE, then
prove, 2-adic-order facts quantified over exponents. That relocates the wall
content onto the fragment column of L146's verdict pairs, with the sharp line at
exponent-inventory induction: at or above it the port is not needed at all;
below it, whether port instances can substitute is exactly the open
below-induction proposition (the
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/prop3_below_induction/_index|prop3_below_induction]]
door). Lemma 4 is the concrete-tree face of the same datum: each backward
generation step is exactly two cuts carrying the constant c, the germ of the
four-language tower identity developed in claim L176.

**Conventions.** F = M_{3,c} of the charter-form family
([[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]; the shared `tools`
package fixes the step). v2 is the 2-adic valuation. The EXPONENT
inventory (N as exponent of the fixed base 3, standard naturals) and
the GENERATION inventory (orbit generations of L146's port) are
distinct; every quantifier below names which one it ranges over.
Backward generation steps and the sigma >= 0 chain inventory are
those of L146 (P2). Port instances, Blind_F, and the (A_F, d*)
verdict pairs are L146 clause (III).

**The datum and the attached schema.** The raw datum R is c-free:
R1 says the powers of 3 avoid 7 mod 8 (equivalently: -1 is not
2-adically approachable by <3>, while +1 is); R2 is the standard LTE
computation, v2(3^N + 1) capped at 2 against v2(3^N - 1) = 2 + v2(N)
unbounded along N = 2^k. The attachment interprets c: S_att(F) =
"v2(3^N + c) is bounded in N". By R2 this is true at c = +1 with
B = 2 and false at c = -1, so S_att flips under the swap and
consumes the datum in [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s
sense. The closure reading: S_att(F) says -c is NOT 2-adically
approachable by the multiplicative semigroup <3> -- the absorption
obstruction of the P3 channel.

**The fragments.** A0 is deliberately weak: it is the arithmetic a
cylinder table, class table, or window table visibly carries --
finite congruence facts about closed numerals, no exponent
quantifier. A1 adds exactly the missing induction over the exponent
inventory. F1 is the inexpressibility floor: a language of
parity-word statistics has no 2-adic order data at all, so S_att
cannot even be stated. Committed families' pinned fragments slot in
between the reference marks; each family's verdict is read off by
locating its A_F.

**The verdict pairs.** For S_att over M_{3,+1}: (A1 or stronger,
d* = 0) -- degenerately PORT-BOUNDED, no port instance used
(Theorem 1); at A0, Theorem 2 gives the per-instance floor, and the
universal verdict is CONDITIONAL on the open below-induction
proposition (no flat claim is made -- the sketch is a door, not a
clause); at F1, INEXPRESSIBLE. The honest reading: "minimal port
depth" is informative only for statements whose derivations genuinely
consume orbit instances. S_att is not such a statement in strong
fragments, and the remaining falsifiable challenge is hunting a
consuming statement that is port-essential at EVERY committed
fragment -- the per-family expressibility/derivability split and the
machine-run battery are the port program's rows (L157, L158, L333
territory), filed separately.

**The two-cut lemma and the filtration conjecture.** Lemma 4 puts the same datum
on the backward tree: on the fence (2^{sigma} v even), a generation step is
exactly a congruence cut plus an affine (positivity) cut, both carrying c, with
child oddness automatic -- and off the fence (odd parent, sigma = 0) the iff
genuinely fails on the characterized set {odd x == c (mod 6), x >= 3 + c}, so
the fence is part of the mathematics, not bookkeeping: the sigma >= 0 inventory
of L146 (P2) contains a stratum where a third, independent parity cut exists and
is never satisfiable. (The even-root stratum is unaffected: at even parents
sigma = 0 satisfies the fence, which keeps
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]]'s
partial-extraction chains intact.) On the fence, at parents with 3 not | v, the
congruence cut forces sigma's parity from (v mod 3, c) via 2 == -1 (mod 3) --
the concrete-tree face of run-length-parity content; at 3 | v no sigma is
admissible at all (the proof handles that class separately). Conjecture 5.1 asks
whether the P3-channel filtration and the affine-cut filtration are the SAME
filtration of the tree; Lemma 4 proves only the per-generation increment TYPE
match (one new 3-power, one new c-multiple per side). The object-identity
upgrade (the tower identity), the refutation of the channel-determines-cuts
inclusion, and the surviving window-interior form of the converse are
[[theory/wall/sign_datum/L176_tower_identity/_index|L176]]'s; the open converse is
recorded here as the
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/cuts_determine_channel/_index|cuts_determine_channel]]
door.

**Scope.** This page proves Theorems 1-2 and Lemma 4, states
Conjecture 5.1, and files Proposition 3 as an open door. It asserts
no per-family verdict (those need each family's pinned fragment) and
no filtration equality. What would refute it: a derivation of the
universal S_att from A0 + blind data + bounded-depth port instances
(would close Proposition 3 NEGATIVELY -- the door records what the
sketch needs in the other direction); an arithmetic error in the LTE
legs (elementary, machine-swept); a violation of Lemma 4's fenced
iff (machine-swept on both strata, both signs).

**Area frame.** [[theory/wall/_index|The wall chapter cites this claim on
its value-reading face as an expressibility result, not a new wall
input: the 2-adic sign datum is entailed at port depth zero by
exponent-inventory induction, so what separates certificate
families is which arithmetic fragment their language carries, and
the chapter's grading reads that fragment line, not a missing
datum]].

**Standing.** Proved on Theorems 1-2 and Lemma 4 (see [_proof.md](_proof.md));
Proposition 3 is OPEN (door, with the sketch and its named gap); Conjecture 5.1
is open (door for the surviving inclusion; the other inclusion's refutation is
claim L176's). Machine evidence green in quick and full modes (exact arithmetic:
mod-8 dichotomy, both LTE legs with the product-split identity, the S_att flip
with explicit growth witnesses, per-instance A0 spot checks, and Lemma 4 on both
strata with the failure-set characterization and sigma-parity forcing); the
committed least-instance checks verify instance-ness, with minimality below the
filed instances re-derived by the second route's bounded scans. Recorded by its
author (tier 0); its sole dependency L146 also reads tier 0 in the live ledger.
This card describes an adversarial review that failed to refute after a genuine
attempt. One leg re-proved both LTE legs shortcut-free (3^N as a full bigint on
the verdict path, N <= 3000, with the product-split identity on every even N
and the growth leg along N = 2^k to k = 14, the mod-8 dichotomy recovered as a
corollary of the direct values), swept Lemma 4 on both strata and both signs
(odd parents to x <= 10000, fence grids to v <= 999, sigma <= 12; failure set
exactly {odd x == c (mod 6), x >= 3 + c}; affine-cut mutants 3 + c -> 1 and
3 + c -> 3 - c and the negated congruence cut each rejected or certified
semantically coincident on the class), and ran the sign-swap twin with the
minus side defeated at EVERY B <= 14 by N = 2^B -- preserved runnable as
[evidence/verify/main.py](evidence/verify/main.py), a reviewer harness without
a report or grade, so it confers no tier. The other leg certified the sharp
line from below by a finite countermodel: a two-element cycle carrying h = 7
satisfies the A0 base facts plus the bare periodicity axiom yet falsifies
universal R1 and the A1 induction instance, so the below-A1 fragment provably
cannot close the universal quantifier; the same leg reconstructed the minus-side
v2(N)-induction as strong N-induction inside pure exponent-inventory induction
with an empty port ledger, so the verdict pair (A1, d* = 0) attribution stands;
that leg survives only in this description. Statement precision folded where it
bites: the sigma-parity forcing clause carries the proof's 3 not | v proviso,
and the least off-fence instance is filed per sign with the global minimum
(5, 0, -1). No record of that review (revision, scope, verdict, grade) is
retained. Cross-check with
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] clause (III): Theorem 1
delivers exactly the sign-blind-provability direction that clause consumes, the
A0 row stays conditional on Proposition 3, and the claim boundary with
Conjecture 5.1 and L176 is coherent. The fenced two-cut generation lemma has no
in-tree consumer; it stands as a fence. Doors:
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/prop3_below_induction/_index|prop3_below_induction]]
and
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/cuts_determine_channel/_index|cuts_determine_channel]],
both open. On 2026-10-07 the statement's R1 growth formula was corrected from
v2(3^{2^k} - 1) = 2 + k to the same formula for k >= 1 (at k = 0 the value is
v2(2) = 1), as the proof's Theorem 1 (i) and R2's even-N value 2 + v2(N) state
it.

## Roadmap

- [x] Theorems 1-2 and Lemma 4 proved: fragment collapse at
  (A1, d* = 0), the per-instance A0 floor, and the fenced two-cut
  generation lemma with the exact off-fence failure set and the
  sigma-parity forcing law.
- [x] Described scrutiny: the review re-proved both LTE legs
  shortcut-free, certified the sharp line from below by a finite
  countermodel, and folded statement precision where it bites, with
  one leg preserved runnable as the reviewer harness under
  `evidence/verify/` and the countermodel leg surviving only in this
  card's description; no record of it is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader,
  with the sole dependency L146 reading tier at least 1 at filing (it
  reads tier 0 in the live ledger). The review described in Standing
  has none; the retained harness is a leg, not a report.
- [x] Machine evidence green in quick and full modes.
- [ ]
  [[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/prop3_below_induction/_index|prop3_below_induction]]
  -- whether port instances can substitute for exponent-inventory induction; the
  A0 verdict for the universal S_att stays CONDITIONAL until it closes.
- [ ]
  [[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/cuts_determine_channel/_index|cuts_determine_channel]]
  -- the surviving window-interior inclusion of Conjecture 5.1 (the opposite
  inclusion is refuted at L176).

**Next:**

1. Rule on the prop3_below_induction door against the model-closure
   and smuggling-discharge filing the door records (L415, at its
   recorded grade) -- the step that would turn the conditional A0
   row into a verdict.
2. cuts_determine_channel: decide the window-interior converse --
   whether the affine-cut transcript determines the channel residue
   c R(w) mod 2^K at the conjecture's depth coupling.

## Research

Approaches and exploratory work concerning L159 are collected in
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/_index|its research collection]].
