---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/evidence
desc: |
  Exact finite absorption shadows, literal progression collisions, six
  infinite-tail residue formulas, source-spine injection and differing
  inverse weight laws. The universal support and terminal arguments have
  separate proofs; these controls assert no divergent test orbit.
tags: []
sources: []
created: 2026-10-21T19:19:44Z
updated: 2026-10-21T19:19:44Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/evidence/main.py`.
The same command with `python -O` has the same coverage. Both use
stdlib exact integers and fractions with `tools.Checker`, write no files,
and normally finish within a few seconds. The optional `--quick` flag
does not reduce this small finite scope.

The driver computes the complete first-absorption masses at floor 111
from every smaller positive odd start until its next return below the
floor, failing on a repeat or exhausted control limit. It verifies the
full Bellman equation of this finite support, the path from 319 to 103,
the five zero half-neighbors and the empty boundaries at floors 3 and 7.
These controls are convergent and do not satisfy the target's divergence
hypothesis.

The progression construction is checked on every odd residue of every
even modulus from 2 through 24, at parameters 0, 1 and 2: 234 literal
pairs, with distinct targets within each progression. The six unit
residues modulo nine test the complete geometric exponent-tail formulas
used in the unbounded-barrier proof, including the exact rational factor
strictly above one. Other checks retain the source-spine injection,
the failure of clipping, and both weight laws on the same actual paths.

The finite driver does not certify source positivity, a general stopping
time, absence of divergent orbits, or an independent verification tier.
The infinite support, comparison, Green and terminal conclusions rest on
the linked mathematical proofs, not extrapolation from this grid.
