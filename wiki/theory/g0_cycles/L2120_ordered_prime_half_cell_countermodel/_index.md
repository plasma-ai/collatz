---
name: theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel
desc: "A positive primitive unit-forcing orbit in an ordered number field has prime base and multiplier and an empty integral half cell."
tags: []
sources: []
id: L2120
statement: |
  Let F(X)=(1+X^6)*(X^10-(X+1)^6)-R(X), where
  R(X)=(X+1)^5+X*(X+1)^4+X^2*(X+1)^3+X^3*(X+1)^2
       +X^6*(X+1)+X^7. Let pi be its unique positive root and O the
  full ring of integers of Q(pi). Put q=1+pi. The accelerated map
  T(x)=(qx+1)/pi^v on pi-units, with v the exact valuation, has a
  positive primitive cycle through 1+pi^6 with exponent word
  (1,1,1,3,1,3). All its real values exceed 47 and its half-height
  is (-2,0,0,2,0,0). The elements pi,q generate prime ideals of norms
  2,3; q<pi^2 and the half conductors pi^5-q^3 and pi^5+q^3 are
  coprime. Nonetheless no positive exponent word of length 3 and total
  5 has an integral fixed point in O. Each nonzero normalized source
  difference has absolute real value less than one. This is a
  countermodel to extension to ordered algebraic integers, not to
  half-cell selection for ordinary positive integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_proof|_proof]]: A defining-polynomial identity supplies the source, while exact field norms exclude all six half words.

[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/evidence/_index|evidence/]]: Exact polynomial, norm, real-interval and inverse-lift checks for the ordered field countermodel.

***

The [proof](_proof.md) constructs the field and source, then excludes
each of the six half words by its nonintegral field norm. Working in the
full ring of integers avoids assuming an integral basis for Z[pi].
The positive embedding, prime multiplier, strict slope a<2t, large
source values and literal forcing one all survive this test.

**Standing.** Author-recorded, tier 0. This number field is not the
ordinary integer ring. In particular nonzero integral differences can
have real absolute value below one. No PID claim or restriction of its
unit group to plus and minus one is made. Those properties of
[[theory/g0_cycles/L2119_split_prime_half_cell_selection/_index|L2119's different model]]
are not premises here.

The [exact evidence](evidence/_index.md) includes the mod-83
irreducibility certificate, rational real intervals, all valuations,
conductor norms and the six target norms. The proof also obtains
ord_(O/q^k)(pi)=2*3^(k-1) for every k>=1; the checker tests its first
nine levels as a consistency check.

## Roadmap

The ordered algebraic extension is false by this construction. The
[[research/g0_cycles/coupled_height_excursions/half_cell_occupancy|ordinary selector]]
still needs an argument using the discrete integer source or another
premise absent here. This result places no obstruction on such an
argument.
