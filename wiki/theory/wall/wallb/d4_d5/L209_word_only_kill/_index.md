---
name: theory/wall/wallb/d4_d5/L209_word_only_kill
desc: |
  L209 (s2 word-only wholesale kill + separation): all four dsc1
  kill families have (t, w)-constant window words, so every
  word-only s2 observable has zero direction coefficients and the
  dsc1 LP closure applies verbatim -- the word-only subclass fails
  the bar wholesale. Separation: the first-letter machine e_0 does
  not factor through (r, E) (realized witness pairs, forward and
  INTO-1). Value-blindness, not (r, E)-factoring, is the operative
  death test. Proved; map: charter family per L206.
tags: []
sources: []
id: L209
statement: |
  Charter family at odd prime power q, sign c in {+1, -1}, under
  the conventions of L206 (the shared `tools` package fixes the
  definitions); the dsc1 kill families CLIMB, DESC, JUMP_X1, JUMP_X
  and the recession template (C1)-(C4) are L167's (bare cite,
  consumed as the committed kill). THEOREM A (word-only subclass
  kill). Call an s2 pi-machine observable WORD-ONLY if its output
  is a function of the window's letter/parity word alone. All four
  kill families have (t, w)-CONSTANT window words: CLIMB 1^K, DESC
  0^K, JUMP_X1 0^K, JUMP_X 0^{K-1}1 in parity letters (K = 5;
  machine-verified across the grids, t <= 601, both jump
  directions -- the t-jumps move the value potentials nu_2(x+1),
  nu_2(x) while fixing the window word). Hence every word-only
  output is constant along the anchor family and both jump
  directions: its response is affine with ZERO direction
  coefficients, the recession inequalities (C1)-(C4) hold with the
  observable contributing nothing, and the dsc1 LP combination
  closes verbatim (0 <= -L_3 < 0). The word-only subclass FAILS
  the bar at the pre-test, wholesale. General-q leg: the q-adapted
  climb anchors (the -(q-2)^{-1} mod 2^t progressions) have
  constant letter word 1^8 at q in {3, 5, 9}, with the per-step
  gain restated as L_q - 1 per the standing rule. THEOREM B
  (separation). The 1-state read-once FIRST-LETTER machine
  M(V) = e_0 does NOT factor through (r, E). Realized witness
  pairs, machine-replayed: forward at q = 3: x = 9 (word (2, 1))
  vs x = 11 (word (1, 2)), both (r, E) = (2, 3); q = 5: 7 vs 9;
  q = 9: 11 vs 13 (same words); INTO-1 at q = 3, c = +1 (pair
  convention, interior values > 1): 227 -> 341 -> 1 (ORBIT word
  (1, 10)) vs 213 -> 5 -> 1 (ORBIT word (7, 4)), both
  (r, E) = (2, 11), e_0 = 1 vs 7. M is minimal in the state-count
  sense: 0-state (constant-output) machines factor trivially.
  TERRAIN CONCLUSION. s2's index set strictly exceeds (r, E)
  (Theorem B) yet its word-only core is bar-dead (Theorem A):
  (r, E)-factoring was never the operative death test --
  VALUE-BLINDNESS is. The live residue is machines coupling word
  STATE to value/realization data, which is exactly the s1
  completion-reader frame; the scoped classification duty applies
  to any such build [map: charter family, INTO-1 odd domain, ORBIT
  words, per L206]
status: proved
tier: 0
lean: Collatz.L209.claim
depends_on: [L167]
created: 2026-07-24T03:30:00Z
updated: 2026-11-11T20:14:31Z
---

# theory/wall/wallb/d4_d5/L209_word_only_kill

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L209_word_only_kill/_proof|_proof]]: Proof of L209: the four window words computed from the family
definitions (each an exact congruence fact); the general-q climb
congruence; the zero-direction-coefficient argument and the
verbatim LP closure; the separation witnesses with forward
replays and the fiber genericity; minimality; the terrain
conclusion routing the live residue to the s1 frame.

[[theory/wall/wallb/d4_d5/L209_word_only_kill/evidence/_index|evidence/]]: Machine evidence for L209: the canonical-checker gate (runtime
import from L167's landed evidence home), window-word constancy on
all four kill families, the general-q climb words, all separation
witnesses with exact replays, the backward-tree re-discovery
inside its fence, the E = 11 fiber census, and the fenced
row-adjacent s4 raw-scalar verdict.

***

**Significance.** The s2 lane of the nonlinear-observable door asks
whether word-indexed machine observables can price the wall. This
row kills its word-only core wholesale and, in the same breath,
proves that core was never the interesting part: the first-letter
machine already separates words from (r, E), so s2's index set
genuinely exceeds the aggregate data -- yet the kill goes through
anyway, because the four kill families pin the window WORD while the
jumps move the VALUE potentials. The death test for this lane is
value-blindness, not factoring through (r, E). What survives is
exactly the completion-reader frame of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]: machines
whose word state couples to realization data.

**Conventions.** The pair-protocol block and ORDER-COUPLING LINE on
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]'s page
bind every tuple here: charter family at odd prime power q, odd
v -> (qv + c)/2^e with full extraction, INTO-1 chains as realized
forward orbits ending at 1 with every value odd, words in ORBIT
order, E = e_0 + ... + e_{r-1}. The window words of Theorem A are
parity words of the mixed even/odd step at q = 3 (the kill's
committed domain); the general-q leg and Theorem B use odd-map
letter words. Order-coupling compliance for this row: Theorems A
and B read word/realization structure only; no congruence
coordinate enters any certificate; no certificate is emitted.

**Scope and fences.** Theorem A's constancy claims are proved
congruence facts (see [_proof.md](_proof.md)) and machine-verified on
grids with t <= 601 (members far beyond 2^180); the kill is of the
word-only SUBCLASS of s2, not of all of s2 -- the subclass
definition is load-bearing. The LP-closure leg is CONDITIONAL on
L167's committed kill (bare cite): given the four families and the
closed recession combination, a zero-direction-coefficient
observable changes nothing -- that implication is complete here,
the kill itself is consumed. The INTO-1 separation witness is found
by a backward tree under a loud FENCE: depth <= 4, letters
e <= 20 (the witness sits at depth 2, well inside). The E = 11
fiber at (r, q) = (2, 3) contains more than one word, so the
witness is generic, not a boundary accident; the CLIMB
word-constancy also follows independently from the in-shell
run-length formula of
[[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]](iii)
(run t - 1 >= K on the climb anchors) -- corroboration, carrying no
load.

**Row-adjacent data (fenced).** This folder's evidence also
computes the s4 raw-scalar verdict, which sits OUTSIDE this row's
statement: the fixed-point coordinate scalars
v_2(x -+ 1/q) = nu_2(qx -+ 1) are nu_2 of affine integer forms --
standard potentials of the killed class (constant on CLIMB and
JUMP_X1, slope exactly 1 in t at JUMP_X's odd interior point) --
so the raw scalar FAILS the bar by reduction. The verdict is cited
by [[theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_index|L208]]'s
label-discipline block (the truth-flip is a statement, not a
linear atom) and by the door's candidate ledger on
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]]; it lives
here because the computation rides the same family grids.

**Area frame.** [[theory/wall/_index|The wall chapter's wholesale kill of
the s2 word-only lane: every such observable falls to the recorded LP
closure because the kill families pin the window word while the jumps
move the value — the operative death test named honestly
(value-blindness, never (r, E)-factoring) and the live remainder
routed to the completion-reader frame, not left implicit]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The claim survived an independent adversarial
verification under the full audit contract (the source record's
frozen verification report; a parallel grading record files the
same subject under another letter), which replayed both INTO-1 witnesses
under both conventions hunting an arithmetic slip and found all exact,
and noted the declared conditionality of the LP-closure leg as
compliant under the corpus's scoped-statement convention
(reproduced-in-leg: the committed dsc1 certificates were re-verified
via the canonical checker and the family data re-counted). A later
from-scratch adversarial pass confirmed the row, hand-verifying the
witness arithmetic (3*227 + 1 = 2*341, 3*341 + 1 = 2^10,
3*213 + 1 = 2^7*5, 3*5 + 1 = 2^4), re-deriving all four window
words from the family definitions on its own grids, censusing the
E = 11 fiber, and checking the LP-closure logic given L167. Neither
report is retained in this tree, and neither verdict transfers tier.
The evaluator conventions are page surface here; the door evaluator
itself is cross-checked in L206's artifact. The declaration named in
the `lean:` field, `Collatz.L209.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide); its wholesale kill consumes
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167's Lean
proof, whose fixed-window kill it applies to the MARF potential]] that
absorbs a word-only term as a residue-class table, since a length-N
parity word is a function of x mod 2^N. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded.

## Roadmap

- [x] Theorem A proved: all four kill families pin the window word,
  so every word-only s2 observable has zero direction coefficients
  and the dsc1 LP closure applies verbatim -- the subclass fails
  the bar wholesale (conditional on L167's committed kill, bare
  cite).
- [x] Theorem B proved: the first-letter machine does not factor
  through (r, E) -- value-blindness, not (r, E)-factoring, is the
  operative death test.
- [x] Evidence leg green: word constancy on grids to t <= 601, all
  separation witnesses exactly replayed, the fenced row-adjacent s4
  raw-scalar verdict.
- [x] Adversarially hardened: witness surgery and a from-scratch
  word re-derivation with fiber census are survived attack surfaces;
  no prior scrutiny transfers as tier.
- [ ]
  [[research/wall/wallb/d4_d5/word_only_kill_l209/doors/value_coupled_residue/_index|value_coupled_residue]]
  -- the live remainder of the s2 lane: machines coupling word state to
  value/realization data, routed to the s1 completion-reader frame and its
  classification duty.
- [ ] Tier re-grade: filed tier 0.

**Next:**

1. Area verification ceremony -- the LP-closure leg's declared
   conditionality on L167 is the surface a verifier should press
   first; both frozen reports found it compliant.
2. Close the residue from either side: a completion-reader build
   that passes the bar (priced at L210's candidate ledger), or a
   reduction theorem factoring every word-state/value coupling
   through standard potentials plus a word-only part -- which would
   extend the wholesale kill to the full lane.

## Research

Approaches and exploratory work concerning L209 are collected in
[[research/wall/wallb/d4_d5/word_only_kill_l209/_index|its research collection]].
