---
name: theory/g2_divergence/c2/L16_negation_transfer_isomorphism
desc: |
  L16 (negation transfer): a -> -a mod 2^j 3^k is an isomorphism of
  the 3n+1 and 3n-1 backward level systems; certificates and
  derivability transport with identical rate. Corollary (standing
  falsifier): no level-k congruence-counting derivation certifies
  co-x^delta completeness of the tree of 1 for delta below the
  certified exponent, because true 3n-1 data (three disjoint trees)
  pulls back to a +1 model. Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L16
statement: |
  In the level systems of the congruence-counting class (L15) over
  the shortcut maps T_eps(n) = n/2 (n even), (3n + eps)/2 (n odd):
  negation N(a) = -a mod 2^j 3^k is an isomorphism of the +1 and -1
  level systems (availability, even edges, odd edges, dead classes
  all correspond); game values, certificates, and level-k
  derivability transport under N with identical certificate data
  (e, o, r, and c up to relabeling), the effective constants being
  per-application. Corollary (standing falsifier theorem): for every
  level k, no level-k derivation certifies co-x^delta completeness
  of the tree of 1 ("sum_a f_a(x) >= x - C x^delta") for any
  delta < gamma-hat, the best certified counting exponent (this
  corpus certifies 1093/2500 at fixed composition (L15) and
  6887/10000 windowed (L58); self-strengthening with every better
  certificate),
  because the true counting data of the three pairwise disjoint
  T_{-1} trees of 1, 5, 17 pulls back along N to a level-k model of
  the +1 axioms whose complement provably contains two disjoint
  trees of size >= C x^gamma-hat. Class boundary (B1): class-blind
  anchoring transports; class-naming anchoring ("the anchor lies in
  the class of 1 specifically") is exactly what does not; the sign
  of the additive constant (e.g. rho-positivity) and absolute
  ordering facts beyond the scales do not transport.
  [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: [L15]
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T21:09:48Z
---

# theory/g2_divergence/c2/L16_negation_transfer_isomorphism

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_proof|_proof]]: Proof of L16: the negation isomorphism of level systems, transport
of game values and certificates, the mixed-moduli extension with
its growth caveat, the exact T_{-1} cycle and tree-disjointness
lemmas, and the co-completeness barrier theorem via model
pullback.

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/evidence/_index|evidence/]]: Machine evidence for L16: exhaustive negation-isomorphism checks
(k <= 7, plus mixed moduli against integer children), entrywise
word-count transport, certificate transport with bit-identical
rate at k = 2 and 3, the three T_{-1} cycles and disjointness, and
the basin census to 10^6. Exact arithmetic; ~0.3 s quick, ~1.2 s
full.

***

**Significance.** This is the sharp, method-specific form of the
classical "3n-1 cousin test". The informal test warns that an argument
valid verbatim for 3n-1 must be wrong; this claim replaces the warning
with a mathematical object on which every level-k congruence-counting
derivation provably breaks, and quantifies the breakage. Under
T_{-1} the ground truth is three pairwise disjoint backward trees
(of 1, 5, and 17), each certified to contain >= C x^gamma-hat integers
up to x by the machinery of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] (whose
certificates apply to every admissible base, either sign -- this is
where the transported rate does real work) and, for the windowed
figure, by L58's soundness theorem. Negating residues pulls
the true tree-of-1 counting data of T_{-1} back to a perfectly valid
model of the +1 axioms; in that model the tree of 1 misses at least
two disjoint trees' worth of integers. So no derivation sound over the
class can ever prove the +1 tree of 1 is co-x^delta complete below the
certified exponent -- although that statement is (conjecturally) true.
Any valid proof of co-polynomial completeness, a fortiori of the full
conjecture or of any exact cover anchored to the basin of 1, must
consume input outside the class at every level: input that is not
residue-functorial.

**The barrier's exact reach, honestly bounded.** (1) It caps
CO-COMPLETENESS claims. It does not yet cap DENSITY claims "lower
density of the tree >= rho" for rho < 1: in the pullback witness the
complement has density 0 as far as this corpus proves (the near-1/3 basin
census is empirical color only, never load-bearing). Closing the
density version needs a proven positive-density lower bound for
tree_{-1}(5) -- an open door below -- or synthetic separation models,
which graduated into the realization-barrier claims L88, L89, L113
(filed separately). (2) It SELF-STRENGTHENS: any better certified
exponent raises gamma-hat with no new argument; the unconditional
in-class figure is 1093/2500 (L15, k = 4), and the windowed ladder of
L58 (the window-schedule extension, this area) pushes the certified
figure to 6887/10000 at k = 9. (3) The isomorphism
covers mixed moduli 2^j 3^k for TRANSFER statements; growth soundness
at mixed levels is not claimed (see the wording pins on L15 and the
mixed-anchor door below).

**Wording pin (citation guard).** The registry row compresses the
transport corollary to "identical constants"; the clause filed here
follows the corrected corollary of the page of record -- identical
certificate data (e, o, r, and c up to relabeling), with the
effective constants (C, x_0) per-application and never claimed
equal. Anyone quoting the row's literal wording should quote this
modernization with it.

**The vacuity lesson (preserved deliberately).** As first stated, the
falsifier corollary was VACUOUS: without an anchor axiom the all-zero
assignment satisfies the class axioms (i)-(vi), every positive
statement is underivable for free, and the "barrier" says nothing. The
repair is the class-blind anchor (vii) of L15 -- some effective x_1
has f_a(x_1) >= 1 for every unit class a -- which the true tree
satisfies (L15, Theorem 1 Step 1) and which survives pullback
precisely because it names no residue: N permutes the unit classes.
The class-SEEING variant ("the anchor element lies in the class of 1")
fails under pullback -- the anchor element lands in class -1 -- and
that failure is not a defect but the discovery: it locates the exact
boundary (B1) between what the method family can and cannot see. The
quantified threshold form of that boundary is L57 (the quantified
anchor barrier, this area): value-pinned anchoring at the class of 1
transports into counter-models exactly down to threshold 3^k - 1. The
first candidate for the missing
non-transportable ingredient -- the sign of the additive constant,
e.g. positivity of the parity-vector remainder -- is developed in the
missing-ingredient characterization L151 with the pin-graft calculus
L162 (siblings, filed separately).

**The falsifier as an operating protocol.** The theorem yields a
per-proposal test: transport a proposed counting argument's defining
data along N and check each clause against the true T_{-1} ground
truth (three disjoint certified trees). Two worked instances are
recorded here as the protocol's calibration: a sign-blind ray-family
spec transports TRUE (its counting content is an exact subsystem both
signs share -- the payload: covering the class 0 mod 3 reduces with
equality to root-reachability of the odd multiples of 3), while a
value-pinned anchored-ray spec is SIGN-SEEING exactly at its
completeness clause (under T_{-1} the same recursion re-anchors to the
1-basin and provably misses the 5- and 17-basins). Whether the three
T_{-1} basins exhaust all of N is OPEN -- nothing here may be built on
an exactly-three-basins form.

**How to verify.** [_proof.md](_proof.md) contains the isomorphism
theorem (four one-line congruence checks), the transport corollary
(induction through the game recurrence), the mixed-moduli extension
with its growth caveat, the exact cycle and disjointness lemmas for
T_{-1}, and the barrier theorem with its model semantics spelled out.
`evidence/main.py` machine-checks the isomorphism exhaustively
(k <= 7, plus mixed moduli against actual integer children), the
entrywise word-count transport identity, certificate transport with
bit-identical rate at k = 2, 3, the three T_{-1} cycles and their
disjointness, and the basin census (every n up to the bound resolves
into exactly one of the three trees).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L16 as the barrier program's falsifier theorem: the negation
isomorphism that makes the 3n-1 cousin test a proved co-completeness
cap on the whole congruence-counting class]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
the isomorphism and transport are elementary and machine-checked exhaustively at
small levels, and the barrier follows from them plus L15's soundness applied on
the T_{-1} side. The original vacuity defect and its anchor-axiom repair are
recorded above as permanent method lessons -- the vacuity-lesson block IS this
page's statement-repair declaration; there is no separate repair marker. The
claim is recorded by its author (tier 0). This card describes a fresh-context
refutation pass -- the repaired falsifier corollary re-derived as a hostile
reviewer (the pullback preserves the class-blind anchor precisely because it
names no residue; cycle arithmetic hand-checked around the full 11-cycle; Lemma
E's consumption of L15 soundness at bases 5 and 17 verified legitimate), the
statement audited against row and page of record, the evidence mutation-tested
for teeth, and five original attacks (certificate transport at k = 5 beyond the
filed range, mixed isomorphism with integer children at (5, 3) and (3, 4), the
B1 boundary machine-instantiated on the actual pullback model from real tree
data, Lemma E's aggregate inequality instantiated on real cousin-tree data at
four scales to 2e6, and the basin census extended to 4e6) -- that failed to
refute the claim. Open directions live behind
[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/positive_density_for_cousin_trees/_index|the
positive-density door]] (upgrade the barrier from co-completeness to density
claims) and
[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/mixed_moduli_growth_anchor/_index|the
mixed-anchor door]] (restate the anchor so growth soundness extends to mixed
moduli). No record of that review (revision, scope, verdict, grade) is retained
under `evidence/verify/`, so it confers no tier. On 2026-10-07 the statement's
figure for gamma-hat was corrected from "this corpus certifies 1093/2500" to
1093/2500 at fixed composition (L15) and 6887/10000 windowed (L58), since L58's
statement certifies 6887/10000 at k = 9 inside L15's class for every base prime
to 3, both signs, and Lemma E and Theorem F of [_proof.md](_proof.md) take any
certified exponent.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/positive_density_for_cousin_trees/_index|positive_density_for_cousin_trees]]
  -- the barrier caps co-completeness, not yet density claims.
- [ ]
  [[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/mixed_moduli_growth_anchor/_index|mixed_moduli_growth_anchor]]
  -- transfer holds at mixed moduli; growth soundness does not.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing has
  none.

**Next:**
1. Prove a positive-density lower bound for tree_{-1}(5) (or
   tree_{-1}(17)) -- the one missing input that upgrades the
   co-completeness barrier to a density barrier verbatim.
2. Restate the anchor axiom via odd-step elements so the doubling
   orbit's reach stops binding and growth soundness extends to mixed
   moduli 2^j 3^k.

## Research

Approaches and exploratory work concerning L16 are collected in
[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/_index|its research collection]].
