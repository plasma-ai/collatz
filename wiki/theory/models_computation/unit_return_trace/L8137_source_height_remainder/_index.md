---
name: theory/models_computation/unit_return_trace/L8137_source_height_remainder
title: "Source-height coefficient remainder"
desc: "For T(n)=oddpart(3n+1) on positive odd integers, s=log_2(3), R=6/3^s, odd B>=1 and integer k>=0, let H_(k,B)(y) sum the weights 6^k/3^A of the complete length-k words starting at positive odd n<=B and ending at a fixed positive odd y. Then 0<=h_k(y)-H_(k,B)(y)<=R^k*y^s*B^(1-s)/(2(s-1)). With u=3076/3075 and rho=R*u^(-s), the normalized remainder bound contracts by a factor less than 7/8 on B_j=256*2^j-1, k_j=128+512j."
id: "L8137"
statement: "For T(n)=oddpart(3n+1) on positive odd integers, s=log_2(3), R=6/3^s, odd B>=1 and integer k>=0, let H_(k,B)(y) sum the weights 6^k/3^A of the complete length-k words starting at positive odd n<=B and ending at a fixed positive odd y. Then 0<=h_k(y)-H_(k,B)(y)<=R^k*y^s*B^(1-s)/(2(s-1)). With u=3076/3075 and rho=R*u^(-s), the normalized remainder bound contracts by a factor less than 7/8 on B_j=256*2^j-1, k_j=128+512j."
status: "proved"
depends_on: ["L8129"]
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Source-height coefficient remainder

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8137_source_height_remainder/_proof|_proof]]: Argument, exact scope, and limitations for the stated claim.

***

For T(n)=oddpart(3n+1) on positive odd integers, s=log_2(3), R=6/3^s, odd B>=1 and integer k>=0, let H_(k,B)(y) sum the weights 6^k/3^A of the complete length-k words starting at positive odd n<=B and ending at a fixed positive odd y. Then 0<=h_k(y)-H_(k,B)(y)<=R^k*y^s*B^(1-s)/(2(s-1)). With u=3076/3075 and rho=R*u^(-s), the normalized remainder bound contracts by a factor less than 7/8 on B_j=256*2^j-1, k_j=128+512j.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129 supplies the independent density and its literal integer-word interpretation]]. The cutoff is on the original source, and the whole path may exceed B. [[theory/models_computation/unit_return_trace/L8144_ladder_source_decay/_index|The finite-source term on the ladder remains open]].

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_proof.md](_proof.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
