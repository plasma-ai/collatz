---
name: theory/g1_tower/L3653_proportional_gap_odd_coset
desc: A representation-independent odd evaluation coset reduces integer exclusion to one minimum norm.
tags: []
sources: []
id: L3653
statement: |
  Use L3652 and take all n-subsets J of {0,...,2n-1}, with 20|n and n>=20.
  Set K_n=max_J T_J=(13377/80)n^3+(8127/80)n^2-(1301/20)n,
  Q_J=2^(K_n-T_J)P_J and Lambda_n=sum_J Z Q_J.
  The rule ell_n(sum_J c_J Q_J)=sum_J c_J mod 2 is a well-defined
  nonzero homomorphism Lambda_n -> F_2, and ell_n(Q)=1 implies
  v2(Q(rho))=K_n+n/2. If
  limsup_(n->infinity,20|n)(K_n+n/2-log2 min_(Q in Lambda_n,ell_n(Q)=1)
  ||Q||_1)/n=+infinity, then rho is irrational. Under that hypothesis no
  positive integer realizes this entire tape. The norm hypothesis is open.
status: proved
tier: 0
depends_on: [L3650, L3652]
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3653_proportional_gap_odd_coset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3653_proportional_gap_odd_coset/_proof|_proof]]: Evaluation modulo one further dyadic bit defines the coset and gives the conditional Liouville contradiction.

***

**Standing.** Author-recorded conditional implication and algebraic
construction; the norm hypothesis is not asserted proved.
[[theory/g1_tower/L3652_proportional_gap_values/_index|L3652 supplies exact nonzero values for every generator]].
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 identifies a realizing integer's original bank with rho]].
The [proof](_proof.md) is independent of full polynomial rank or an
estimate for every successive minimum.

## Roadmap

The remaining input is exactly
[[theory/g1_tower/L3654_proportional_gap_coset_norm/_index|L3654's cofinal odd-coset norm estimate at multiplier three]].
Neither generic lattice volume nor finite short vectors prove that input.
