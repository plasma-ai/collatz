---
name: research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case
desc: |
  Open door: the affine half of the coarsening question. L152 kills
  every pure-lattice key; whether every FIXED finite refinement by
  affine cuts (additive 2^j terms) also leaves stragglers at every
  depth is the standing conjecture, and the obstruction to reusing
  L152's construction is that the pivot thresholds ARE affine cuts.
tags: []
sources: []
status: open
created: 2026-07-23T21:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case

[[research/g2_divergence/c1/straggler_nonemptiness_l152/doors/_index|..]]

***

**Target.** L152 proves the pure-lattice case of the coarsening
failure: buckets of 3-power phase cuts never determine one
generation. The companion conjecture: every coarsened key whose
bucket adds a FIXED finite family of affine cuts (conditions
p 2^i u <= 3^b N + c 2^j) still fails to be one-generation
determining. This is the necessity leg of the missing-ingredient
characterization in its full form -- an enrichment axiom expressible
as any fixed finite phase/class refinement leaves the straggler
mechanism intact.

**Why L152's construction does not transfer.** The proof here
consumes exactly one off-lattice pivot threshold: the pivot is
separated from every lattice rational (Lemma A) and from the finitely
many other decision thresholds, and a realization window straddles
it. But the decision thresholds ARE affine cuts -- a fixed affine
refinement may contain the pivot itself, killing the specific
witness pair. An affine-case proof must produce, for every fixed
finite affine family, a pivot cut OUTSIDE the family that still
carries one-generation data: the natural candidates are the
generation-g cuts for g large (the affine filtration strictly grows
-- L163 proves the first step, sigma_1 not two-generation
determining), so the conjecture reduces to a separation statement
between filtration generations: cuts of generation g+1 are not
expressible over any fixed truncation. That growth-versus-truncation
statement is precisely the open g -> g+1 induction recorded on
L163's doors; this door is its consumer on the L152 side.

**Honesty.** Nothing beyond the reduction sketch above is
established. The measured phenomenon (straggler sets persisting under
the refinements actually tried) supports the conjecture without
proving any instance of it.
