---
name: research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/decide_the_affine_refinement_case
desc: |
  Door on L151: the affine-refinement case of MI-b's necessity --
  does adding a node-independent finite family of affine cuts at a
  fixed depth still fail one-generation determination (as
  pure-lattice data provably does, L152), or can such a refinement
  close it? Open both sides.
tags: []
sources: []
status: open
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T20:47:54Z
---

# research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/decide_the_affine_refinement_case

[[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/_index|..]]

***

**Target.** MI-b's necessity beyond the pure-lattice case: decide
whether a refinement whose extra data consists of a FINITE family of
affine cuts (in the L133 sense), fixed independently of the node, at
some fixed depth b can achieve one-generation determination -- or
whether the straggler obstruction persists, as it provably does for
pure-lattice data at every depth
([[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]).

**What is known.** The proved side stops at the lattice: L152 gives
per-depth straggler nonemptiness for every fixed depth b, so extra
input MUST carry data beyond any fixed lattice resolution -- that
much of MI-b is forced. The natural strengthening -- "extra axioms
cannot be level data at any bounded depth; they must carry affine
offset data at unbounded depth" -- is supported by L152 together
with the chain identity
([[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]]; the
offsets are the value-transport channel), and nothing
contradicts it. Affine cuts whose number grows with the node do
decide one generation:
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133(b)'s
affine state sigma_1, three affine bits per window slot at depth
b <= 2, is one-generation determining for every node]], and its cut
count grows with the window length T. The open case is therefore a
family of affine cuts whose number is bounded independently of the
node -- the fixed finite family the positive route below names. No
theorem decides that case in either direction.

**How to push.** Positive route: extend L152's construction so the
straggler pairs also agree on any fixed finite family of affine
cuts (the cuts are countably many hyperplane conditions against the
2-3 lattice; a pigeonhole at depth should survive finitely many of
them). Negative route: exhibit a finite affine family at some depth
that separates every straggler pair -- which would refute this
door's expected direction and relocate MI-b's floor. Either result
sharpens Hypothesis MI's (MI-b) from "proposal" toward "forced
form".

**Status.** Open both sides; no attack beyond the rescope proposal
is recorded. The target's node-independent reading was made explicit
on 2026-10-07, since L133(b) already settles the reading that lets the
number of cuts grow with the node.
