---
name: theory/g0_cycles/L2526_strict_coupled_pencil_supplier
desc: >-
  L2526: Open strict D-part bound for the intersection of the actual three-state pencil with the two-state certificate.
tags: []
sources: []
id: L2526
statement: >-
  For every primitive positive cyclic label word of length K>=2
  with D=2^E-3^K>0 and all literal unit source values N_i/D at
  least three, normalize at any minimum of KS_i-Ei and form its
  balanced forcing f and actual states h_0,h_1,h_2. With C_2
  from L2507 and Pcal_3 from L2522, put Jhat_3=gcd(C_2,Pcal_3).
  Then gcd(D,Jhat_3)<D.
status: open
depends_on: [L2507, L2522]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T22:30:54Z
---

# theory/g0_cycles/L2526_strict_coupled_pencil_supplier

[[theory/g0_cycles/_index|..]]

***

The full-g consumers make this a sufficient condition for L526.
[[theory/g0_cycles/L2528_cyclotomic_coefficient_content/_index|L2528]]
decomposes it as L526 together with non-completion by the common
cyclotomic contributions on words with g<D. The converse from L526
alone is unproved; no strict weakening of L526 has been established.
This identity does not prohibit a forcing-sensitive bound. The stronger
Jhat_3<D would also suffice but is a distinct open statement.

L2524 proves this D-part bound on the two-mark lane family. L2525
refutes a proposed exact-content strengthening on arbitrary words,
while leaving this intersection unrefuted. The exact missing input
is a uniform bound on simultaneous residue roots and their full
powers for arbitrary matching-dependent actual carry corrections.
All 12625 retained small sources satisfy the stronger finite
Jhat_2<D test. That finite domain gives no uniform bound.

The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole argument]] states the open link and the tested construction.

**Dependency roles.** [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] retains the full true divisor in C_2; [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] retains it in Pcal_3, making strictness sufficient for L526.

**Standing.** Open; no verification tier is asserted.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

The missing uniform estimate is stated above. Preserve the actual carry, source height and full prime powers when extending the tested family elimination.
