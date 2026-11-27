---
name: theory/models_computation/L5222_least_heavy_size_gate/_refutation
title: "L5222: refutation"
desc: "The fixed least-heavy size gate fails."
tags: []
sources: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:11:46Z
---

# L5222: refutation

***

Take $s=71$. The literal cycle through $3985$ is

    (3985,6013,9055,13618,6809,10249,15409,23149,34759,
     52174,26087,39166,19583,29410,14705,22093,33175,
     49798,24899,37384,18692,9346,4673,7045,10603,15940,7970).

Each even entry halves to the next; each odd entry maps to
$(3n+71)/2$, including the closing transition. The $27$ entries are
distinct, $17$ are odd, and the excess is $7$. Its minimum is
$3985>25\cdot71$ and maximum is $52174$.

The complete bounded positive integer graph on $1,\ldots,52174$
has precisely this cycle and the following three:

    (71,142),
    (29,79,154,77,151,262,131,232,116,58),
    (31,82,41,97,181,307,496,248,124,62).

All three smaller cycles have zero excess. Therefore the proposed
smaller positive-excess output does not exist.

The executable proof of the finite exclusion is
`size_gate_controls.cycles(71,52174)`, called by the research owner's
common evidence entry point. It follows the unique successor from
every unvisited positive state through $52174$. A walk ends on its
first exit, previously completed state, or repeated state in that
walk. Only the last case emits a cycle, rotated to its minimum.
Marking all visited states is sound because each state has a unique
successor. Every cycle wholly within the bound has a vertex visited
by this exhaustive loop, so none can be omitted. A cycle with strictly
smaller maximum is necessarily wholly within this bound.

The same evidence reconstructs the source word numerator and verifies

$$D=2^{27}-3^{17}=5077565,\qquad N=284987275,\qquad
  \gcd(D,N)=71515.$$

The primitive unit conductor is $D/\gcd(D,N)=71$. Normalizing the
cycle therefore gives a rational unit cycle, not a positive integer
unit countercycle. This refutation is exactly of the offset-uniform
size gate. It leaves a unit-only selection theorem open.

The stronger calibration
[[theory/models_computation/L5218_isolated_offset_basin/_index|at offset 2617]]
has only the scaled terminal cycle below its maximum and an isolated
bounded inverse basin, but minimum below $7s$. The proposed gate with
both that stronger uniqueness premise and minimum at least $7s$ is
unproved and unrefuted here. Neither this witness nor a finite search
settles that different assertion.
