---
name: research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy
desc: |
  Open literature lead: the (GM) fence -- boundaries not eventually
  per-residue polynomial for any fixed modulus -- matches Kohl's
  published tame/wild dichotomy for residue-class-wise affine
  mappings: tame iff the power-moduli stay bounded, and Kohl 2007
  proves wildness for Collatz-like rcwa classes. A surviving MS
  boundary is a wild object in rcwa language, so published tameness
  criteria are the existing toolbox for the regime the corpus's
  fixed-modulus kills leave open. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy

[[research/models_computation/threshold_boundary_resolved_l141/leads/_index|..]]

***

**Status: open.**

The host claim's necessity statement fences where every surviving MS
boundary lives: (GM) -- phi not eventually per-residue polynomial
for ANY fixed modulus -- and its (c-infinite) fence records the
exact obstruction as BLOCKED, deliberately not a theorem. Published
mathematics has formalized exactly this bounded-vs-growing-modulus
divide for a closely matching object class. This entry records the
correspondence and the toolbox it opens.

**The published dichotomy.** A residue-class-wise affine (rcwa)
mapping of Z is affine on each residue class of some fixed modulus;
its powers are again rcwa, and the mapping is called tame when the
moduli of its powers stay bounded, wild when they grow without
bound. S. Kohl, "Wildness of iteration of certain residue-class-wise
affine mappings", Advances in Applied Mathematics 39 (2007), no. 3,
322-328, doi:10.1016/j.aam.2006.08.003, proves wildness -- unbounded
power-moduli -- for every surjective, non-injective rcwa mapping
(Theorem 2.9), the Collatz mapping among them, and the
surrounding RCWA structure theory supplies tameness criteria and a
structure theory of tame rcwa mappings and groups. Tier-0 context
throughout: the dichotomy and the wildness theorems are read from
literature outside this tree, nothing below rests on them as
verification, and the paper is held on
[[../library/kohl_2007_wildness_residue_class_wise_affine/_index|the
Kohl (2007) card]], claims checked there: Conjecture 1.1, Definitions
1.2-1.3, Example 1.4, its wildness criterion Theorem 2.9 (page 326) and
its table of examples, Table 1 (page 327), read clause by clause on the
page images.

**Where it meets the corpus.** The corpus's fixed-modulus kills have
pushed every surviving certificate into the growing-modulus regime
from two sides. Boundary side: the host's collapse criterion retires
any threshold form eventually per-residue polynomial for some fixed
modulus, and
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90's
all-degrees, all-moduli trajectory kill transfers to MS boundary
trajectories]];
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140
resolves the seeded non-affine shapes and leaves uncapped v_2
keying, non-polynomial primaries, unbounded secondaries, and
ordinal-valued primaries undecided]]. Annotation side:
[[theory/models_computation/L109_all_degrees_annotation_kill/_index|no
fixed-modulus per-residue polynomial family of any degrees
represents the certificate annotations s_p, N_p]], and
[[theory/models_computation/L127_affine_annotation_kill/_index|no
fixed-modulus affine family does either]]. In rcwa language the
retired side is exactly the tame side, and a surviving MS
certificate boundary in the (GM) regime is a wild object -- so
Kohl's published tameness criteria and the structure theory of tame
rcwa mappings are the existing toolbox for the regime
[[research/models_computation/threshold_boundary_resolved_l141/doors/seed_at_gm/_index|the
seed_at_gm frontier door asks for routes into]].

**What it chains toward.** The spine certificate program: any
monovariant discharge routes through
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24's kernel
interface (tier 1), which converts format-agnostic (W, Phi, m)
certificate data into global convergence]] and
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38's schema-v2
reduction, which localizes all unbounded arithmetic of a
stopping-rule certificate into its firing condition]]. Pricing the
growing-modulus regime prices the habitat every surviving
descent/monovariant certificate must inhabit before those
reductions can fire -- either the published criteria supply pricing
lemmas for the shapes the fixed-modulus kills left undecided, or
they supply theorem-grade confirmation that the (c-infinite) fence
coincides with a published dichotomy. Navigation only: this entry
asserts correspondence and possibility, never standing; the tier
language above is read off the live pages.

**Upgrade condition.** Import the tame/wild definitions in-tree as
corpus material and verify the exact statements of Kohl 2007's
wildness theorem (Theorem 2.9, page 326) and its table of examples
(Table 1, page 327; six classifications stated without proof) against
the held copy -- done on the card at claims-checked grade; then test whether tameness criteria decide any of
L140's undecided boundary shapes -- uncapped v_2 keys, unbounded
secondaries. The cheap kill is a mismatch of object classes: an
rcwa mapping is a self-map of Z whose modulus grows in the ITERATE,
while an MS boundary is a trajectory function phi whose modulus
grows in the KEYING -- if the divide does not transport across that
difference, the lead dies at the definitions and this entry says
so.
