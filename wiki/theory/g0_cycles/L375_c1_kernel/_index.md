---
name: theory/g0_cycles/L375_c1_kernel
desc: |
  L375 (C1 necklace coprimality and the loophole cells): every
  rotation of the Christoffel word of a reduced slope in [1,2] has
  gcd(rho, 2^p - 3^q) = 1; for p, q >= 1, |2^p - 3^q| = 1 only at
  (1,1), (2,1), (3,2); hence no rotation of any power w^d of a
  Christoffel word w carries an integer (3x+1)/2^e cycle, either
  sign, unless w is [1], [2], or [1,2] -- the three classical
  hosts, all attained. Proved; map: exact (3x+1)/2^e steps.
tags: []
sources: []
id: L375
statement: |
  Words are finite sequences of positive integers, the 2-adic step
  exponents of the exact dynamics x -> (3x+1)/2^e on nonzero
  integers; E(w) is the letter sum, |w| the length,
  rho(w) = SUM_{i<|w|} 3^{|w|-1-i} 2^{E_i} (E_i the letter prefix
  sums) the Bohm-Sontacchi numerator, and D(w) = 2^{E(w)} - 3^{|w|}.
  (i) For every reduced slope p/q in [1,2] (0 < q <= p <= 2q,
  gcd(p,q) = 1), the lower Christoffel word mech(p,q) -- letters
  floor((i+1)p/q) - floor(ip/q) -- satisfies
  gcd(rho(mech(p,q)), 2^p - 3^q) = 1, and so does every rotation of
  it. (ii) For p, q >= 1, |2^p - 3^q| = 1 iff (p,q) in
  {(1,1), (2,1), (3,2)}. (iii) Hence if any rotation of any
  concatenation power w^d of a Christoffel word w carries an integer
  cycle of the exact dynamics (either sign of x), then w is [1], [2],
  or [1,2] -- the hosts of the three classical cycles, all attained.
  [map: exact (3x+1)/2^e steps, letters = 2-adic exponents]
status: proved
tier: 0
lean: Collatz.L375.claim
depends_on: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:08:54Z
---

# theory/g0_cycles/L375_c1_kernel

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L375_c1_kernel/_proof|_proof]]: Proof of L375: bilinear concatenation laws, Wronskian rigidity
along the Stern-Brocot tree, the floor identification of
Christoffel words, rotation transport, the cycle accumulation
identity, the elementary loophole classification, and their
composition into the cycle word classification; appendix on the
cross-level divisor law N6.

[[theory/g0_cycles/L375_c1_kernel/evidence/_index|evidence/]]: Machine evidence for L375: exact-integer re-derivation of the
bilinear laws, Wronskian rigidity, the floor identification of
Christoffel words, C1 at every reduced slope and rotation, the
power factorization, the cycle identity with the three classical
cycles, the exhaustive loophole window, the cross-level divisor
law, and mutation legs showing both hypotheses are load-bearing.

***

**Significance.** This is the balanced-necklace cycle exclusion for G0
in fully explicit, floors-free form: away from the three classical
hosts [1], [2], [1,2], no rotation of any power of a Christoffel word
carries an integer cycle of the exact (3x+1)/2^e dynamics -- at any
length, for either sign of x (so the twin (3x-1)-cycles on positive
integers are covered as negative-x cycles), with no Baker-type input
and no appeal to Mihailescu's theorem. The mechanism prices the
2/3-adic side of the cycle equation: the accumulated +1 ledger rho has
a unique odd term (the parity leg), the Wronskian of a Stern-Brocot
pair is an explicit 2-3-smooth number (rigidity), and the two facts
force rho and the cycle denominator D = 2^p - 3^q coprime at every
Christoffel rotation. A cycle demands D | rho, hence |D| = 1, and the
elementary classification of |2^p - 3^q| = 1 (cells (1,1), (2,1),
(3,2) only, for p, q >= 1) pins the word. The Archimedean half of the
cycle problem is deliberately unpriced here; its boundary is made
exact by the loophole cells. The general cycle equation and
admissibility frame is L2, the cycle-equation admissibility claim of
this area; this page's accumulation identity is the word-level
instance it needs, derived self-contained.

**Prior art.** The headline exclusion terrain is not novel: Kevin
Knight, "Collatz High Cycles Do Not Exist" -- preprint HAL
hal-04261183 (2023), catalogued as Discrete Mathematics 349(3)
(2026), an edition not held or inspected here;
[[../library/knight_2026_high_cycles/theorem_5_4|Theorem 5.4 in the held
HAL v1 preprint, with its definitions and trivial-cycle boundary]] -- states
that no high cycle consists of integers. The source orders positive rational
cycles by their minima with both length k and odd-term count x fixed.
The extraction is partial: at (k, x) = (2, 1) the only cycle is the trivial
1-2-1, which is then the high cycle and consists of integers, so an import
of the theorem carries that exception; and its correspondence with a
positive-cycle balanced-necklace exclusion at eligible abelianization has
not been established. This is a source-use limitation on the comparison,
not a proof dependency.
What this claim delivers relative to that record: the coprimality
law C1 at every reduced slope in [1,2] and every rotation; both
signs of x, so the twin (3x-1)-cycles on positive integers are
covered as negative-x cycles, characterized through the
|2^p - 3^q| = 1 loophole; the power reduction (w^d); and the
explicit loophole-cell classification. Any novelty reading of this
page is bounded by Knight's record accordingly.

**Statement precision.** The p, q >= 1 hypotheses in (ii) are
essential -- (p, q) = (1, 0) also satisfies |2^p - 3^q| = 1 -- and are
what the word setting supplies for free (nonempty words with positive
letters have E >= 1 and |w| >= 1). Cross-level structure beyond a
single denominator is available in the same toolkit: if m divides
2^{p_1} - 3^{q_1} and 2^{p_2} - 3^{q_2} (first cell nontrivial), then
m divides 2^d - 1 and 3^d - 1 at d = |p_1 q_2 - p_2 q_1|, the
absolute slope determinant; tree-adjacent denominators are exactly
coprime (_proof.md appendix).

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained at the level of elementary number theory and induction
along the Stern-Brocot tree. `evidence/main.py` re-derives every
load-bearing identity numerically in exact integer arithmetic: the
bilinear laws, Wronskian rigidity and unit determinants, the floor
identification (Farey-parent factorization of every bounded reduced
slope, plus set equality of floor words and tree words in bounded
ranges), C1 at every reduced slope and every rotation, the transport
identity, the power factorization, exact replay of the three
classical cycles, the non-solvability of D x = rho off the loophole,
the exhaustive loophole window, the cross-level divisor law, a
calibration pair at slope 11/7 (Christoffel rho = 3767 coprime to
D = -139; the non-Christoffel twin word (1,1,1,2,1,1,4) shares the
factor 139), and mutation legs showing both hypotheses (reduced
slope, Christoffel shape) are load-bearing.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), with green evidence. The declaration named in
the `lean:` field, `Collatz.L375.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its module's `Fidelity.lean` carries the author's
restatement pins, the floor-defined Christoffel words and the loophole
cells included. No independent whole-statement fidelity audit is
retained (no report, grade or decision record naming its subject date,
paths, scope and verdict), and no other independent verification record is
retained under `evidence/verify/`, so the card is author-recorded
(tier 0). The executed port path is recorded on the
[[research/g0_cycles/c1_kernel_l375/doors/kernel_port/_index|kernel_port]]
door. On 2026-10-07 the prior-art paragraph's trivial-cycle boundary,
earlier recorded as unresolved, was replaced by the exception
(k, x) = (2, 1) that the Knight card computes from the source's
definitions. On 2026-10-07 the cross-level law's exponent, in the
Statement precision paragraph and in the first sentence and proof of
the proof's Lemma 11, was corrected from the signed determinant
d = p_1 q_2 - p_2 q_1 (for which 2^d - 1 need not be an integer) to
d = |p_1 q_2 - p_2 q_1|, the form the Lemma's Hence-sentence and the
evidence's N6 leg already use.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the exclusion front's kernel landing: the loophole-word
classification kernel-held in the corpus's Lean tree and author-recorded
(tier 0) pending an independent whole-statement fidelity audit, its
prior-art boundary disclosed]].

## Roadmap

The mathematics is closed: kernel-checked, with the port landed and the
prior-art boundary disclosed. The open item is the fidelity-audit
record.

- [x] Proved floors-free, both signs, with the loophole cells
  classified elementarily; evidence green in both modes.
- [ ] Tier 2: the kernel declaration and its axiom audit are in place;
  what is missing is an independent whole-statement fidelity audit of
  `Collatz.L375.claim` under the verification contract, with its report
  (subject date, paths, verdict), a distinct grader's accepted
  grade, the non-author clean gate and, where one applies, the
  promotion decision record retained under `evidence/verify/`.
- [x] Novelty bounded against Knight's high-cycle exclusion; what
  this page adds (C1 at every rotation, both signs, powers, the
  loophole cells) is stated exactly.
- [x] The
  [[research/g0_cycles/c1_kernel_l375/doors/kernel_port/_index|kernel_port]]
  door is dormant by design: it records the path that was walked.

## Research

Approaches and exploratory work concerning L375 are collected in
[[research/g0_cycles/c1_kernel_l375/_index|its research collection]].
