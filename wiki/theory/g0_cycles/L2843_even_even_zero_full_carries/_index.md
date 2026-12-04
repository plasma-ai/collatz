---
name: theory/g0_cycles/L2843_even_even_zero_full_carries
desc: "The square conductor bounds every rational full candidate and forces every ordinary unit source to have zero full canonical carries."
tags: []
sources: []
id: L2843
statement: |
  Let w be a positive word of length 2t, t>=1, and total 2a,
  with 2^a>3^t. Put Delta=2^(2a)-3^(2t), L=2^(2a+1) and
  x*=d*rho(w)/Delta for positive odd d. Then
  0<x*/L<(d/4)*(3/4)^t, at every cyclic rotation. At d=1,
  if w describes one positive ordinary cycle, every source value
  equals its least positive full itinerary residue modulo L, and
  every cyclic carry (2^w_i*r_(i+1)-3*r_i-1)/L is zero.
  Still at d=1, with D=2^a-3^t,M=2^a+3^t and the integral phase lambda of L2840
  under ordinary sum closure, M divides lambda if and only if
  lambda=0.
status: proved
tier: 0
depends_on: [L2840]
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T17:56:04Z
---

# theory/g0_cycles/L2843_even_even_zero_full_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2843_even_even_zero_full_carries/_proof|_proof]]: The square conductor bounds every rational full candidate and forces every ordinary unit source to have zero full canonical carries.

***

The full ordinary source lies on the zero-carry face. This closes the proposed positive full-carry weight, while leaving that face and the half-target count open.

**Standing.** Complete author-recorded proof, tier 0.
The [argument](_proof.md) gives its exact scope. No independent review or
formal verification is claimed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-residue sketch]] identifies its role and the remaining
ordinary-source gap; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/_index|exact evidence]] checks the
witnesses and declared finite domains, not that open implication.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py
```

## Roadmap

No mathematical obligation remains for the stated bound and zero-carry
conclusion. The linked canonical-residue sketch still needs to resolve the
actual ordinary-source face lambda=0, including the half closing quotient
k_*=0, and to supply a legal periodic half word with D dividing its
numerator. Zero full carries alone supply neither exclusion nor a
nonzero half-target count.
