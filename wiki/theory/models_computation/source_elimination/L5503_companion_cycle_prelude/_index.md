---
name: theory/models_computation/source_elimination/L5503_companion_cycle_prelude
desc: "A companion's variable-length negative-cycle prefix supplies an eligible uniform family outside the constant-minus-one palette."
tags: []
sources: []
id: L5503
statement: "Put K=805175+1572864*j, X=(3^32*K+117065)/2^19, n=2^36*K-5, R=n+1 and W=(OOE)^12 EOEO O^6 EOEOEOEEO, with j>=0. Let r>=24 and H=3r. Suppose positive odd v satisfies 3^8*X=2^(H+9)*v+885 and Z=3^(2r+2)*v=71 modulo128. Set u=2^H*v-1 and m=u-4. Then v3(v)=1, rho(n)=R, rho(m)=m+1<R, and source word W EOEO OOO EO (OEO)^r E^6 and companion word (OOE)^r EOEEEO are native and meet at (Z-7)/64, at original clocks70+H and H+6. Every source rank through the merger is at leastR. Every r>=24 has infinitely many positive original lifts. The unweighted signed occupation h has boundary delta_n-delta_m and norm at most76+2H. Weighting h by the unchanged original atom a_n=4/R^2 gives cost at most(76+2H)*a_n."
status: proved
tier: 0
depends_on: [L5501]
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:37:40Z
---

# theory/models_computation/source_elimination/L5503_companion_cycle_prelude

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5503_companion_cycle_prelude/_proof|_proof]]: A native companion prefix cancels the growing ternary scale while preserving the original rank comparison.

[[theory/models_computation/source_elimination/L5503_companion_cycle_prelude/evidence/_index|evidence/]]: Exact original lifts, both native paths, all source ranks, signed boundaries and native control cycles.

***

The [proof](_proof.md) and [evidence](evidence/_index.md) have author
standing only. The original-rank induction H(R) makes this a terminating
guard. No global selector or termination theorem is asserted.

**Dependency role.** [[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_index|L5501 supplies the exact original interface and its finite-prefix rank certificate]].
The new companion is selected against that original threshold.

The [palette construction](../../../../research/models_computation/recursive_source_guards/_uniform_palettes.md)
explains why a companion with constant -5 can be eligible uniformly in r
once its native prefix is allowed to grow with r. This does not contradict
[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/_index|the obstruction for constant-minus-one affine companions]].

## Roadmap

The stated guard is proved. The complementary exits and their fixed-original
exhaustion remain open in the linked research construction.
