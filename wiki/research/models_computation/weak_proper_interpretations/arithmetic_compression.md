---
name: research/models_computation/weak_proper_interpretations/arithmetic_compression
desc: "Ternary-valuation suppression gives exact odd weakness, but every finite dyadic discounted even closure fails."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/arithmetic_compression

***

## The attempted value and its missing parity condition

For 1<lambda<=2 let F(n)=(n+1)*(lambda/3)^v_3(n+1). Writing n+1=3^v u
gives F>=(n+1)^log_3(lambda), so F is uniformly proper. At an odd
shortcut edge, C(n)+1=3(n+1)/2 and F(C(n))=(lambda/2)F(n).
The even edge 8->4 fails: F(8)=lambda^2<5=F(4).

The [[theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/_index|infinite binary rank theorem]] excludes exact realization
of this detector by any finite signed real linear series, even with a
polynomial state readout. It does not exclude other signed readouts or
general nonlinear encodings. Its proof also retains the elementary
detector identities and two exact failed parity closures.

## Repairs and the exact obstruction

The doubling infimum inf_j F(2^j n) is proper and even-weak, with an
attained minimum. It fails 13->20 for every parameter: its values are
lambda^3 and min(lambda^4,7lambda). The finite halving-chain maximum
also preserves properness and even weakness, but fails 5->8, with values
2lambda and 5. Neither closure preserves the proved odd identity.

Discounting the doubling infimum by delta^j can repair those particular
cheap terms. Adding both signs can repair the next plus-only witness.
Nevertheless [[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_index|the finite dyadic envelope theorem]] excludes
all geometric discounts 0<delta<=1 and every finite nonempty collection
of signed-power-of-two offsets. At delta<=1/2, properness fails. Above
1/2, a source root with odd part 5 or 11 makes an actual edge to a power
of two increase the value; a uniform tail estimate covers the complete
infinite target infimum.

For lambda=3/2 and delta=2/3, the edge 349525->524288 has source upper
bound 103563/4. The exact target infimum is 233017 for offsets {-1,1},
or 262143/4 for {-4,-2,-1,1,2,4}. Certified cutoffs are 16 and 11.
These are infinite-infimum comparisons, not truncated numerical minima.

## Scope and post-mortem

The failure is the missing arithmetic root, not a poorly selected finite
parameter. Adjusting lambda or the geometric discount, adding both signs,
or adding any finite list of dyadic translates is covered by the proof.
Arbitrary integer translates, infinite coupled families and different
nonlinear readouts are outside that theorem; no successful value is
asserted for them. Alternating formal parity closures has no established
finite stabilization or properness bound, so naming its fixed point is
not a construction.

The [[research/models_computation/weak_proper_interpretations/counter_construction|sparse counter construction]] is a
different format, excluded by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]]. All arithmetic identities above use
ordinary positive integers and the exact 3n+1 shift. They do not forbid
bounded 3x-1 cycles or imply divergence from finite 5x+1 growth.
