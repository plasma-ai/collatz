---
name: theory/g0_cycles/L11798_cyclic_mixing_root_admission
desc: "L11798: Cyclic mixing and admission through the primitive target determinant."
id: "L11798"
statement: "Let X_i (indices modulo n) be a rational cyclic source with affine arcs F_i(x)=u_i x+b_i and nonzero u_i, and let rational weights r_i sum to one. At time t define p_t=(sum_i r_i^(t)/u_(i+t))^(-1), r_i^(t+1)=p_t r_i^(t)/u_(i+t), and h_t=sum_i r_i^(t+1)b_(i+t), whenever every normalization denominator is nonzero. The maps x -> p_t x+h_t transport the weighted means, the weights return after n steps, and the composite fixes sum_i r_i X_i with slope product_i u_i. If the source values are ordinary integers, M clears the initial weights, and the target composite is a literal positive unit word f=h^j with j>=2, positive determinant, and gcd(M,2^sum(h)-3^len(h))=1, its fixed point and entire closed orbit are ordinary integers. Its least odd period divides len(h). When its total counts equal those of a nontrivial source whose exponent sum is less than twice its odd length, the target cannot be the trivial cycle."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L11798_cyclic_mixing_root_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11798_cyclic_mixing_root_admission/_proof|_proof]]: Cyclic mixing and admission through the primitive target determinant.

***

The [proof](_proof.md) gives the exact argument and its limits.
The [[theory/g0_cycles/_index|cycle chapter]] places this conditional method
within the positive-cycle problem. The
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/_index|cyclic shared-value transport sketch]]
explains the remaining global supplier and the roles of the controls.

**Standing.** Author-recorded, tier0. No independent review is claimed.

## How to verify

Read the argument and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/evidence/_index|complete exact replay]]
from the repository root. The computation checks its stated finite domains;
it does not prove an infinite supplier or L526.

## Roadmap

The stated result is complete at author standing. Admission and compatible
closure for every remaining actual integer source remain open.
