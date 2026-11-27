---
name: theory/g1_tower/L3439_period_two_residual_index
desc: A two-parity Vandermonde divisor reduces the actual three-order odd index to a residual gcd and restricts its prime support.
tags: []
sources: []
id: L3439
statement: |
  For b_j=j mod 2 in L3435, write D_(epsilon,n) for the normalized
  Hankel determinant at a start of parity epsilon. Put A_j=3^(8j)-2^(8j),
  P_t=product_(j=1..t) A_j, and V_n=product_(j=1..floor((n-1)/2))
  A_j^(n-2j), with V_0=V_1=P_0=1. Then V_n divides every normalized
  coefficient cofactor and every full evaluated content C_(s,n).
  The integers R_(epsilon,n)=D_(epsilon,n)/V_n are prime to 6.
  Put J_n=gcd(R_(0,n),R_(1,n)). For every m>n>=3, the residual odd
  index of the actual three-order image satisfies
  Omega_(m,n,2) divides P_floor((n-2)/2) J_(n-1)^4.
  Moreover, for every prime ell>=5, if d is the order of (2/3)^8 in
  F_ell, then ell divides gcd(D_(0,n),D_(1,n)) if and only if 2d<n.
  In particular every prime dividing Omega_(m,n,2) divides
  P_floor((n-2)/2). No bound on J_n is part of this statement.
status: proved
tier: 0
depends_on: [L3435, L3437]
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T20:37:58Z
---

# theory/g1_tower/L3439_period_two_residual_index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3439_period_two_residual_index/_proof|_proof]]: Parity Vandermondes, residual condensation valuations, and a finite-field rank argument control the periodic image index.

***

**Standing.** Author-recorded proof, tier 0. The
[[theory/g1_tower/L3439_period_two_residual_index/_proof|proof]]
retains the residual gcd and the full evaluated content. Prime support
does not determine prime-power valuations.
[[theory/g1_tower/L3441_period_two_residual_coprimality/_index|L3441 separately
proves all-order coprimality of the two residuals]], giving the stronger
index divisor without changing this claim's statement.

**Dependency roles.**
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|L3435 supplies normalized condensation and evaluated borders]];
[[theory/g1_tower/L3437_released_order_images/_index|L3437 supplies the image index and its adjacent cross determinants]].

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/released_orders|released-order research argument]]
records finite residual gcd and resultant tests and the separate open
character estimate. Its
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence/_index|evidence]]
recomputes these tests, direct cofactor divisibility, and finite-field
rank tests without treating them as premises of this all-order result.

**Controls and integrality.** The special period-two, slope-four coefficient
matrix supplies the Vandermonde structure. All evaluated rows retain the
same original bank and arbitrary prefix position m. This controls an
index, not the presence of a short row outside a residue kernel. Cyclic
controls can have that same complete index and fail the desired
character bound. Delta(s)=9(s-7)/4096 is unchanged.

## Roadmap

No gap remains in the conditional residual bound or prime-support
statement. L3441 supplies J_n=1 at every order. A cofinal character
estimate remains open on the research page.
