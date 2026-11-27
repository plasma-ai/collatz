---
name: theory/models_computation/source_elimination/L5504_negative_prelude_suppliers
desc: "A rational shadow guard supplies an eligible original companion with a native path to a long odd run; the guard exit remains open."
tags: []
sources: []
id: L5504
statement: "Retain the L5501 original family at source clock64, with H=3r, r>=24, positive odd v', u+1=3*2^H*v', source27*2^H*v'-7, and R=(3*2^(H+64)*v'-C)/3^40, C=2^64+51079351815574102148. Fix an odd 2-adic rational beta=p/(D*3^q0) in lowest terms, with D positive and prime to6. Put q=max(1,q0), k=ceil(log2 D), let j be D*beta modulo2^k in [0,2^k), and w(v')=(D*v'-j)/2^k. There are c in {1,2}, e>=q+2 and integer B>=1, depending only on beta,H and the original ternary class, such that the following holds for every compatible original with v'>beta, L=v2(v'-beta)>=k and M=H+L-k>=q+e+1. The positive odd label m=c*2^H*w(v')-B has rho(m)=m+1<R; its native O^q E^e endpoint Y is positive odd and has rho(Y)<rho(m)/2. If sigma_t is the rational native orbit of 27*2^H*beta-7, and E_sigma(t) counts its first t even letters, then for q+e<=t<=M with sigma_t<=-1 and E_sigma(t)>=e+4 one has T^(64+t)(n)<=T^t(m). These are finite guarded comparisons, not extinction of all original sources."
status: proved
tier: 0
depends_on: [L5501]
created: 2026-10-27T18:35:00Z
updated: 2026-10-27T18:48:45Z
---

# theory/models_computation/source_elimination/L5504_negative_prelude_suppliers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/_proof|_proof]]: Explicit denominator clearing, a native negative preimage, rank contraction and a finite protected comparison interval.

[[theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/evidence/_index|evidence/]]: Exact constructed original companions, two protected shadow families, failed comparison witnesses, flux and native controls.

***

The [proof](_proof.md) and [exact evidence](evidence/_index.md) have
author standing. The construction clears the odd denominator of a specified
rational shadow, pays for that operation with an explicit binary guard,
and selects an original positive companion below the unchanged threshold.
The companion's initial native word decreases its own rank. The source
comparison is proved only through the stated precision M.

**Dependency role.** [[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_index|L5501 supplies the original equation and clock64 interface]].
The argument derives the elementary modular lifting it uses; no external
theorem or assumption about arbitrary rational orbits is a premise.

The [research application](../../../../research/models_computation/recursive_source_guards/_negative_preludes.md)
gives two efficient finite-word instances, the complete first exit of one,
and counterexamples to the preceding fixed-companion comparison rules.

## Roadmap

The guarded supplier and its comparisons are proved. A rule across changing
centers, their shallow guards and their exits remains open. Repeatedly
choosing new companions below R does not by itself advance a normalized
clock or decrease their ranks across switches.
