---
name: theory/spine_potential/L39_negative_cycle_shadows
desc: |
  L39 (negative-cycle shadows kill the give-back rule): on both
  negative recharge cycles of Syr the give-back rule never fires;
  their integer shadow classes, realized at every depth, carry
  non-firing windows on which every potential n^alpha g(t(n)) grows
  geometrically, so give-back (O1) cannot be discharged by congruence
  input within the finite-residue fragment of the schema-v2 partition
  scope. Proved; map: Syr.
tags: []
sources: []
id: L39
statement: |
  Negative-cycle shadows kill the give-back rule: on both negative
  recharge cycles of Syr -- (-5, -7) and (-17, -25, -37, -55, -41,
  -61, -91) -- the give-back rule S_gb (stop at the first odd iterate
  with t = 1 reached by a block with v >= 2) never fires; their
  integer shadow classes, realized at every depth, carry non-firing
  windows on which every potential Phi(n) = n^alpha g(t(n)) grows
  geometrically (by a factor greater than (9/8)^{alpha L} resp.
  (2187/2048)^{alpha L} over L periods, for every alpha > 0 and
  every positive gauge g).
  Consequently, within the finite-residue fragment of the schema-v2
  partition scope (K) of L38, the firing obligation (O1) for the
  give-back rule cannot be discharged by congruence input, nor --
  conditionally on L31 -- by prefix-density input. Parametric class
  families are outside this claim's scope, and a discharge by new
  pointwise exit arithmetic is not excluded. [map: Syr]
status: proved
tier: 0
depends_on: [L26, L28, L31, L37, L38]
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T22:42:32Z
---

# theory/spine_potential/L39_negative_cycle_shadows

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L39_negative_cycle_shadows/_proof|_proof]]: Proof of L39 (negative-cycle shadows kill the give-back rule):
exact cycle facts, the shadow-forcing theorem with its depth
ledger (tight at max-t-closing phases), geometric growth of every
gauged potential along non-firing prefixes, and the two-pronged
kill of the give-back rule's firing obligation within the
finite-residue fragment of the schema-v2 partition scope.

[[theory/spine_potential/L39_negative_cycle_shadows/evidence/_index|evidence/]]: Machine evidence for L39: exact cycle closure and profiles, S_gb
silence at every phase, shadow forcing with exact geometric growth,
depth-ledger sharpness, CRT realization mod 3, the arrival-at-1
edge, checker rejection of a give-back certificate on a shadow
class, and mutation falsifiability legs.

***

**Significance.** This is the route's first kill on the far side of
the [[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] reduction:
it takes the most natural symbol-reading stopping rule left alive by
the schema-v1 emptiness theorems -- the give-back rule, which stops a
window exactly when the orbit repays an excursion -- and proves its
firing obligation is beyond the reach of congruence arguments over
finite residue partitions. The mechanism is the map's own negative
cycles: each one is a 2-adic periodic point whose (v,t)-word is
forced onto positive integers to arbitrary depth, and on both
recharge cycles that word never fires the rule while every admissible
potential grows geometrically along it. The same mechanism underlies
the area's bounded-depth kill (L27, whose trailing-ones chains are
integer shadows of the fixed point -1), and the capstone L62 reuses
this kill as the never-fire horn of its dichotomy.

**Scope and honesty.** The registry claim carries the congruence half
unconditionally: the theorem and prong (a) of the kill are proved outright, and
prong (b) excludes congruence data unconditionally. The density half -- that
prefix-density input cannot discharge (O1) either -- rests on
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|the density-envelope
claim L31, whose odd-density trichotomy supplies the divergence-compatible
window]] (a bound on prefix densities that, by L31's caveat (v)(a), gives no
per-window density floor; both cycles' block densities 2/5 and 7/18 lie inside
that window) and is exactly as strong as L31's standing; the arithmetic
sub-facts are exact (the densities p/(p + sigma) follow from the
cycle profiles that evidence leg 1 re-checks), but the envelope is an import
(the
[[research/spine_potential/negative_cycle_shadows_l39/doors/density_discharge/_index|density
discharge door]]). The kill is scoped to the finite-residue fragment of L38's
(K): parametric class families evade the pigeonhole member-wise (the
[[research/spine_potential/negative_cycle_shadows_l39/doors/parametric_family_escape/_index|family
escape door]]), and a genuinely new pointwise exit bound from the shadows -- the
recharge/re-entry arithmetic -- remains open (the
[[research/spine_potential/negative_cycle_shadows_l39/doors/route2_new_arithmetic/_index|route-2
door]]). The kill never asserts "(O1) is false": the unbounded firing obligation
actually follows from the conjecture itself, which is why it is stated as
bounded-form-false plus undischargeable-from-data.

**How to verify.** [_proof.md](_proof.md) is self-contained given its
named inputs: exact cycle facts, the shadow-forcing theorem with its
depth ledger, and the two-pronged kill with the pigeonhole's
2-power/CRT case split. `evidence/main.py` re-verifies every machine
leg standalone: exact cycle closure and profiles, rule silence at
every phase, shadow forcing and exact geometric growth with the
affine form, tightness of the depth ledger one bit below at
max-t-closing phases, CRT realization in every class mod 3, the
arrival-at-1 edge, the
schema-v2 checker's rejection of a give-back certificate on a shadow
class, and mutation legs for each zero-hit scan.

**Standing.** Proved in [_proof.md](_proof.md) as scoped above,
consuming [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]
(block determination and affine forms),
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] (the
excursion obstruction that leaves the give-back rule as the live
candidate), [[theory/spine_potential/L37_vt_transition_structure/_index|L37]]
(symbol determinacy and reading depths), and
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] (the schema
whose (O1) it defeats); the density half is conditional on L31.
Author-recorded at tier 0. An independent fresh-context refutation
review -- the forcing/no-fire/growth/gauge battery re-run at every cycle
phase for L = 1..8 with a self-designed exact deviation law and a
per-phase ledger probe, a cycle census over |n| <= 10^5 finding only
the three known negative cycles (max excursion ~3.4 x 10^8), the
preimage-of-1 quantifier checked exactly with CRT planting realizing
every residue mod 3, 5, 7, and 15 (144 checks), a self-designed
fake-cycle probe over 18 perturbed cycle words, and a full re-run
audit of the evidence legs -- is described here as having failed to
refute the claim; no report, grade or verification record of that
review is retained in this repository, so it warrants no tier, and the
claim stands as author-recorded until a record is filed under
`evidence/verify/`. [_proof.md](_proof.md) states the depth ledger per
phase (max_j (s_j + t_j + 1)), with tightness at d_L - 1 exactly at
max-t-closing phases. No Lean declaration for this claim exists in this
tree, and no tier is asserted on kernel grounds. On 2026-10-07 the
statement's growth clause was corrected from an exact ratio (9/8)^alpha
resp. (2187/2048)^alpha per period to a factor greater than
(9/8)^{alpha L} resp. (2187/2048)^{alpha L} over L periods, the strict
lower bound that [_proof.md](_proof.md) theorem (iii) proves. On
2026-10-07 the proof's theorem was restricted from every odd integer
n = x (mod 2^{d_L}) to every positive one: (iii) fails at n = x itself
(ratio 1) and at negative n, where rho > 0 puts the ratio below
(3^p/2^sigma)^L, and Phi is defined on positive integers.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim in the certificate stratum as the first kill past
the schema-v2 reduction: the negative-cycle shadow mechanism that
defeats the give-back rule's congruence discharge and feeds the
capstone's never-fire horn]].

## Roadmap

- [x] Proved in [_proof.md](_proof.md): both recharge cycles' shadows
  never fire S_gb, every gauged potential grows geometrically along
  the non-firing windows, and the congruence prong of the (O1) kill
  is unconditional.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] Evidence green: exact cycle closure and profiles, rule silence
  at every phase, shadow forcing with exact growth, depth-ledger
  sharpness, CRT realization, the checker rejection, mutation legs.
- [x] Walled:
  [[research/spine_potential/negative_cycle_shadows_l39/doors/parametric_family_escape/_index|parametric_family_escape]]
  by the statement's own scope,
  [[research/spine_potential/negative_cycle_shadows_l39/doors/refutation_probes/_index|refutation_probes]]
  with designs preserved as evidence legs.
- [ ] Conditional wall:
  [[research/spine_potential/negative_cycle_shadows_l39/doors/density_discharge/_index|density_discharge]]
  stands exactly as firmly as L31 -- the density half of the kill inherits that
  import's standing.
- [ ] The open frontier:
  [[research/spine_potential/negative_cycle_shadows_l39/doors/route2_new_arithmetic/_index|route2_new_arithmetic]]
  -- a pointwise exit bound from deep shadows quantitatively strong enough to
  beat the geometric growth of theorem (iii).

**Next:**

1. The recharge/re-entry arithmetic on the route-2 door: how an
   integer orbit that has tracked a negative cycle's word to depth d
   must break from it, with enough control to discharge the give-back
   rule's (O1).
2. Raise the standing of L31 (the density envelope): the density prong
   of this kill is exactly as strong as that import.

## Research

Approaches and exploratory work concerning L39 are collected in
[[research/spine_potential/negative_cycle_shadows_l39/_index|its research collection]].
