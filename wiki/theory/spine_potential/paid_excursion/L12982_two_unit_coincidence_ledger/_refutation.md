---
name: theory/spine_potential/paid_excursion/L12982_two_unit_coincidence_ledger/_refutation
title: "L12982: The two-unit coincidence ledger fails"
desc: "Author argument for the stated scope of L12982."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12982: The two-unit coincidence ledger fails

***

For m=16174671664230374377, the actual bit length is 64 and the forced
window admits 88 transitions. Exact cylinder intersections give 18 free
transitions before time 64 and 21 coincidences from 64 through 87.
Thus 21>18+2. The retained native replay checks the same integer at every
step and updates both initial endpoints; it does not choose new residues.

This witness has m=1 modulo 4, so its first two branches are odd and even,
and lambda_2=3/4. It refutes the stated finite ledger over all positive
originals, not a ledger restricted to coefficient-live prefixes or to
infinite survivors. A constant larger than two, a source-dependent
constant and a logarithmic correction all remain open. A statistical
prediction about extreme deficits proves none of these assertions false.
