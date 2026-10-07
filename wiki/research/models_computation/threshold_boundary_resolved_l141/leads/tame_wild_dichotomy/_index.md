---
name: research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy
desc: |
  Open literature lead: the (GM) fence -- boundaries not eventually
  per-residue polynomial for any fixed modulus -- proposed as matching
  Kohl's published tame/wild dichotomy for residue-class-wise affine
  mappings: tame iff the power-moduli stay bounded, and Kohl 2007
  proves every surjective, non-injective rcwa mapping wild, the
  Collatz mapping among them. If the divide transports from moduli
  growing under iteration to moduli growing in a boundary's keying
  (untested, the lead's cheap kill), a surviving MS boundary is a
  wild object, and the tameness criteria of Kohl's dissertation and
  the RCWA theory (the 2007 paper gives none) are candidate tools for
  the regime the fixed-modulus kills leave open. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:34:59Z
---

# research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy

[[research/models_computation/threshold_boundary_resolved_l141/leads/_index|..]]

***

**Status: open.** On 2026-10-07 the desc and the correspondence
paragraph were restated as a proposed match, conditional on the
object-class transport the upgrade condition tests.

The host claim's necessity statement fences where every surviving MS
boundary lives: (GM) -- phi not eventually per-residue polynomial
for ANY fixed modulus -- and its (c-infinite) fence records the
exact obstruction as BLOCKED, deliberately not a theorem. Published
mathematics has formalized a bounded-vs-growing-modulus
divide for an analogous object class, whose moduli grow under
iteration rather than in a boundary's keying. This entry records the
proposed correspondence and the toolbox it would open.

**The published dichotomy.** A residue-class-wise affine (rcwa)
mapping of Z is affine on each residue class of some fixed modulus;
its powers are again rcwa (presupposed by the paper's Definition 1.3,
not proved there), and the mapping is called tame when the moduli of
its powers form a bounded set, wild when they do not. S. Kohl,
"Wildness of iteration of certain residue-class-wise affine mappings",
Advances in Applied Mathematics 39 (2007), no. 3, 322-328,
doi:10.1016/j.aam.2006.08.003, proves wildness -- unbounded
power-moduli -- for every surjective, non-injective rcwa mapping
(Theorem 2.9), the Collatz mapping among them; the paper itself
supplies no tameness criterion and points to Kohl's 2005 dissertation
(page 324; not held) for further tame/wild criteria, which with the
surrounding RCWA theory is where tameness criteria and a structure
theory of tame rcwa mappings and groups are to be sought. Tier-0
context throughout: the dichotomy and the wildness theorems are read from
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
fixed-modulus affine family does either]]. Read in rcwa language,
the retired side corresponds to the tame side and a surviving MS
certificate boundary in the (GM) regime to a wild object, provided
the divide transports across the object-class difference the upgrade
condition tests; if it does, the tameness criteria of Kohl's
dissertation and the structure theory of tame rcwa mappings are
candidate tools for the regime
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
the held copy -- done on the card at claims-checked grade; then test
whether tameness criteria decide any of L140's undecided boundary
shapes -- uncapped v_2 keys, unbounded secondaries. The cheap kill
is a mismatch of object classes: an rcwa mapping is a self-map of Z
whose modulus grows in the ITERATE, while an MS boundary is a trajectory function phi whose modulus
grows in the KEYING -- if the divide does not transport across that
difference, the lead dies at the definitions and this entry says
so.

**Release intake note (2026-10-06).** Two items from the OpenAI Math
release of 2026-10-06, both unrefereed, neither changing this lead's
standing. First, Hilbert's tenth problem over Q (the release manuscript
`preprints/Hilberts-tenth-problem-over-the-rational-numbers-September-24-2026`
at <https://github.com/openai/math>, read in the release's source, not
held in the library, nothing verified) claims that no algorithm decides
whether an integer polynomial has a rational zero, with Turing degree 0'
by a Turing reduction from the integer problem and no many-one
completeness or existential definition of Z in Q; it supplies no new
undecidable source problem for rcwa questions, and in particular does
not unlock Kourovka 21.74 (Kohl's question whether it is decidable that
a given element of CT(Z) permutes a nontrivial partition of Z into
residue classes, has only finite cycles, or has no finite cycle), whose
natural encodings are register machines, not polynomial equations.
Second, a caution on what the tame/wild divide decides. Kohl's
computed table in
[[../library/kohl_2011_cycle_structure_products_two_class_transpositions/_index|his
preprint on the cycle structure of products of two class transpositions
(held; claims checked, the computation not reproduced)]] has products of
two class transpositions of infinite order with only finite cycles (its
(1,3,3,4) row), beside products with no finite cycle at all (its (0,3,3,1)
row); the ct_cycle_finiteness_fence lead's window checks agree with both
rows but cannot prove that every cycle of such a product is finite; and an
element of infinite order with only finite cycles is wild, since a tame
bijection permutes a finite partition of Z into residue classes on
which a power of it acts affinely, hence as a translation or a
reflection, and a nonzero translation has an infinite cycle. On Kohl's
computed row, tameness therefore does not decide
cycle-finiteness; that question is 21.74(b), and the fence proposed for
it lives on
[[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the class-transposition cycle-finiteness fence lead]],
not here. The wildness remark is a corpus-side deduction from Kohl's
characterization of tameness, which the held
[[../library/kohl_2007_wildness_residue_class_wise_affine/_index|Kohl (2007) card]]
does not pin; it is tier-0 context like the rest of this page.
