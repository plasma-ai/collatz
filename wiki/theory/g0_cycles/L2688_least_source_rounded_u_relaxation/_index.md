---
name: theory/g0_cycles/L2688_least_source_rounded_u_relaxation
desc: "A globally least forcing-14753 cycle satisfies the ordinary-S and rounded crossing-size relaxations but has an empty half cell."
tags: []
sources: []
id: L2688
statement: |
  For every positive forcing f coprime to six, let X be a positive
  ordinary cycle of least primitive odd period among all non-fixed cycles
  at that forcing, with totals (2t,2a), 3^t<2^a<4^t and nonconstant H.
  Use the unit-normalized source x=X/f and the h, H, alpha, S, U, c and
  N(q) definitions of the paired-height construction. Suppose every S_i
  is integral, min x_i>1, min abs(U_i)>1, and abs(U_i)>=2 when H_i=0.
  At every U sign crossing suppose H_i>=3 and abs(U_i)<=b(H_i), where
  b(H) is the largest odd integer at most floor((2^H-2)/3).
  Then there is a periodic q with 0<=q_i<=H_i,
  alpha_i+q_(i+1)-q_i>=1 and D dividing f*N(q), D=2^a-3^t.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2688_least_source_rounded_u_relaxation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2688_least_source_rounded_u_relaxation/_refutation|_refutation]]: A globally least forcing-14753 cycle satisfies the ordinary-S and rounded crossing-size relaxations but has an empty half cell.

***

The [refutation](_refutation.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** The full unit-U condition is absent. The counterexample retains leastness, ordinary unit S and the stated size consequences.

From the repository root run the shared exact checks:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage and
separates general mathematical arguments from finite witness verification.

## Roadmap

The scoped refutation is complete. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/leastness_controls|The conductor comparison]] explains why integer U must be retained, and why this failure is not a prohibition on joint unit constructions.
