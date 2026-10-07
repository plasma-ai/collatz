---
name: research/models_computation/all_degrees_annotation_kill_l109/doors/signature_enrichment
desc: |
  Dormant door: extend the kill to families whose signature also
  reads s_p mod M, or whose forms read richer inputs (bit
  positions, q itself, 2-adic digit functionals, s_p as an input).
  The s_p-mod-M variant plausibly falls to the same grid (s mod M
  looks D-periodic along it, so a co-cell refinement should survive),
  but no proof is on record; richer inputs are genuinely outside
  the killed class — the identity (*) is itself such a form.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:45:00Z
updated: 2026-10-07T21:08:28Z
---

# research/models_computation/all_degrees_annotation_kill_l109/doors/signature_enrichment

[[research/models_computation/all_degrees_annotation_kill_l109/doors/_index|..]]

***

Two distinct enlargements of the killed class, kept apart because
they behave differently.

**s_p mod M in the signature.** The statement's signatures read
(j, a_p, val(p)) mod M only. Admitting s_p mod M as a fourth key
coordinate is NOT claimed. Along the certificate grid s = 2^{q-1}
U(g) is plausibly D-periodic mod M (by (*), m s is a fixed
combination of 2^{j-1} and 2^{q-1} on the stratum, and those
exponentials are periodic mod M along the grid; dividing by m is the
step that needs care when m and M share a factor), so the grid would
refine to co-cells of the enriched signature and the argument should
go through — but the constancy claim needs a proof, and none is
offered. Whoever opens this door proves the D-periodicity of
s mod M along the grid and re-runs Steps 1-5 on the refined cell.

**Richer inputs.** Forms reading bit positions, the position q
itself, 2-adic digit functionals, or s_p as an INPUT variable are
outside the killed class for a structural reason: the
two-exponential identity (*) writes s exactly as a rational-linear
form in 2^{q-1} and 2^{j-1}, so a language that can read those
scales separately represents s trivially. The kill is a statement
about the poverty of (j, a_p, val(p)) under a fixed-modulus key,
and single-parameter subfamilies (the fixed-q column, affine in
val) remain exactly representable — the phenomenon is
two-parameter. Extensions here change the class boundary, not the
proof; they need a fresh statement before any work is meaningful.
