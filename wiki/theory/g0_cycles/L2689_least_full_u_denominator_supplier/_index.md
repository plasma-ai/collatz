---
name: theory/g0_cycles/L2689_least_full_u_denominator_supplier
desc: "A globally least forcing-191 cycle has entire integer unit U and an empty half cell; its normalized minimum is below one."
tags: []
sources: []
id: L2689
statement: |
  For every positive forcing f coprime to six, let X be a positive
  ordinary cycle of least primitive odd period among all non-fixed cycles
  at that forcing. Suppose its totals are (2t,2a), 3^t<2^a<4^t,
  its absolute half-height H is nonconstant, and every unoriented paired
  half-difference U_i of the unit-normalized source x=X/f is integral.
  Then there is a periodic q with 0<=q_i<=H_i,
  alpha_i+q_(i+1)-q_i>=1 and D dividing f*N(q), D=2^a-3^t.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2689_least_full_u_denominator_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2689_least_full_u_denominator_supplier/_refutation|_refutation]]: A globally least forcing-191 cycle has entire integer unit U and an empty half cell; its normalized minimum is below one.

***

The [refutation](_refutation.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** This changed-forcing counterexample has normalized minimum below one. It does not refute the ordinary-unit implication or its size-retaining denominator relaxation.

From the repository root run the shared exact checks:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage and
separates general mathematical arguments from finite witness verification.

## Roadmap

The scoped refutation is complete. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/leastness_controls|The remaining joint leastness-and-size question]] records the restriction not decided by this example or by the nonleast L2113 examples.
