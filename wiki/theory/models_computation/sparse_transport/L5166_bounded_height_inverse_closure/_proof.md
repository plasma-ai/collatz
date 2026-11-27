---
name: theory/models_computation/sparse_transport/L5166_bounded_height_inverse_closure/_proof
title: "Proof: complete bounded-height inverse closure"
desc: "The all-tail bound, two-step enumeration and exhaustive finite-closure certificate."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# Proof: complete bounded-height inverse closure

***

If 2^j v<=B then j<=J, so

\[
3^jv=(3/2)^j R(j,v)\le B(3/2)^J.
\tag{1}
\]

The odd endpoint m of this burst is at most (3^jv-1)/2.
Canonicalization gives R(pi(m))<=m+1, proving R(Qx)<=F(B).
The finite fiber in
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
contains exactly the m_i in the statement. An incoming source obeys

\[
3^j v=2^\ell m_i+1,\qquad \ell\ge1.
\tag{2}
\]

Equation (1) bounds every possible ell in (2). Conversely, a tested
numerator with j=v3(2^ell m_i+1)>=1 has positive odd ternary unit v,
and its endpoint is exactly m_i, since m_i is odd. The final rank
filter is precisely the remaining condition. This proves completeness
and uniqueness. For two heads, every permitted predecessor has an
intermediate rank at most F(B), so the nested lists are complete too.

For a finite set U inside R<=B0, initialize a queue with U and repeatedly
add every incoming state of rank at most B0, omitting duplicates.
There are finitely many states under this rank bound. When the queue
empties the resulting set is exactly the inverse closure: every added
state maps into it, and induction on path length includes every path
whose states all lie under the bound. An empty queue is essential;
failure to find a partner in a capped queue is not a negative certificate.

For x0=(16,28223), the retained program computes its consecutive Q roots
until the first rank below 1849622528. It checks that there are 21 roots
and that twice their maximum rank is 14979412324540. Starting from them,
the complete queue exhausts with 32868 distinct states and 1487799
incoming trials. Every state has rank at least 1849622528. These values
are recomputed by `evidence/prefixes/util/incoming.py`, invoked by the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|full evidence command]].
No saved verdict, private file, arbitrary even-tail cutoff, or search cap
enters that computation. A smaller partner meeting one of the roots
must therefore leave R<=B0 on its finite path to that root.

The same entry point first compares the two-head algorithm against direct
enumeration of all 171 states of rank at most 512 and their 70 two-step
targets. It separately recomputes the complete smaller two-head exclusions
at all pre-descent roots for (16,28223), (55,1), (24,1104508127) and
(19,1). These are finite checks of the algorithm, not substitutes for
the all-tail argument (1)--(2).

The finite envelope is more than 8098 times the original rank. It cannot
be extrapolated to unrestricted height or later meeting clocks. Nor does
absence of a partner strictly before descent contradict convergence:
at source (3,1), of height 7, the pre-descent states are (3,1),(1,7).
The only smaller states are (1,1),(2,1), and both map to (1,1).
Thus neither can meet a pre-descent state, although Q^2(3,1)=(2,1).
This also refutes a universal strictly-early merger requirement.
