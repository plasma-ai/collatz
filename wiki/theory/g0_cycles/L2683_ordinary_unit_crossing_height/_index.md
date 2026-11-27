---
name: theory/g0_cycles/L2683_ordinary_unit_crossing_height
desc: "An ordinary primitive unit source must cross its signed half-difference at absolute half-height at least three."
tags: []
sources: []
id: L2683
statement: |
  Let a primitive positive ordinary 3x+1 cycle have exponent word e of
  length 2t and sum 2a. Define h_i=sum_(j=i)^(i+t-1)e_j-a,
  ell_i=max(-h_i,0), r_i=max(h_i,0), H_i=abs(h_i),
  alpha_i=e_i-ell_(i+1)+ell_i and U_i=2^ell_i*x_i-2^r_i*x_(i+t).
  At a sign crossing U_i*U_(i+1)<0, exchange the two halves if needed
  so h_i=H_i>0 and U_i=u>0. Then u is odd, 3u+1<2^H_i,
  H_i>=3, alpha_i=v_2(3u+1)<H_i, and
  h_(i+1)=H_i+e_(i+t)-alpha_i>=2. In particular the height sign
  cannot change at this crossing, and no such primitive cycle has max H<=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2683_ordinary_unit_crossing_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2683_ordinary_unit_crossing_height/_proof|_proof]]: An ordinary primitive unit source must cross its signed half-difference at absolute half-height at least three.

***

The [proof](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** This excludes only the max-H<=2 subclass. It uses no global leastness and does not prove the changing-height half-target implication.

Run the shared exact witness checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage. The mathematical proof, rather than the finite checks, carries any universal conclusion.

## Roadmap

The exclusion is complete at the stated scope. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/joint_returns|The height-three return witnesses]] show why the next case needs global S closure as well as crossing arithmetic.
