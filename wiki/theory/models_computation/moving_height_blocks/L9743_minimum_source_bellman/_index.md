---
name: theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman
desc: |
  L9743: Exact minimum-original-source dominance and finite parameter cutoffs for insertion families with a common native tail.
tags: []
sources: []
id: L9743
statement: |
  For the native moving-height map of (d,c) in {(3,1),(3,-1),(5,1)}
   and odd z>1 let mu_j(z) be the least
   odd x>1 with B^j(x)=z and B^i(x)>=x for 1<=i<=j, or infinity if none.
   Put mu_0(z)=z and mu_j(1)=infinity. Then
   mu_(j+1)(z)=min{mu_j(y): y>1 odd, B(y)=z, mu_j(y)<=z}.
   The minimum may be restricted to y<=P_j(z), where P_0(U)=U and
   P_(k+1)(U)=d^bitlength(P_k(U))-2. Native paths meeting at the same
   endpoint and boundary number may retain only their least unpaid original.
   For any fixed insertion family z_m=2^(qm)z+(2^(qm)-1)C_i/d^i and fixed
   following common tail minimum U, an original entering z_m at boundary J
   and remaining unpaid through that following tail must satisfy
   2^(qm)(d^i*z+C_i)<=d^i*P_J(U)+C_i, so only finitely many m can contribute.
status: proved
tier: 0
depends_on: [L9733, L9734, L9742]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_proof|_proof]]: Exact minimum-original-source dominance and finite parameter cutoffs for insertion families with a common native tail.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the integer cap and full carry transport]]; [[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_index|L9734 supplies native insertion families with a shared next boundary]]; [[theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_index|L9742 supplies finite exact source covers for evaluating a profile value]].

The result compresses actual histories at identical boundary states. Uniform endpoint coverage remains missing; no finite abstract transition is accepted merely because it satisfies an interval inequality.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
