---
name: theory/g0_cycles/L2178_full_collision_recurrence_control/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2178_full_collision_recurrence_control/_proof

***

## Exact source and rank certificate

The listed values are distinct positive odd integers, and the
listed exponents give every row 3y_i+5=2^(e_i)y_(i+1).
In particular 187+883=427+643 is an actual balanced zero.

The retained certificate contains fifteen pairs of eight-subsets
of the seventeen positions. Each pair has the same sum, and its
incidence-vector difference has coordinate sum and Y-value zero.
Exact elimination modulo 101 gives rank fifteen. The modulus is
prime, since none of 2,3,5,7 divides 101. Hence the rational rank
is at least fifteen. The independent annihilators (1,...,1) and
Y give the matching upper bound seventeen minus two.

## Complete finite recurrence certificate

The interval contains exactly (2773-187)/2+1=1294 odd integers.
The evidence computes the actual successor of every one, retaining
an edge only when its endpoint is in this same finite domain.
Iterated incoming/outgoing deletion leaves precisely the displayed
seventeen-cycle. Thus any periodic integer path in the interval
is this cycle, including repeated presentations.

[[theory/g0_cycles/L2175_population_integer_closure/_index|L2175
forces recurrent means to be odd integers]] for every mass 3^h,
without needing nonnegative counts. A periodic population with
means in the interval would therefore give an integer path in the
complete graph just checked. It cannot give another cycle. This
deduction covers all h and all coefficients; the finite part is
the 1294-value graph, not a coefficient census.

For comparison, the nonnegative localized moment graph has 902
vertices and the same sole cycle. The full signed graph has all
1294 vertices. Enlarging the interval down to 3 admits the fixed
point 5 and two three-cycles; these do not lie inside the original
interval. A separate offset-13 fifteen-cycle has maximal balanced
seven-subset rank thirteen and does admit an interior five-cycle,
with an explicit mass-nine population witness. Rank alone therefore
does not determine the finite recurrence outcome.

## Scope and repair

This refutes a supplier using only maximum balanced-zero rank,
positivity, ordinary shared integers, multiplier three and a
positive offset. It does not refute a supplier that uses literal
c=1 or specific support geometry beyond rank. In particular it
does not contradict L2172's rank bound, and its K=17 is not used
as an instance of that claim's K>=512 corollary.

The proposed repair must use literal +1 in a recurrence argument,
allow a smaller lower bound with a justified nontrivial endpoint,
or introduce a new global integer condition. More mass or more
balanced-zero dimension does not address this exact control.
