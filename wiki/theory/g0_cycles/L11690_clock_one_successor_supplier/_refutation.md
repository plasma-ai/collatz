---
name: theory/g0_cycles/L11690_clock_one_successor_supplier/_refutation
desc: "The floor-qualified clock-one successor supplier has an exact no-half counterexample."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11690_clock_one_successor_supplier/_refutation

***

The literal input `source_selection/evidence/assets/coupled_obstruction.json`
is obtained from the retained small-weight word by the adjacent swaps
(3571,3572),(3583,3584),(3547,3548), with zero-based phase indices.
Its counts are (15601,24727), whose gcd is one, so it is primitive;
odd K precludes an equal half. Exact reconstruction gives D>0,
gcd(D,C_0)=1 and minimum floor 345119. All 15601 length-28 factors
are distinct. The [[research/g0_cycles/nonaffine_words/source_selection/scans|finite reduction]] exhausts all i<=j with a_i=a_j=1, all k and both signs. It finds
no strict tuple. Its 6475 candidates all have core exactly D.

For clarity, the consumer itself is valid. Put B_i=C_(i+1)-C_i. At
a_i=a_j=1 the literal equation 3C_i+D=2C_(i+1) gives

    N=B_i+B_j+sigma C_k=(C_i+C_j+2D+2 sigma C_k)/2.

This is an odd, nonzero five-term combination; the doubled numerator has
binary valuation exactly one. Ordinary admission would imply D|N, so a
strict core would exclude it. The counterexample refutes the native
supplier, not this consumer or ordinary 3x+1. Its 6475 eligible phases
even satisfy n_1>2K/5. Each has the boundary 2B_i-C_i=D.

The input stays outside the [[theory/g0_cycles/L11688_seam_paid_window_separation/_index|repeated-window test family]]: the evidence
checks K distinct length-28 factors and a rational maximum above
2*3^28. Its seam-paid threshold exceeds 28 and is at most 100.
Distinct factors persist at every longer length up to K. The positive
height estimate also holds for rational phases before the integer spacing
step. Thus their maximum gives a lower bound on that paid threshold.

The [[research/g0_cycles/nonaffine_words/source_selection/successors|all-clock increment repair]] removes the restriction on a_i,a_j at unchanged coefficient norm
five. It finds ten strict tuples on this same word. For instance
(i,j,k,sigma)=(2299,3104,2181,-1) has outgoing clocks (1,2), v3=17
and core/D approximately 0.2301652963. Thus the restricted failure
does not establish a barrier to all five-term combinations.
