---
name: theory/g0_cycles/L12666_native_unit_gcd_dissociation
desc: "A native binary source with gcd(rho,D)=1 has additively dissociated normalized quotients."
tags: []
sources: []
id: L12666
statement: |
  For a positive native binary word containing an exponent one, put
  D=2^A-3^K>0, G=gcd(rho,D), and c=D/G. Let s_j=t_(j-1)+1 and u_j
  be its paid one-cut quotients. If G=1 then no nonzero vector epsilon
  in {-1,0,1}^q satisfies sum epsilon_j u_j=0. More generally, for
  q>=2, writing M_ii=2^(2s_i-1), M_(i,i-1)=-3^s_(i-1) cyclically,
  any integral epsilon with epsilon dot u=0 has z=M^(-T)epsilon of
  sum zero with every reduced denominator dividing G.
status: proved
tier: 0
depends_on: [L12358]
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12666_native_unit_gcd_dissociation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12666_native_unit_gcd_dissociation/_proof|_proof]]: A native binary source with gcd(rho,D)=1 has additively dissociated normalized quotients. Argument and exact scope.

***

Author-recorded, tier 0. The binary coordinate recurrence is supplied
by [[theory/g0_cycles/L12358_binary_one_cut_quotients/_index|L12358]].
At ordinary forcing G=D, so this theorem does not exclude the balanced
relations required by the ordinary relation theorem.

The [_proof.md](_proof.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The stated native theorem is complete. Paying the integer dual at
G=D remains open; the [[research/g0_cycles/normalized_quotient_coupling/transport|transport account]]
gives a source with a relation and denominator exactly G>1.
