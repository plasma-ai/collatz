---
name: theory/g2_divergence/c2/L15_congruence_counting_class
desc: |
  L15 (congruence-counting class): backward residue systems of the
  shortcut maps T_eps = n/2 | (3n+eps)/2 at levels 3^k, the
  split-adversary game, and certificate soundness: a certificate
  yields #tree_eps(b)(x) >= C x^gamma for any base b meeting a unit
  class mod 3, sign-uniformly. Level 1 provably certifies nothing
  (gamma*_1 = 0); certified exponents 283/1000 (k=2), 3881/10000
  (k=3), 1093/2500 (k=4). Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L15
statement: |
  Work with the shortcut maps T_eps (eps in {+1, -1}) on positive
  integers, T_eps(n) = n/2 for n even, (3n + eps)/2 for n odd, and
  for a base b >= 1 let tree_eps(b) = {n >= 1 : T_eps^j(n) = b for
  some j >= 0}. The level-k congruence-counting class is a
  mathematical object: backward residue systems on Z/3^k (and mixed
  Z/2^j 3^k), the split-adversary counting game, and certificates
  (k, eps, e, o, c, r). Soundness: for every base b whose tree
  contains an element of a unit class mod 3 (any b not divisible by
  3 qualifies via b itself; if 3 | b the tree is a doubling ray and
  nothing is claimed), a level-k certificate yields
  #(tree_eps(b) cap [1, x]) >= C x^gamma for all x >= x_0, with
  gamma = log r / log beta, beta = 2^{e+o}/3^o, and effective
  per-base constants (C, x_0), sign-uniformly. Moreover
  gamma*_1 = 0: no level-1 certificate exists. Certified exponents
  (exact, both signs identical): 283/1000 at k = 2, 3881/10000 at
  k = 3, 1093/2500 at k = 4 -- lower bounds on gamma*_k, not
  estimates. [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:15:00Z
updated: 2026-10-07T22:40:27Z
---

# theory/g2_divergence/c2/L15_congruence_counting_class

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L15_congruence_counting_class/_proof|_proof]]: Proof of L15: backward step structure, the level-k residue system,
word distinctness and sizes, the weighted split-adversary game and
certificates, the three-step soundness theorem, the level-1
emptiness theorem, and the computed certificate table.

[[theory/g2_divergence/c2/L15_congruence_counting_class/evidence/_index|evidence/]]: Machine evidence for L15: backward step structure and level-k
residue edges vs brute-force integer preimages (both signs), the
primitive-root anchor fact, the Step-2 word reduction on true tree
data, the exhaustive level-1 emptiness sweep, and the full
certificate table re-derived by Bellman iteration and verified by
exact rational comparison. Exact arithmetic; ~0.3 s quick, ~1.5 s
full.

***

**Significance.** This claim builds the arena in which every
congruence-counting attack on divergence is fought. Counting arguments
for the backward tree of 1 -- from elementary residue bookkeeping up to
the Krasikov--Lagarias difference-inequality machinery
(the analytic shelf holds the [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias 2003]] and Applegate-Lagarias 1995 papers ([[../library/applegate_lagarias_1995_density_bounds_1/_index|part I]], [[../library/applegate_lagarias_1995_density_bounds_2/_index|part II]]) this class formalizes the consumption pattern of -- ancestry, not a proof dependency) -- consume only
level data: residue classes mod 3^k, the backward edge relation, size
scales, and monotone counting. This page formalizes that consumption as
an axiom class (i)-(vii), defines certificates inside it, proves their
soundness (a certificate really does force #tree_eps(b)(x) >= C x^gamma
for the true tree), and computes the first rungs of the certified
exponent ladder. Because the class is formal, its limits become
theorems: the negation-transfer barrier (L16), the quantified anchor
barrier (L57), and the window-schedule extension (L58) are all
statements about derivability over exactly the axioms fixed here. The
level-1 emptiness theorem (gamma*_1 = 0) is the base fact of that
barrier program: single-level mod-3 data certifies no polynomial growth
at all.

The claim is stated for T_eps; it reaches the charter map C with no
bridge lemma, because the T-orbit of n is the C-orbit of n with each
value 3m + 1 after an odd m skipped (T(m) = C(C(m)) at odd m). So
tree_{+1}(b) is contained in the C-tree of b, and every lower bound here
holds for the C-tree; the two sets coincide unless b == 4 (mod 6), where
the C-tree also holds (b - 1)/3 and its ancestors (at b = 4, the points
1 and 2).

**The axioms (interface form).** The class consists of all consequences
of the following level-k data and nothing else: (i) even edges
a -> 2a; (ii) availability a == 2 eps (mod 3); (iii) odd edges from an
available a to the 3 lifts of the determined class, with model-chosen
(adversarial) splits; (iv) monotone nonnegative integer counting
functions; (v) size scales 2 and 2/3 with finite additive shifts; (vi)
the trivial cap sum_a f_a(x) <= x; (vii) the class-blind anchor: some
effective x_1 has f_a(x_1) >= 1 for every unit class a. The anchor
(vii) is load-bearing twice over: without it the all-zero assignment
models (i)-(vi) and every barrier statement over the class is vacuous;
and its deliberate class-blindness (it names no residue) is exactly
what makes it transport under negation -- the class-seeing variant
"the anchor element lies in the class of 1" provably cannot be added
compatibly with transfer (see L16, where this is the sharp form of the
class boundary, and L57 for its quantified threshold).

**Wording pins (citation guards).** (1) The constants (C, x_0) are
per-base-b; no cross-b uniformity is claimed or used. (2) The
soundness theorem is proved for pure 3^k moduli. Mixed 2^j 3^k systems
are defined and their transfer theory holds (L16), but growth soundness
at mixed levels is NOT claimed: the doubling anchor of Step 1 reaches
only the classes (0 mod 2^j) x (unit mod 3^k), and a restated mixed
anchor is open. (3) The exponent table rows are lower bounds on the
level optima gamma*_k, not estimates of them: the search caps (e <= 14,
o <= 9, 30 Bellman rounds, denominator-10^4 truncation) bind at
k = 3, 4.

**Honesty: what the table does and does not certify.** The certified
ladder 283/1000, 3881/10000, 1093/2500 (k = 2, 3, 4) says the true
backward tree of every admissible base grows at least polynomially with
those exponents -- unconditional, exact-arithmetic theorems. It says
nothing about density or completeness; in the other direction, level
optima are capped above by realization barriers (siblings L88, L89,
L113: gamma*_2 < 0.6118, gamma*_3 < 0.7875), so the fixed-game ladder
provably cannot reach 1 at fixed small k. The window schema of L58 (this
corpus's reading of the Krasikov--Lagarias difference inequalities as size
windows, formalized inside this class) extends the ladder
(windowed k = 2 reaches 917/2500 and the windowed rungs reach
6887/10000 at k = 9) without leaving the axiom family -- so every
barrier proved over (i)-(vii) covers it.

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument: backward step structure, the level-k residue system, word
distinctness and sizes, the weighted split-adversary game, the
three-step soundness proof, and the level-1 emptiness theorem.
`evidence/main.py` machine-checks every load-bearing component in exact
integer/Fraction arithmetic: the backward step lemma against
brute-force preimages (both signs), the level-k edge relation against
actual integer children (k <= 4), the primitive-root anchor fact
(k <= 8), the per-element word-count reduction of the soundness proof
against exhaustive word enumeration on true tree data (both signs), the
level-1 exhaustive emptiness cross-check, and the full certificate
table (Bellman iteration at the witness compositions, certificates
re-verified term by term, identical r both signs, and the exact
rational comparison r^q >= beta^p for every table row).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L15 as the barrier program's arena: the axiomatized
congruence-counting class whose certified exponent ladder and formal
limits every level-k barrier theorem is stated over]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with the level-1 emptiness theorem repaired during its original adversarial
scrutiny (the first version failed when c_0 > 0; the repaired proof forces
c_0 = 0 first) and the anchor axiom (vii) added after the same scrutiny exposed
the all-zero-model vacuity -- both lessons are preserved on this page and in
L16's standing. The certificate table is machine-verified end to end, and the
claim is recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the statement audited clause-by-clause against the row of
record (wording pins included), every load-bearing proof step re-derived
hostilely (the lift trichotomy, retrace injectivity, the error term, all three
soundness steps with the iteration constants re-done by hand, and the repaired
two-phase level-1 argument), the evidence mutation-tested for teeth, and four
original attacks (a fully independent re-derivation of all three certificates by
enumeration with a tight-truncation check showing gamma + 10^-4 is NOT
certified, the witness-composition reduction on real tree data, the anchor
instantiated at tree level for five bases, and an extended level-1 certificate
hunt beyond the filed caps) -- that failed to refute the claim. The review's one
precision finding (the reduction leg never ran at the witness composition
itself) is repaired in the evidence as it stands. The open direction of the
ladder itself lives behind
[[research/g2_divergence/c2/congruence_counting_class_l15/doors/raise_the_certified_ladder/_index|the
raise-the-certified-ladder door]]: push k and the search caps, chase the sup
question sup_k gamma*_k = 1. No record of that review (revision, scope, verdict,
grade) is retained under `evidence/verify/`, so it confers no tier. On
2026-10-07 the Significance note on the charter map was corrected (the
T-tree and C-tree of b coincide only for b != 4 (mod 6); the T-tree is
always contained in the C-tree), and the proof's Krasikov-Lagarias comparison was
corrected (their x^0.84 is Theorem 6.1 at k = 11, not at level 3^9).

## Roadmap

- [ ]
  [[research/g2_divergence/c2/congruence_counting_class_l15/doors/raise_the_certified_ladder/_index|raise_the_certified_ladder]]
  -- higher k, bigger caps, the sup question sup_k gamma*_k = 1.
- [ ] Mixed-level growth soundness is NOT claimed (wording pin 2): the
  restated mixed anchor is open.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing has
  none.

**Next:**
1. Push the k = 4 floor past the k = 3 cap 0.7875 -- the door's next
   cross-level comparison.
2. Tighten the k = 4 ceiling through L164's tighten_the_ceiling door --
   richer move classes (triples, annealing-style walks, lifted level-3
   runners-up); exhaustive sweeps are out of reach at k = 4 (L432).
3. Chase sup_k gamma*_k = 1 -- either answer is structural for the
   whole method family.
4. Restate the anchor for mixed 2^j 3^k moduli to extend growth
   soundness beyond pure 3^k levels.

## Research

Approaches and exploratory work concerning L15 are collected in
[[research/g2_divergence/c2/congruence_counting_class_l15/_index|its research collection]].
