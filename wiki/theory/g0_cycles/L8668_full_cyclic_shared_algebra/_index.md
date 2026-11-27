---
name: theory/g0_cycles/L8668_full_cyclic_shared_algebra
desc: "L8668: The full cyclic algebra retains every shared-value coordinate; a field projection is faithful only for coprime totals."
id: L8668
statement: >-
  Let m>=3 and c be odd integers, let e_i>=1 for 0<=i<K,
  S_j=sum_(i<j)e_i, E=S_K, D_m=2^E-m^K and
  C_m=sum_(j<K)m^(K-1-j)2^S_j. In
  A=Z[1/2][z]/(z^K-2^E), put beta=z-m,
  P=sum_j 2^S_j z^(K-1-j) and Q=sum_j x_j 2^S_j z^(K-1-j)
  for the unique rational closed rows m x_j+c=2^e_j x_(j+1).
  Then beta Q=cP, Q belongs to A iff every x_j is an integer,
  A/beta A is Z/|D_m|Z, and integer closure is equivalent to
  D_m dividing c C_m. For a rational path the identity instead has
  boundary 2^E(x_0-x_K). With alpha=2^(1/K), the map z->alpha^E
  is an isomorphism onto Z[1/2][alpha] iff gcd(K,E)=1; if g=gcd(K,E),
  the absolute field norm of alpha^E-m is |2^(E/g)-m^(K/g)|^g.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8668_full_cyclic_shared_algebra

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8668_full_cyclic_shared_algebra/_proof|_proof]]: Coefficient telescoping, odd-denominator integrality, and the exact loss under noncoprime field projection.

***

The [proof](_proof.md) keeps the full rank-$K$ algebra. A primitive word
need not have coprime totals; the explicit word $(1,1,1,1,1,5)$ shows
that projected dyadic coordinates can coexist with nonintegral cycle
values. Its missing odd factor is 59.

**Standing.** Author-recorded, tier 0. No strict exclusion of all integer
cycles is claimed. The quotient part also appears in L1122; the
shared-value and path identities explain exactly which coordinates a
projection loses.

## How to verify

Read the coefficient proof and run the
[[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|exact
native-control and projection checks]].

## Roadmap

The stated algebraic identities are complete. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/_index|whole shared-value
sketch]] still needs uniform strictness or literal descent.
