---
name: theory/g2_divergence/z/L362_zk_fence_sentence
desc: |
  L362 (ZK+-, the G2'-Z fence sentence): for every intercept gamma,
  no orbit of a nonzero integer under the shortcut Collatz map has a
  tail whose parity word equals the slope-1/log2(3) lower mechanical
  word W_gamma -- sign-blind, by composition: the plus side rides
  supplier L346 (Sturmian kill at drift 0), the minus side is
  elementary (conjugation to the 3n-1 twin makes the affine constant
  nonpositive). Upper codings covered at tail level. Proved; fence
  sentence only, no effective content.
tags: []
sources: []
id: L362
statement: |
  Conventions: T is the shortcut Collatz map on the integers,
  T(x) = (3x+1)/2 for x odd, x/2 for x even (map convention named
  in-statement); L3 = log2 3 and beta = 1/L3 = log_3 2 (irrational,
  since 2^a != 3^b for positive integers by parity); for
  gamma in [0,1), the slope-1/L3 lower mechanical word is
  W_gamma(n) = floor((n+1) beta + gamma) - floor(n beta + gamma),
  n >= 0; the parity word of an orbit writes 1 at odd values and 0
  at even values; an orbit tail realizes a word iff its parity word
  equals that word from the tail start. THEOREM (CLAIM ZK+-, the
  fence sentence, sign-blind): for every gamma in [0,1), no T-orbit
  of a nonzero integer has a tail whose parity word equals W_gamma.
  Since the zero orbit's parity word 0^inf has ones-density
  0 != beta, no integral T-orbit tail realizes any slope-1/L3 lower
  mechanical word. COROLLARY (upper codings, tail level): the upper
  coding U_gamma(n) = ceil((n+1) beta + gamma) - ceil(n beta +
  gamma) differs from W_gamma at no position when
  (gamma + beta Z) cap Z is empty on the index range, and otherwise
  at exactly the two adjacent positions {n0 - 1, n0} (exactly {0}
  when n0 = 0), where n0 >= 0 is the unique index with
  n0 beta + gamma in Z; consequently no T-orbit of a nonzero
  integer has a tail whose parity word equals U_gamma either, and
  the width-L3 stratum of the zero-entropy adversary class (the
  identification of that stratum with the two-sided mechanical
  family is supplier L320(c), consumed as a plain-text pin) is
  closed at TAIL level: no integral orbit tail realizes any word of
  the stratum. Scope: this is the fence SENTENCE only -- no
  per-scale values-form kills, no finite windows, no effective
  floors are delivered. [map: shortcut Collatz map T as stated;
  lower/upper mechanical coding conventions as stated]
status: proved
tier: 0
depends_on: [L320, L346]
created: 2026-07-24T01:50:00Z
updated: 2026-10-07T21:08:50Z
---

# theory/g2_divergence/z/L362_zk_fence_sentence

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L362_zk_fence_sentence/_proof|_proof]]: Proof of L362: shared planks (sign preservation, telescoping
aperiodicity, bounded implies eventually periodic), the plus side
through the L346 supplier pin (J5(c) at drift 0; BK-2 balance as
an independent second route), the elementary minus side
(conjugation to the 3n-1 twin, the affine sign datum B(u) >= 0,
the prefix inequality, and the outright cap z_n < 3z), and the
upper-coding corollary at tail level via the two-adjacent-position
discrepancy pattern.

[[theory/g2_divergence/z/L362_zk_fence_sentence/evidence/_index|evidence/]]: Machine evidence for L362: the twin conjugation sweep, the affine
sign datum as a formal coefficient identity over all length-12
words, exact mechanical-word generation at seven rational
intercepts with the bracket and cap inequalities in big integers,
minimal twin realizers with the 3z cap and the 2.9658 ratio pin,
the D1 boundary discrepancy pattern, an aperiodicity guard, and
three negative controls. Exact integers only; exit 0 = green.

***

**Significance.** The splice program's target sentence -- G2'-Z: no
integral orbit tail realizes any slope-1/L3 mechanical word -- was
priced as the composed endpoint of a three-lemma ladder (M1
verification debt, M2 rotation-constant budget, M3 full mechanical
family), and even that ladder promised only the plus-sign integral
side. This claim closes the sentence OUTRIGHT, both signs, needing
none of M1/M2/M3: the plus side is a composition of already-recorded
suppliers (the drift-0 Sturmian kill and the balance sentence, both
carried on supplier row
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]), and the minus
side is new and elementary -- four lines once the sign datum is read
correctly. The
polarity receipt is the striking part: the SAME +1 in 3x+1 is
consumed with opposite polarity on the two signs. On positive
orbits it prices (supercritical poles land on the minus leaf inside
the supplier's edge kill); on negative orbits, after conjugating to
the 3n-1 twin on positives, it makes the twin's affine constant
NONPOSITIVE, so supply is an outright cap z_n < 3z and divergence
is impossible before any pricing question arises. Two deaths, one
sentence. Openness of the surrounding program lives in the doors:
the effective/per-scale values-form program (what the wall and
corridor lanes would consume) is NOT delivered by this sentence.

**Statement repairs (explicit, vs the source memo).** Two
precision repairs are carried in the statement above, both flagged
at filing: (1) the boundary-intercept discrepancy between upper and
lower codings is at exactly TWO ADJACENT positions {n0 - 1, n0}
(exactly {0} for n0 = 0) -- the letter coding differs at two
positions because the floor sequence differs at one; early source
prose saying "a single position" undercounts the letter-level
discrepancy (the recorded row already carries this repair; the
proof and the corollary wiring below survive it unchanged, since a
tail shifted past the discrepancy block is lower-mechanical either
way). (2) "The killed class is exactly the width-L3 stratum" holds
at TAIL level only: what is proved is that no orbit tail equals a
stratum word from the tail start; nothing is claimed about orbits
agreeing with stratum words on finite windows, and the per-scale
window content remains with the effective program.

**How to verify.** [_proof.md](_proof.md) is the complete argument.
The shared planks and the entire minus side are self-contained and
re-derived: sign preservation by case check, aperiodicity by the
telescoping ones-count o_n = floor(n beta + gamma) - floor(gamma)
against the rational density of eventually periodic words, bounded
implies eventually periodic by pigeonhole in a fixed sign class,
the conjugation identity -T(y) = T'(-y) with parity preservation,
the affine-constant sign datum B(u) >= 0 with c-linearity by
induction on the word, the prefix inequality o_n < n beta + 1
giving 3^(o_n) < 3*2^n exactly, and the cap
z_n = (3^(o_n) z - B_n)/2^n <= 3^(o_n) z/2^n < 3z. The plus side
consumes supplier L346 at two named clauses (J5(c) at drift 0 --
no divergent T-orbit has a Sturmian parity word of angle beta at
any phase -- and the BK-2 sentence -- every positive T-orbit with
1-balanced parity word is bounded); both routes ride the same
supplier and are marked as pins, not re-proved. `evidence/main.py`
verifies every machine-checkable clause in exact integer
arithmetic: the conjugation sweep, the sign datum as a formal
affine-composition identity over all words of length 12, minimal
twin realizers of W_gamma prefixes to 800 letters at seven rational
intercepts (cap verified at every step; extremal ratio pinned at
floor-scale 2.9658, attained at gamma = 99/100), the word
inequality to n = 4000, the boundary discrepancy pattern for
n0 = 0..12, and negative controls. Word generation is exact --
rational intercepts, integer power compares, floats nowhere.

**Supplier pins.** Two suppliers are consumed by name and NOT
restated as claims of this corpus:
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]
(the drift-0 Sturmian kill J5(c) and the BK-2 balance sentence; the
plus side consumes it at both routes -- filed in this lane at
tier 0, so its provenance caveats and verification standing travel
with any consumption) and
[[theory/wall/strips/L320_pinch_width_classification/_index|L320]] (clause
(c): the width-L3 stratum of the pinch language is exactly the
slope-1/L3 mechanical family, stated sign-blind; consumed only to
NAME the killed class in the corollary -- filed thin under the
wall's strips lane at tier 0, so its provenance caveats and
verification standing likewise travel with any consumption).
Neither is refiled here.
The one classical import is Morse-Hedlund
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_5_3|§ 4 of the 1940 paper, every pole c]]
/ Lothaire
[[../library/lothaire_2002_algebraic_combinatorics_words/lemma_2_1_14|Lemma 2.1.14 with Theorem 2.1.5]]
(a lower mechanical word of irrational slope is Sturmian: aperiodic
and 1-balanced, at every intercept); aperiodicity is independently
re-proved in the shared planks, so the import is load-bearing only
where the plus side's second route consumes 1-balance. The
Morse-Hedlund card records that the 1940 paper's "Sturmian" means
balanced (its irrational type is the sense used here), that its
series are two-sided where the words here are one-sided, and that
its frequency alpha counts b's per cell, the slope here being
alpha/(1 + alpha); the cited statements agree with the page's under
those conventions, which the page does not otherwise state.

**Fences.** Balanced or Sturmian words at slopes other than 1/L3 are not
covered. The positive-entropy shallow-horn language and the spray residual are
untouched. The quantitative per-scale values-form kills (finite windows, all
value scales, effective floors) are NOT delivered -- that program remains
conditional on its own legs and is carried by the sibling budget claim
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]] (the M2 budget,
proved there) plus the M1 debt (see this claim's
[[research/g2_divergence/z/zk_fence_sentence_l362/doors/effective_face/_index|effective_face]]
door). Twin cycles are outside the killed class: periodic words are excluded by
aperiodicity, so nothing here contradicts the known 3n-1 cycles, and no
sign-blind proof of any full conjecture is attempted -- this is a word-stratum
exclusion.

**The same word in models_computation.** The gamma = 0 member of the
fenced family is, letter for letter, the driving word of
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47, the
survival Sturmian cocycle: its clause (i) word -- the characteristic
Sturmian word of slope log_3 2 -- is W_0 shifted by one index
(s_{j+1} = W_0(j)) at m = 3]], where the same schedule generates the
never-dip survival counts rather than pricing orbit tails. Different
questions on one word; same-object navigation only, and neither lane
consumes the other.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L362 as the closed fence sentence of its z lane: the zK question
settled outright on both signs without the M1/M2/M3 hypotheses]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes, exact integer arithmetic throughout. The sentence needs
neither M1 nor M2 nor M3; the effective face of the same program is
complementary and lives at
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]] (M2 discharged by
proof there; M1 remains that route's single named hypothesis for the canonical
core). M3-a's growth clause is BYPASSED by this composition, not solved -- the
[[research/g2_divergence/z/zk_fence_sentence_l362/doors/m3_bypass_receipt/_index|m3_bypass_receipt]]
door records exactly what was bypassed and where its open legs live. On
2026-10-07 the proof's plus-side Case (b) was corrected from justifying "a
non-divergent positive orbit is bounded, since it is bounded below by 1" to "an
orbit in [1, infinity) that does not tend to +infinity revisits some [1, M]
infinitely often", which is P2's hypothesis; the conclusion is unchanged.

Author-recorded (tier 0): no independent verification record (subject
revision, paths, verdict, grade) is retained under `evidence/verify/`.
This card describes an independent fresh-context refutation review --
the statement matched clause-for-clause to the registry row (the filed
cap z_n < 3z verified as a strict, provable sharpening of the row's
z_n <= 3z_0), both supplier pins verified faithful against the rows of
record (J5(c) at drift 0 IS angle beta exactly; BK-2's bounded clause
quoted verbatim; L320(c)'s width-L3 stratum sign-blind), both declared
repairs verified as corrected at source and carried faithfully; every
load-bearing step re-derived hostilely (P0-P2, both plus-side routes,
the complete minus side including the B(u) >= 0 induction with exact
c-linearity and the equality-impossible prefix inequality, D1's
single-integer-hit argument and the shift-past-discrepancy wiring);
both evidence modes green with three mutation probes convicting red
and fast (the tightened-cap probe proving the cap check genuinely sees
the 2.96 extremal realizer); and original attacks the filed evidence
never runs -- a 2-adic lifting engine hunting a cap violation at seven
evidence intercepts to length 800 plus 40 fresh intercepts, the sign
datum swept over all 2^14 length-14 words, the D1 pattern at exact
irrational intercepts -- as having failed to refute the claim. The
review's harness is retained verbatim as
[[theory/g2_divergence/z/L362_zk_fence_sentence/evidence/verify/_index|verify]]
evidence, a reviewer leg without a report or grade, so it confers no
tier. A graded report alone could not put a tier-1 acceptance in force
while the plus side rests on the
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]
supplier (filed in this lane at tier 0, awaiting independent
verification) -- the sentence's plus-side assurance is only as deep as
that claim's verification tier -- and a grader would read the
corollary's class name, pinned to L320(c) (tier 0), under the same
dependency check.

## Roadmap

- [ ]
  [[research/g2_divergence/z/zk_fence_sentence_l362/doors/effective_face/_index|effective_face]]
  -- the per-scale values-form program (finite windows, computable floors) is
  not delivered; M2 proved at L363, the canonical core conditional on M1.
- [ ]
  [[research/g2_divergence/z/zk_fence_sentence_l362/doors/m3_bypass_receipt/_index|m3_bypass_receipt]]
  -- M3-a's growth clause bypassed for the sentence, not solved; open legs live
  on L363's M3 door.
- [ ] Tier inheritance: the plus side rides supplier L346 at tier 0
  -- the sentence's plus-side assurance deepens only when that
  claim is independently verified.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`; the retained reviewer harness there is a leg, not
  a report, and the acceptance is in force only once the L346 premise
  (and L320(c), if read as a citation) stands at tier 1 or above.

**Next:**

1. Clear the L346 inheritance: an independent verification of the
   supplier row lifts the plus side's assurance to this claim's own
   tier.
2. [[research/g2_divergence/z/zk_fence_sentence_l362/doors/effective_face/_index|effective_face]]
   -- cash M1 (the single named hypothesis for the canonical core): its lemma
   package is proved at
   [[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441
   (author-recorded, tier 0)]], so the route carried on
   [[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]] owes
   verified grade on that package and a statement of record, not new
   mathematics.
3. [[research/g2_divergence/z/zk_fence_sentence_l362/doors/m3_bypass_receipt/_index|m3_bypass_receipt]]
   -- press the full-family legs on L363's M3 door if the effective face is to
   cover every intercept.

## Research

Approaches and exploratory work concerning L362 are collected in
[[research/g2_divergence/z/zk_fence_sentence_l362/_index|its research collection]].
