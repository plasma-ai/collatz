---
name: theory/g1_tower/L3168_short_residue_covering_supply
desc: |
  Cofinal short primitive residue-covering families in the explicit nonperiodic sparse lattice remain an open supplier.
tags: []
sources: []
id: L3168
statement: |
  For the deterministic binary H1 tape of L3166 and the sparse coefficient
  lattice R_n defined in L3167 with Z_j=j(j-1)/2, there exist cofinal orders
  n and finite nonzero families Q_(n,i) in R_n whose primitive parts P_(n,i)
  have no common root in F3 and satisfy
  min_i[nT_(n-1)-v2(content(Q_(n,i)))-log2||P_(n,i)||_1]/n -> +infinity
  along these orders. This assertion is open; if true it excludes a positive
  integer realizer of this particular tape, without settling arbitrary H1.
status: open
depends_on: [L3166, L3167]
created: 2026-10-26T12:10:00Z
updated: 2026-10-26T12:14:41Z
---

# theory/g1_tower/L3168_short_residue_covering_supply

[[theory/g1_tower/_index|..]]

***

**Standing.** Open, with no verification tier. Finite residue-covering families through order 14 are retained; there is no cofinal norm estimate.

**Dependency roles.** [[theory/g1_tower/L3166_binary_h1_content_norm/_index|L3166 defines the binary calibration]]. [[theory/g1_tower/L3167_odd_entry_term_lattice/_index|L3167 defines R_n and proves the same-bank value and residue-escape implication]]. If the displayed supply holds for one positive integer M realizing the tape, that implication forces log2 M to be unbounded, a contradiction.

**Exact missing input.** Rank and odd covolume control do not bound the
shortest vectors in the residue classes needed for this condition. Full-family
gcd one is insufficient even on actual cycles. A quantitative coset bound for
the actual recursively generated lattices, or a dual obstruction forcing an
excluded original-bank condition, would act on the gap.

**Logical scope.** Neither strict weakness nor equivalence to L527 is established
for this fixed-tape assertion. The complete all-integer-H1 certificate supplier
is target-equivalent, but it is a different statement. No keystone standing is
claimed for this card.

**First test.** The [[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/evidence/_index|shared exact evidence]] checks actual primitive coefficient witnesses
and their residue coverage. At n=14, two retained degree-9 polynomials have
precision bounds 5660,5660 and norm bit-lengths 2813,2814, with disjoint
root sets {0},{2} modulo 3. The conservative common margin is 2846 before
division by n. This is a finite certificate, not the cofinal assertion.

## Roadmap

Prove or refute quantitative access to the required residue classes. Then
address arbitrary-H1 selection, including shallow bursts, in the [[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/_index|whole-target sketch and remaining suppliers]].
