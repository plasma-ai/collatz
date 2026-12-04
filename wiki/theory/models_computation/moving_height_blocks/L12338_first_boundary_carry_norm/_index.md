---
name: theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm
desc: |
  L12338: A two-component original-source carry potential has a uniform paid norm through the first actual block boundary.
tags: []
sources: []
id: L12338
statement: |
  Use A_h and p,s,lambda_p,a_p,b_p,M_(p,0) from L12337. For every
  h>=1 and every actual first h-bit prefix retain 2^A*n=3^T*x+C,
  R=C/3^T,Z=2^A/3^T,alpha=1/32,V(R,Z)=R^alpha+6000*Z^alpha.
  With S_h_prime=[2*3^s/(1+3^s)]*W_0*lambda_p^h, the complete native
  first-word sum of (3^k/2^h)^s*V(R_h,Z_h) is at most 6000*S_h_prime.
  After the actual first raw block and forced second odd bit, let R_star,
  Z_star retain the full carry of that same original. Then
  J_0=sum_(x in A_h) M_(p,0)(x)*V(R_star,Z_star)
  <12001*a_p*b_p*W_0*lambda_p^(2h)<18002*W_0*lambda_p^(2h).
  This is an initial norm and does not assert contraction under subsequent
  native reveals.
status: proved
tier: 0
depends_on: [L12337]
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:19:35Z
---

# theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_proof|_proof]]: Exact author argument with its native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0; no independent review or formal
verification.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/main.py --phase carry_moment
```

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared evidence contract]]
states its exact scope, arithmetic, dependencies and runtime. It computes
fresh native populations and retains all checks under Python optimization.

**Proof.** [The original-source carry argument](_proof.md) uses the
exact tilted law of complete first words and the unchanged core power
guards. [[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337 supplies the moment normalization and native initial weight]].
The first original x is retained through both boundary transfers.

## Roadmap

The stated initial norm is proved at author standing. Native signed
transport is open: the
[[research/moving_height_block_potential/source_carry_phase/carry_moments|carried continuation construction]]
defines P_Y, gives its sufficient global allowance and refutes automatic
local contraction at x=27. That counterexample does not refute the norm
proved here or the global allowance. Later AW and pointwise TAIL remain
separate; neither HIGH nor D16 nor convergence is concluded.
