---
name: research/models_computation/affine_measure_unsat_l43/doors/non_affine_certificates
desc: |
  Dormant door: certificate classes outside the affine world. The
  parity weld closes every finite-modulus affine refinement (the
  full ladder is L51's theorem), and affine-expressible invariants
  of the c-phase are changes of coordinates that inherit the plain
  kill — so a surviving class must carry genuinely non-affine
  structure: growth terms, matrix products with rotation blocks,
  or lexicographic orders. No candidate is formulated to
  decision-ready shape.
tags: []
sources: []
status: dormant
created: 2026-07-23T18:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/affine_measure_unsat_l43/doors/non_affine_certificates

[[research/models_computation/affine_measure_unsat_l43/doors/_index|..]]

***

**Dormant** (open direction; nothing here contradicts the
claim — this is where a certificate search must move next).

**What the kill leaves open.** The claim decides the affine world
with finite-modulus residue keying, and
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
closes the whole mod-M ladder above it. Two escape routes survive
the weld argument and are honestly open. (a) Keying on a quantity
INVARIANT along the c-phase — e.g. i + 3 (remaining j) — defuses the
parity alternation, but any affine-expressible such quantity is a
change of coordinates, and the plain-affine kill applies verbatim in
the new coordinates; only a non-affine invariant helps. (b) Leaving
the affine value world altogether: growth terms (exponential or
polynomial in i), matrix-product measures with rotation blocks,
lexicographic orders on tuples of affine pieces. The
trajectory-forcing constraints of
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]] still
apply to anything monotone or eventually periodic on encodings, so a
viable candidate must be non-monotone, non-periodic, AND non-affine
— a narrow, unpopulated corner.

**A weaker-margin variant sits behind this door too.** The margin-1
normal form is exactly where measures with non-uniform decrease
(into a general well-founded order) leave the decided class. The
weld chain uses strictness along T6, so whether WEAK decrease rows
(margin 0 in-segment, strict drop only at segment boundaries)
unweld the banks for non-affine value shapes is an open question —
relevant to segment-boundary certificate families, where in-segment
constraints relax and the harness cone systems change shape.
Candidate shapes named there: lexicographic pairs affine in the
value with 2-adic side data, piecewise-affine forms with growing
modulus, and threshold-consuming forms; none is formulated to
decision-ready shape on this page.

**What would open it.** A concrete class definition closed under
the canonicity normalization of this page (or an explicit account
of why it needs none), an exact encoding of its decrease conditions
over the table of
[[theory/models_computation/L18_regular_over_approximation/_index|L18]],
and the D' gate run alongside — a class that returns SAT on the
3n-1 rig is refuted before it starts, per
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]].
