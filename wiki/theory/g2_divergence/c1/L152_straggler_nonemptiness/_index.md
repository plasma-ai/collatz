---
name: theory/g2_divergence/c1/L152_straggler_nonemptiness
desc: |
  L152 (straggler nonemptiness): at every pure-lattice depth b >= 1
  the coarsened key (u mod 27, T, kappa, B_b) fails to be
  one-generation determining -- an explicit same-unit pair (u0 = 5,
  two x values at equal integer scale K) agrees in the full depth-b
  key and differs in one child's K-drop. Every one-generation cut is
  a rational threshold on the frac normal form, and for u0 = 5 every
  threshold is off-lattice. Proved; map: C backward tree,
  in-statement.
tags: []
sources: []
id: L152
statement: |
  C-map backward-tree conventions, named in-statement: for an
  integer x >= 2 write N = 3x + 1; an odd unit u is an odd integer
  not divisible by 3; eps(u) = 2 if u == 1 (mod 3), else 1; the odd
  children of u are v_t = (2^(eps+2t) u - 1)/3 for t >= 0, and
  v_t <= x iff 2^(eps+2t) u <= N; a child is sterile iff
  v_t == 0 (mod 3). For an odd unit u <= x define
  T(u,x) = #{t >= 0 : v_t <= x}, K(u,x) = max{k >= 0 : 2^k u <= N},
  kappa(u,x) = K - eps - 2(T-1) in {0,1}, and
  frac(u,x) = log2(N/u) - K in [0,1). B_b(u,x) is the depth-b
  pure-lattice bucket: the 2b indicator bits
  frac(u,x) >= frac(+-b' log2 3), b' = 1..b, each decided by an
  exact integer comparison. The one-generation child data of the
  node (u,x) is the multiset, over the window t = 0..T-1, of tuples
  (v_t mod 9, K - K(v_t,x), T(v_t,x) mod 3, kappa(v_t,x),
  B_1(v_t,x), eps(v_t)), together with the sterile count; a
  coarsened key is one-generation determining if its value
  determines this multiset. Claim: for every integer b >= 1 there
  exist the common odd unit u0 = 5 and integers x1 != x2 with
  K(5,x1) = K(5,x2) =: K such that the nodes (5,x1), (5,x2):
  (key equality) agree in the full depth-b coarsened key
  (u mod 27, T, kappa, B_b); (data difference) have different
  one-generation child-data multisets -- the t = 1 child
  (v_1 = 13, fertile) realizes different K-drops (2 versus 1, hence
  different (T', kappa')), while every other child tuple agrees
  coordinate-by-coordinate. Consequently the coarsening
  (u mod 27, T, kappa, B_b) fails to be one-generation determining,
  for every b (per-format reading: for each b the witness pair
  exhibits one colliding key value; no claim that every key value
  collides). A second construction realizes the difference in a
  sterile child's K-drop (t = 0, v_0 = 3; drops 0 versus -1).
  Scope: nothing here bounds or fixes the straggler census;
  coarsened keys whose bucket contains affine cuts (additive 2^j
  terms) are not addressed; all of this is the +1 system.
  [map: C backward tree; frac normal form]
status: proved
tier: 0
depends_on: [L133, L14, L36, L55]
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T19:28:42Z
---

# theory/g2_divergence/c1/L152_straggler_nonemptiness

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_proof|_proof]]: Proof of L152 (straggler nonemptiness): frac normal form of every
one-generation cut, the off-lattice lemma (u0 = 5 thresholds are
never lattice points), threshold separation with tail bands, an
integer realization lemma, and the assembly; plus the sterile
variant and the sign-mirror transcription.

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence/_index|evidence/]]: Machine evidence for L152: off-lattice factor certificates for
every u0 = 5 decision threshold, exact pivot separation with
tail-band disjointness, and per-depth end-to-end reconstruction of
both witness pairs (fertile and sterile) from raw integers with
full key and child-data recomputation. Exact arithmetic only.

***

**Significance.** The boundary-consumption transition system (L133)
proves that the exact one-generation state of a backward-tree node is
the affine state sigma_1 = (u mod 27, T, kappa, affine bits), and
leaves as its first open item whether the natural PURE-LATTICE
coarsenings -- replace the affine bits by the depth-b bucket B_b of
3-power phase cuts -- fail at every depth, as measured collisions at
b <= 5 suggested. This claim closes that pure-lattice case: at every
depth b there is a straggler, an explicit key-equal pair with
different child data. The mechanism is sharp and quotable: every
one-generation decision is a rational threshold on the frac normal
form 2^frac = N/(2^K u), and for u0 = 5 every such threshold carries a
factor 5 in its reduced denominator -- it is never a lattice point
3^a 2^s, so a realization window straddling it avoids every lattice
cut of any fixed depth. The failure is therefore not an artifact of
shallow buckets: no fixed circle partition by 3-power cuts expresses
the additive -1 of the inverse map. For the exact-cover program this
is the necessity leg, pure-lattice case, of the missing-ingredient
characterization: refinement axioms that are lattice data at any
finite depth leave a nonempty straggler set at that depth.

**Conventions.** All objects are named in-statement and re-derived in
[_proof.md](_proof.md); the setting is the transition system of
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]
(the boundary-consumption theorem this page's straggler set lives
inside), whose inputs this page
restates: the odd-children formula is
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] (children
and the rotation v_{t+1} = 4 v_t + 1), the window membership
equivalence v_t <= x iff 2^(eps+2t) u <= N is
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]], and sterile
children are counted without recursing per
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]].
Every load-bearing identity is proved inline; the dependencies scope
the statement, not gaps in the proof.

**Honesty.** Two points. First, the quantifier structure: the proof carries "for
every b" by an argument (one off-lattice pivot threshold plus a positive-width
realization window), and the evidence re-executes the construction end-to-end at
b = 1..30 -- the machine range is illustration, never the strength of the claim.
Second, a presentational repair of the source argument this page re-derives: the
scale K of the witness pair must grow with b (the realization window narrows as
the depth-b lattice rationals accumulate near the pivot, so a single fixed K
serves only bounded b); the proof here states the choice K = K(b) explicitly.
Nothing mathematical changes -- the original argument's window-width condition
already forces exactly this. Scope exclusions are in-statement: no census claim,
no affine-refinement claim (see the
[[research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case/_index|affine_refinement_case]]
door), +1 system only; the sign mirror is a one-line transcription of the cut
shapes recorded in the _proof.md remarks, with nothing run or claimed for it.

**How to verify.** [_proof.md](_proof.md) is self-contained: the frac
normal form of every one-generation cut, the off-lattice lemma, the
threshold separation (finite list plus tail bands), the realization
lemma, and the assembly, plus the sterile variant.
`evidence/main.py` re-executes the whole chain from raw integers --
off-lattice factor certificates for every threshold, exact separation
and tail-band disjointness, and per-depth construction of both witness
pairs (fertile and sterile) with full key and child-data recomputation
and no threshold shortcuts -- at b = 1..30 (default) or b = 1..8
(--quick).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L152 as the exact-cover program's pure-lattice necessity leg: at every
lattice depth a straggler pair witnesses that no 3-power circle
partition expresses the inverse map's additive -1]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), machine-re-executed per depth by the evidence.
Author-recorded (tier 0): no report, grade or decision record of an
independent review names this claim as its subject. This card
describes a fresh-context refutation review that -- with the declared
K(b) presentational repair scrutinized hardest and found genuine (a
fixed K = 120 serves only bounded b; the window-width argument forces
K to grow with b, K ~ 1.585b suffices, and nothing mathematical
changes) -- matched the filed
statement to the row clause-for-clause; re-derived the proof by hand
(the frac normal form with its child-scale identity and B_1 pullback,
Lemma A coprimality, the 1/40 separation with tail bands, Lemma B, the
assembly, the multiset cancellation); confirmed all checks green both
modes with a 4/4 mutation battery convicting red in under 0.15 s; and
mounted original attacks (the no-dedup threshold multiplicity census,
deep-b reconstruction at b = 100/200 in the opposite realization
convention, and the exhaustive same-stratum completeness probe over
5,972 nodes) that failed to refute the claim. The review's harness is
retained verbatim under
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.
Two review findings are folded in: the Selector paragraph's exclusion
display in [_proof.md](_proof.md) is repaired (its inflated chain read
10u < 8u; the un-inflated route closes), and the
tautological-after-dedup distinctness checks are closed by the census
that harness runs. On 2026-10-07 the proof's Remark 2 and the
parenthetical above were corrected: the window-width condition forces
K to grow with b, and linear growth K ~ b log2 3 suffices; it does
not force linear growth.

## Roadmap

- [ ] The affine half of the coarsening question -- the
  [[research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case/_index|affine_refinement_case]]
  door, reduced there to a separation statement between filtration generations.
- [ ] Tier 1 needs a retained record under `evidence/verify/` of an
  independent fresh-context refutation review -- a report naming its subject
  paths and date with its verdict, and a grade by a separate grader; the
  retained reviewer harness under `evidence/verify/` is a leg, not a report.

**Next:**

1. Prove the generation-separation statement (generation-(g+1) cuts
   not expressible over any fixed truncation) -- the door's reduction
   target, consumed from the g -> g+1 growth induction recorded on
   L163's doors.

## Research

Approaches and exploratory work concerning L152 are collected in
[[research/g2_divergence/c1/straggler_nonemptiness_l152/_index|its research collection]].
