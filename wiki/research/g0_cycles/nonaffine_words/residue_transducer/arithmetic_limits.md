---
name: research/g0_cycles/nonaffine_words/residue_transducer/arithmetic_limits
desc: "Qualified local image and polynomial denominator restrictions, with exact counterexamples to stronger impossibility readings."
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:30:00Z
---

# research/g0_cycles/nonaffine_words/residue_transducer/arithmetic_limits

The restrictions below are useful controls on a proposed supplier. They
do not prove that every source-dependent selector or every changed-count
operation fails. The [[research/g0_cycles/nonaffine_words/residue_transducer/_index|ordinary coverage gap]]
is left open at its actual quantifiers.

## Local image versus class membership

[[theory/g0_cycles/L2796_prefix_matrix_local_image/_index|L2796 gives the ring dictionary and exact local image criterion]].
For coprime (K,A), the prefix matrix is invertible over Q, although
ordinary closure makes it singular modulo the full conductor. At a
prime p, equality between its image and the weighted congruence kernel
requires v_p(det M)=v_p(gcd(D,C_w)). Class membership alone is not
sufficient when that equality fails. The (8,13) same-target counterexample
in L2796 has determinant valuation three at seven, while the required
class valuation is only one.

Even where the qualified predicates are equivalent, that equivalence
does not prove that no algorithm can find their solutions. The residue
transducer is a concrete source-only constructor on its accepted inputs,
and it never inverts a prefix matrix. Singular matrices outside the
coprime case need feasibility analysis, not silent rejection.

## Denominator restrictions versus changed counts

[[theory/g0_cycles/L2797_polynomial_denominator_bound/_index|L2797 proves the degree-sensitive full denominator bound]].
Without a degree bound only the restricted prime support follows; the
target denominator need not be at most G_mu. The exact x=19/5 to
y=1/125 cubic is a counterexample. Its nontrivial period-17 to period-3
dyadic affine dictionary further shows that the polynomial hypotheses
do not themselves forbid non-proportional counts. The dictionary imports
its target, so it does not prove coverage either.

Likewise, a pin |y-N|<1/|D'| for y in (1/D')Z proves y=N. If N is
already a source phase, determinism gives the original cycle. If N is
a newly constructed integer, it proves that integer periodic; the
lattice assertion does not prohibit such a construction. A sound
congruence exclusion is false on an actual ordinary source, but this
does not forbid using a source-conditioned certificate to show that a
proposed ordinary source cannot exist.

## Finite-class and digit controls

A strictly decreasing self-map cannot be defined on every member of a
nonempty finite class, because its minimum has no smaller member. Even
proving at least two members does not give descent from each: the
5x+1 cell (3,7) has the two integer necklaces (1,1,5), maximum 83,
and (1,3,3), maximum 43. These facts block a forcing-independent
supplier, not an ordinary-only argument whose domain might be empty.

For the actual forcing-five period-17 pair, no rotation preserves the
order of all source phases. Hence no nondecreasing scalar function can
give a one-step commuting map between those two cycles. Five basic
digit families also fail to give a nonconstant rank decrease on the six
retained 3x+5 cycles: deleting, clearing or toggling bit h; odd floor
division 2 floor(x/2^(h+1))+1; and the low h bits. The tested range is
1<=h<=bit_length(maximum), and the six source words are (3), (2),
(1,1,3), (1,2,2), and the two displayed period-17 words.

There is nevertheless a valid residue lookup: the seventeen high-cycle
phases are distinct modulo 128. Mapping each residue to the corresponding
low-cycle phase commutes exactly on that one source, and a table inverse
recovers it. This disproves an unrestricted assertion that no digit map
connects the pair. It supplies no existence theorem because the target
was already supplied. A theorem about global commutants does not cover
arbitrary maps required to commute only on one cycle.

The [[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|exact checker replays these finite tests and every arithmetic counterexample]].
The earlier failed inverse and mechanical projections remain as
[[research/g0_cycles/nonaffine_words/closure_failures|controls with denominators seven, three and 139]].
None of these obstructions is extended to every non-affine operation.
