---
name: theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport
desc: "Maximal incoming coefficients give an exact nonlinear endpoint transport and a paid comparison with the original-source Laplace sum."
tags: []
sources: []
id: L7781
statement: |
  For the positive shortcut Collatz map T, n>=0 and x>=1, let
  h_n(x)=max{o_n(m):m>=1,T^n(m)=x}, U_n(x)=3^{h_n(x)}/2^n,
  and eta_n(x)=x/U_n(x).
  Then h_0=0, h_{n+1}(x)=max(h_n(2x),1+h_n((2x-1)/3))
  when x=2 mod 3, and h_{n+1}(x)=h_n(2x) otherwise.
  The function h_n is periodic modulo 3^n.
  For every s,z>0, the finite sums
  C_n(z)=sum_{x>=1}U_n(x)^s exp(-z eta_n(x)) and
  E_n(z)=sum_{m>=1}(3^{o_n(m)}/2^n)^s
  exp(-z T^n(m)/(3^{o_n(m)}/2^n))
  satisfy C_n(z)<=E_n(z)<=(exp(z/2)-1)^{-1}C_n(z/2).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_proof|_proof]]: Maximal incoming coefficients give an exact nonlinear endpoint transport and a paid comparison with the original-source Laplace sum.

***

The [proof](_proof.md) preserves the literal positive preimages and pays the
discarded fibre multiplicity with the original source price. This gives an
exact max operation at collisions. It does not prove a time contraction.

Author-recorded, tier 0; no independent review is asserted.
The [[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|research argument]]
derives the signed collision identity, the failed time contractions and the
remaining packing and bit bounds.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
compares coalesced finite cohorts with their original trajectories through
horizon 120, including the fixed interval $(16,32]$, the named long prefixes
and the control maps. The universal comparison is established by the written
proof, not inferred from that finite check.

## Roadmap

The stated transport and comparison are closed. A bound at one fixed
Laplace scale remains unproved.
