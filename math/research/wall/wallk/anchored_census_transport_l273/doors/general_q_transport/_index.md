---
name: research/wall/wallk/anchored_census_transport_l273/doors/general_q_transport
desc: |
  Dormant general-q transport program: for every odd q with -1 in
  the subgroup <2> mod q^r the same half-order shift gives a q-analog
  transport (q = 5, 11, 13 among them; equal pattern counts verified
  at q = 5), while at q with the condition false (q = 7, 15) the
  wall thins -- order-pure data is already sign-variant there. The
  per-q dichotomy is stated and exact; the general-q theorem with its
  own exhibits and consumers is unbuilt.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallk/anchored_census_transport_l273/doors/general_q_transport

[[research/wall/wallk/anchored_census_transport_l273/doors/_index|..]]

***

**Status: dormant.**

The claim's fence is itself a program. The transport proof consumes
exactly one algebraic fact about the base -- -1 in <2> mod q^r --
and that condition splits the odd q into two exact classes. Where it
holds (q = 3, 5, 11, 13, ...), the half-order power of 2 is the
unique involution of the unit group and the anchor-adjacent shift by
ord_{q^r}(2)/2 transports realized letter-pattern classes between
the signs by the same three-lemma proof; the q = 5 instance is
machine-probed (pattern counts equal both signs, r <= 3). Where it
fails (q = 7, 15, ...), the wall thins: at (7, -1) the depth-1
INTO-1 grammar is empty while (7, +1)'s is not, so order-pure data
reads the sign directly and no order-blindness statement of this
kind can hold.

What is unbuilt: the general-q transport theorem stated and proved
in one piece (condition -> tau_q involution, with the exhibits E0/E2
recomputed per q -- the entry-letter parity argument is
3-specific, so the per-q ledger exhibits need their own
derivation); the classification of which odd q fall on each side
(equivalently, ord(2) mod q^r even with the half-power hitting -1 --
a standard condition, but its density and structure along q are not
recorded here); and any consumer. Nothing is wrong with the route;
nobody has pushed it. The claim page asserts q = 3 only, plus the
fence facts.

A prospective consumer of the classification stands on the
divergence board: the same predicate at the S-unit conductors
D = |2^A - 3^K| is the twin-split criterion of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's BOTH
SIGNS clause -- twin and plus data split iff -1 is not in <2> mod
D]], and its windowed-minimum door's sign economy prefers exactly
the sign-blind side of the fence. The prime rungs among those
conductors (D = 5 and 13 are certified rungs) sit
directly in the per-q domain; at the composite ones the
classification reaches them through their prime
factors, where the condition is "ord_p(2) even" and
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73's Legendre
case table for primes p | 2^a - 3^b]] evaluates it one-sidedly
((2|p) = -1 forces it). One classification pays both walls.
