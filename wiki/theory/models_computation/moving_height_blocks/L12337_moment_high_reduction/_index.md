---
name: theory/models_computation/moving_height_blocks/L12337_moment_high_reduction
desc: |
  L12337: An explicit native signed p-moment input implies its moment bound, which implies HIGH for h at least 4200.
tags: []
sources: []
id: L12337
statement: |
  Use the unchanged A_h,F,Qhat,Lhat of the source-norm construction.
  Let p=33/32,s=33/64,q=3^s,v=2^s,lambda_p=(1+q)/(2v),
  a_p=q/(2v-1),b_p=2q^2/(v*(1+q)),c_p=1/(2*(1-2^(-1-s))).
  For the actual second proper bits define M_(p,r), its initial sum I_p
  and positive whole-population signed increment sum P_p as in the proof.
  For every h>=1, I_p<=a_p*b_p*W_0*lambda_p^(2h) and
  sum_Ah F^p<=c_p^-1*(I_p+P_p). Thus P_p<=W_0*lambda_p^(2h)/2
  implies MG_p:sum_Ah F^p<=(13/5)*W_0*lambda_p^(2h).
  For every h>=4200, MG_p implies Qhat<(6/5)*W_0*(29/30)^(2h),
  hence HIGH. Neither MG_p nor the asserted allowance for P_p is assumed
  true unconditionally.
status: proved
tier: 0
depends_on: [L11479, L12161]
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:19:35Z
---

# theory/models_computation/moving_height_blocks/L12337_moment_high_reduction

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_proof|_proof]]: Exact author argument with its native scope and remaining limitations.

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

**Proof.** [The complete moment reduction](_proof.md) retains both
first-word families, the exact original count and the original conditional
reference. [[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479 supplies the native core and proper reveal convention]].
The stronger count guard permits the binomial-tail argument of
[[theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_index|L12161]];
no equality between A_h and actual first survivors is claimed.

## Roadmap

The conditional implication is proved at author standing. Its native
signed allowance and moment hypothesis remain open, as does HIGH for
71<=h<4200 by this route. The
[[research/moving_height_block_potential/source_carry_phase/carry_moments|full-carry repair]]
retains a second explicit signed transport obligation. No implication
between this p-moment allowance and original OH is asserted.
