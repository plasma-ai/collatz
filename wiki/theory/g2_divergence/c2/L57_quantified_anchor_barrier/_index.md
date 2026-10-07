---
name: theory/g2_divergence/c2/L57_quantified_anchor_barrier
desc: |
  L57 (quantified anchor barrier): the co-completeness barrier of
  L16 survives value-pinned anchoring of the class of 1 exactly down
  to the threshold 3^k - 1 -- pullback witness attaining the floor,
  matching floor lemma (no negation pullback goes below), a
  per-derivation union form covering level mixing, and dilation
  rigidity at thresholds below 2. Below the floor the question is
  open at every level, including k = 1. Proved; map: T_eps (3n+-1)
  shortcut.
tags: []
sources: []
id: L57
statement: |
  Work with the shortcut maps T_eps (eps in {+1, -1}) on positive
  integers, T_eps(n) = n/2 for n even, (3n + eps)/2 for n odd, the
  level-k congruence-counting class of L15 (axioms (i)-(vii)), and
  the negation transport of L16. For a level k >= 1 and a threshold
  A > 0, the value-pinned anchor (vii''_{k,A}) asserts: the counting
  data contains an element of the residue class of 1 mod 3^k with
  size at most A. Then: (a) threshold theorem: for every
  A >= 3^k - 1, every exponent gamma-hat certified for the -1 system
  (this corpus certifies 1093/2500 at fixed composition (L15) and
  6887/10000 windowed (L58)), every delta < gamma-hat and every
  constant C, the co-x^delta completeness statement ("sum_a f_a(x) >=
  x - C x^delta for all large x") is not derivable from the +1
  axioms (i)-(vii) plus (vii''_{k,A}); the witness is the negation
  pullback based at 3^k - 1, attaining the floor, and the base-1
  pullback provably fails the sharp k = 3 instance, so the content
  is real. (b) Matching floor: no negation pullback has a class-1
  element of size below 3^k - 1, so the threshold is exact for the
  pullback technique. (c) Per-derivation form: any derivation citing
  the +1 axioms at finitely many levels, sharp anchors
  (vii''_{k,A_k}) with A_k >= 3^k - 1 on a finite level set, and any
  inter-level consistency instances true of integer counting data is
  defeated by a UNION of pullback trees (a single-base witness is
  provably impossible: 8 and 26 have disjoint -1 forward orbits);
  class-blind and unquantified-class-seeing derivations all fall to
  the one universal base-1 model. (d) Dilation rigidity: for every
  threshold A < 2 and every rational lambda >= 1, the dilated data
  u_a(x) = f_a(lambda x) of any negation pullback fails to be a
  model value-pinned at A. Below the floor (some A_k < 3^k - 1) no
  pullback or union-of-pullbacks countermodel exists and the
  derivability question is OPEN at every level: at k = 1 the
  synthetic shunt-ray model witnesses thresholds A >= 8 with polylog
  count (A in [2, 8) at k = 1, at or above the floor 2 and covered
  by (a), has no polylog-count witness), and the dilation band
  A in [2, 3^k - 1) and synthetic below-floor models at k >= 2 are
  open. [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: [L15, L16, L88]
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T22:49:57Z
---

# theory/g2_divergence/c2/L57_quantified_anchor_barrier

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_proof|_proof]]: Proof of L57: the value-pinned anchor, the disjointness case
split, the threshold theorem (witness at 3^k - 1), the matching
floor, nested-or-disjoint unions, the per-derivation barrier with
the permanently-clear 2^J*17 witness ray, the canonical split, and
dilation rigidity at thresholds below 2 with exact scope.

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence/_index|evidence/]]: Machine evidence for L57: floor-base congruence/minimality checks
(k <= 12), cycle invariance, the sharpness and union-necessity
orbit facts, witness-ray clearance (numeric sweep + the all-k
algebraic ingredients), the dilation companion identity, and the
small-x censuses by forward-orbit membership. Exact integers;
~0.05 s quick, ~0.2 s full.

***

## What the barrier says

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] (the machinery
this claim extends: pullback models, three disjoint certified trees, the
falsifier corollary) shows that co-x^delta completeness below the certified
exponent is not level-k derivable from the axioms of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] (the certificate
class whose soundness theorem and certified exponents this claim consumes). The
natural escape attempt is to strengthen the axioms: pin an element of the
residue class of 1 -- the class the true tree of 1 anchors at size 1 -- below
some explicit size A. This claim quantifies exactly how far that escape can be
pushed before the counter-model machinery stops following: the pullback
witnesses follow down to A = 3^k - 1 and provably no further. The floor is
attained (Theorem 2's witness has its class-1 element at exactly 3^k - 1),
matched (Lemma 3: no pullback goes below), and rigid (Lemma 8: rescaling the
data cannot cheat the floor down to thresholds below 2 -- the
[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/rescaling_rescue/_index|rescaling_rescue]]
attack is walled by exactly this rigidity). What any exact cover must consume,
per this technique boundary, is an anchor of the class of 1 at threshold BELOW
3^k - 1 -- multiplicative smallness jointly with the residue, quantified. That
is the B1 interface in threshold form: the sign of the additive constant does
not transport (L16), and anchoring the class of 1 transports exactly down to
3^k - 1.

## The entailment lesson

An earlier form of this claim stated the strengthening as an
UNQUANTIFIED "class-seeing effective anchor": the counting data
contains an element of the class of 1 at some effective size. That
form is vacuous: the class of 1 mod 3^k is a unit class, so the
anchor axiom (vii) of L15 already entails an effective anchor
there, and the unquantified extension adds no models and no power.
The repair is the threshold quantification (vii''_{k,A}) above,
whose floor lemma the earlier form had already proved. The
program-level lesson is recorded because it recurs: classifying
anchor axioms by whether their SYNTACTIC FORM transports under the
negation map N is the wrong test -- an axiom whose form does not
transport can still be entailed by transportable axioms and then
adds nothing. The criterion that matters is transport of the MODEL
CLASS; the threshold quantification is what that criterion looks
like in practice.

## The k = 1 below-floor scope repair

A superseded reading of this claim recorded the below-floor question at k = 1 as
settled, on the grounds that the synthetic shunt-ray model of
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]] (the sibling
whose root-size-8 model this claim consumes as its k = 1 below-floor witness)
could be rescaled to value-pin below the floor with polylog count. That reading
is unsound and is not part of this claim: L88 proves modelhood and the cap axiom
only at root size 8, so the caveat witnesses thresholds A >= 8 only; the
eps = -1 rescale is provably impossible (root class 1 forces two elements at
sub-2 scale, the same mechanism as Lemma 8); and an eps = +1 rescale with root
size in [7/4, 2) is unproved. What stands at k = 1: value-pinning at A >= 8
certifies nothing polynomial (the synthetic model has Theta((log x)^2) count),
thresholds A in [2, 8) -- at or above the k = 1 floor 3 - 1 = 2, so covered by
Theorem 2 -- have no polylog-count witness, and the below-floor boundary is open
at k = 1 exactly as at every other level. The
[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary/_index|below_floor_boundary
door]] (the open boundary this claim leaves) records the three open fronts.

## Cross-formalism corroborations (inform only)

The generator-level counterpart of the negation isomorphism -- odd
predecessors form a single affine orbit of sigma(x) = 4x + 1 with
sigma_-(-x) = -sigma(x) -- was derived independently in the
backward-tree formalism (L14, sibling claim of this area; plain
reference, cross-cluster). A depth-graded residual obstruction
reaching the same missing ingredient from the builder's side
(anchor depth >= c log x / log log x under positive density) is
clause (e) of the anchored ray family L56 (sibling, cross-cluster;
plain reference), which the missing-ingredient claim L151 consumes.
Nothing here is built on either.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L57 as the barrier program's threshold theorem: value-pinned anchoring
of the class of 1 transports into counter-models exactly down to
3^k - 1, quantifying the B1 boundary L16 located]].

## Standing

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), with the k = 1 below-floor scope repair
declared above and faithful to the dated retraction of record. The
claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the statement matched
clause-for-clause to the row of record including (d) dilation
rigidity, the scope repair verified point-for-point (root-size-8
witness scope, the eps = -1 rescale impossibility, the unproved
eps = +1 band, the re-opened k = 1 question) and the superseded
"k >= 2 phenomenon" blanket confirmed correctly dropped; every
load-bearing step re-derived hostilely (the Lemma 1 case split,
Theorem 2's unit/congruence/pullback-anchor facts, the k = 3
sharpness orbit, Lemma 5's order-16 argument -- ord(3 mod 17) = 16
forces 4 | k forces 5 | 3^k - 1 -- with its legitimate absorption
of the all-k ray-clearance strengthening, Theorem 6's union witness
with the 8/26 orbit disjointness, both cases of Lemma 8 with
the x < 2 window, and the companion u = 2*3^(k-1) - 1); both
evidence modes green with four mutation probes convicting red and
fast; the doors audited against the old posed-attack record; and
three original attacks the filed evidence never runs (a mass audit
of the counter-model core on [1, 50000] -- ~781x beyond the
filed x = 64 -- with exact pairwise tree disjointness and the
Theorem-2 completeness-failure inequality holding at four scales on
a thin real margin, a Lemma 8 ingredient battery on eight fresh
bases including the first honest m_1 < b case, and an honest
computation of the base-1 pullback's true class-1 minimum at k = 3,
which is 53 > 26, confirming the sharp-instance failure) -- that
failed to refute the claim. The review's one precision finding (the
sharpness paragraph leaned on the ray-entailed 512 where the honest
minimum is 53) is folded in [_proof.md](_proof.md) as it stands.
The review's harness is retained verbatim under
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/evidence/verify/_index|evidence/verify/]]
as a reviewer leg; no report, grade or other record of the review
(subject paths and date, scope, verdict) is retained there, so it
confers no tier. On 2026-10-07 the statement's (d) qualifier was
corrected from "A in [2, 8) at k = 1 is unwitnessed" to "has no
polylog-count witness", since the k = 1 floor is 3 - 1 = 2 and
Theorem 2 ([_proof.md](_proof.md) sec 3) witnesses every A >= 2;
the same correction is made in the scope repair above and in
[_proof.md](_proof.md) sec 7. On 2026-10-07 the statement's figure for
gamma-hat was corrected from "this corpus certifies 1093/2500" to 1093/2500
at fixed composition (L15) and 6887/10000 windowed (L58), matching L16's
statement and L58's (6887/10000 at k = 9, sign-uniform for every base
prime to 3, so for the -1 trees of 1, 5 and 17).

## Roadmap

- [ ]
  [[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary/_index|below_floor_boundary]]
  -- derivability below 3^k - 1 open at every level, on three fronts.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject paths, the date
  and its verdict, graded by a separate grader. The review described in Standing
  left only its harness there.

**Next:**
1. Front 1: build (or refute) a synthetic below-floor model at some
   k >= 2 -- either outcome moves the floor from technique boundary
   toward derivability boundary.
2. Front 2: decide the dilation band A in [2, 3^k - 1) -- a growth
   bound that closes it or a dilated witness that survives it.
3. Front 3: the k = 1 band A in [2, 8) at polylog-count grade --
   Theorem 2's pullbacks witness it, but neither a polylog-count
   witness nor an obstruction to one is known.

## Research

Approaches and exploratory work concerning L57 are collected in
[[research/g2_divergence/c2/quantified_anchor_barrier_l57/_index|its research collection]].
