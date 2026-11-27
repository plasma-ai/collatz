---
name: theory/g1_tower/L3356_short_contact_primitive_witness
desc: "A complete integer auxiliary at degree 181 and contact 289 excludes one formal bank after full odd-content division, without asserting an H1 integer realizer."
tags: []
sources: []
id: L3356
statement: |
  The retained positive full-source prefix and integer polynomial P
  in evidence/assets/short_contact_n181.json have n=181, N=289,
  Y=2^89, and M=N+J_(N-n-1)=353. There are 182 stored coefficients,
  supported on 123 permitted reversed odd ordinals. With C=[Pf]_(<=n),
  Pf-C=O(q^N). Let (A,B)=3^n(P(2/3),C(2/3)), and let D be the
  complete odd part of gcd(A,B). It has 6365 bits. For (u,v)=(A,B)/D,
  3 divides u, 3 does not divide v, and
  0<|Yu+v|<=D_P(Y+S_n)<2^338<2^353,
  where D_P=sum_(l=0..n)|P_l|2^l3^(n-l)/D and
  S_n=sum_(m=0..n)f_m(2/3)^m.
  The normalized value has 338 bits. The specified bank does not obey
  the parity prefix's source congruence modulo 2^353. Thus the strict
  paid margin excludes this bank for this prefix, not an actual H1 orbit.
  Distinct-depth anchor columns have no rational kernel once all their
  first deposits lie inside the contact window. This obstruction need
  not persist on larger support with shorter contact.
status: proved
tier: 0
depends_on: [L3353]
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3356_short_contact_primitive_witness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3356_short_contact_primitive_witness/_proof|_proof]]: Exact first-deposit rank, saturation at two, and the replayable primitive finite witness.

[[theory/g1_tower/L3356_short_contact_primitive_witness/evidence/_index|evidence/]]: Full integer replay, exact restricted quotients and finite modular support-rank checks with actual controls.

***

Author-recorded, tier 0. No independent verification or whole-pillar proof is asserted.

The [proof and construction](_proof.md) explain complete saturation at two, the exact finite certificate, and the support obstruction.
The [evidence](evidence/_index.md) retains every integer coefficient and recomputes the full endpoint gcd.

## Roadmap

[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Rectangular precision makes a strict primitive margin an integer-bank exclusion]].
[[theory/g1_tower/L3354_critical_density_h1_sources/_index|The critical family supplies the formal source, without supplying a congruent integer bank]].
No fixed-tape exclusion is a cofinal supplier for arbitrary H1.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|The current-row sketch identifies the cofinal arithmetic estimate still needed for L527]].
