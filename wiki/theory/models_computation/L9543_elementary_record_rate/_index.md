---
name: theory/models_computation/L9543_elementary_record_rate
desc: "The elementary maximal-growth bound excludes the boundary eventual FAST cutoff but gives only the same threshold through kernel decay."
tags: []
sources: []
id: L9543
statement: |
  Put alpha=log2(3)-1. No unbounded positive shortcut 3x+1 orbit has
  tau_i<=C*log2(R_i) eventually at its strict records when 0<C<=1/alpha.
  For 0<beta<1 set r_beta=log2(1/beta)/alpha. For every s>r_beta+1,
  the strict-record kernel satisfies
  K_beta,s(y)<=2^r_beta*zeta(s-r_beta)*(y+1)^(-r_beta).
  This kernel exponent has rate ratio log2(1/beta)/r_beta=alpha.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9543_elementary_record_rate

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9543_elementary_record_rate/_proof|_proof]]: Shifted integer growth pays twice the even-step loss and gives an unconditional but nonmatching discounted-kernel estimate.

***

Author-recorded theorem, tier 0. See the [proof](_proof.md).

## Roadmap

The stated elementary bounds are complete at author standing.
The boundary assertion concerns the **eventual time inequality**, not an
exclusion of a limiting record rate equal to $\alpha$. For a larger depth
constant $C>1/\alpha$, the kernel consumer
[[theory/models_computation/L9539_discounted_record_kernel_bridge/_index|L9539]]
needs an improved exponent $t>r_\beta$ and the full strict matching inequality
$\log_2(1/\beta)/t<1/C$. Some polynomial decay alone does not provide it.
The separate open inputs are kept in the
[[research/record_depth_duality/characteristic_hard_factors/coverage_and_fast|coverage and FAST sketch]].
