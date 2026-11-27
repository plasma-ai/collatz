---
name: research/g0_cycles/higher_support_literal_descent/source_transport/block_admission
desc: "Cumulative defects repair separate native guards, while full-D interior admission and auxiliary return supply remain open."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/block_admission

***

The [[theory/g0_cycles/L2579_monotone_literal_block_path/_index|monotone block path]] guarantees literal closure and rank conditional on admission. Its whole-source interface does not force a proper boundary sum to vanish.

An exact repair of failed pointwise admission is:

source w=1122133, D=6005, C=3955, native b=1201;
    actual source maximum 4157.

The first transport has word 1221232, R=2164, denominator 5, and
maximum 17221/5. The next has word 2212231, total R=6690, and is
ordinary for the same b, with maximum 3185. The first defect is
nonzero modulo the native admission modulus 5; the total defect is
zero. Both displayed words satisfy all literal equations. Neither
defect is zero modulo the full ordinary-unit determinant 6005.

Over all 8,947 primitive coprime necklaces with K<=10 in the positive
nontrivial band, the two-level construction made 47,213 changed steps.
The full recursive block construction made 50,601 changed steps.
Both found 198 sources whose first output was nonintegral at the
native offset but a later output was integral and smaller. There were
616 sources with a proper native admission modulus. None of the
50,601 changed steps had beta zero modulo the full D.

The zero count is not a universal obstruction. The census contains no
nontrivial ordinary unit source and therefore cannot test a conditional
claim about all such sources. Likewise most unrestricted native
successes have admission modulus one and supply no full-D evidence.

Allowing arbitrary nonempty subsets of the first eligible phase moves
was also tested on every named control. On the retained source all
seven subsets were legal, four lowered maximum, and none had a full-D
zero. On the ordinary native eight-source, all seven changed words
failed ordinary admission. Thus choosing a subset is not by itself
an admission theorem.

The recursive path on the retained fifteen-source makes sixteen
changed steps and ends at primitive 12122 of conductor 13. It therefore
cancels 186793 and closes literally, but still does not produce an
ordinary unit target. This endpoint cancellation was supplied
by L2551 and the other constructors; the additional output is the explicit
monotone path and every intermediate admission test.

The coprime seven-source makes five changed steps and ends with
conductor 6005. The coprime seventeen-source makes twenty-one and ends
with conductor 4165827133. Neither path supplies an ordinary target.

The controls were tested at their actual forcing, including coprime
counts. On the raw offset-59 six-cycle the first step is ordinary and
lowers maximum 751 to 571; its later steps have denominator five.
On the least offset-59 six-cycle there are two changed steps and no
ordinary output; its primitive endpoint is 122 of denominator five.
The ordinary offset-59 eleven-cycle has thirteen changed steps and no
ordinary output. The eight-source at forcing 233 has one changed step,
with denominator seven. The minus17 and both named multiplier-five
controls also fail admission; minus5 has no changed step. Negative
3x+1 controls remain negative. No finite path failure is called a
refutation of the ordinary unit selector.

The block comparison is valid for positive forcing and contracting
full return, and in that form also applies to suitable multiplier-five
examples. It is a rational maximum theorem, not an exclusion theorem.
For the actual positive 3x-1 controls the forcing and determinant have
opposite signs to those hypotheses. Ordinary unit exclusion is used
only in the endpoint D=1 argument and in the source full-D admission
condition, not smuggled into the rational comparison.

## Auxiliary integer return for the first admission gap

The arithmetic question for the first parity transport was also attacked
directly, rather than by increasing the word census. For unit forcing,
full-D admission of this operation is equivalent to h being an integer
periodic orbit in

    2^e h' = 3h + 1_(e>=2).

If e=1, h must be even and h'=3h/2. If e>=2, h must be odd and
congruent to 1 modulo 4. Starting at an odd h, let t=v2(3h+1).
Choose e between 2 and t. The following t-e forced even phases give
the next odd value

    h_next = 3^r (3h+1)/2^t,     0<=r<=t-2.

This is an exact directed return graph, not a seed/transient test.
Conversely each directed cycle in this graph reconstructs every
intermediate even phase and its exponent word. The first exponent is
t-r and it is followed by r exponents one. A positive h-cycle has
contracting full slope, by its positive forcing. To obtain a changed
first transport the reconstructed word must contain both a gap one
and a gap at least three; the rotational exceptions remain excluded.

For an ordinary source and ordinary first target,
h_j=2^delta_j y_j-x_j is an integer, so the source must produce such
a graph cycle. Existence of an auxiliary cycle does not itself give
an ordinary source x. The implication from source ordinarity to a
useful auxiliary cycle is still open. This formulation is only for
the first parity rule; it is not asserted for all regrouped blocks.

A complete induced graph with all h<=1,000,000 has 250,000 possible
odd vertices and 225,437 edges. A C++ depth-first search found only
the self-cycle h=1. A separate Python construction, choosing e first
and explicitly running the even phases, reproduced the edge count.
Indegree pruning removed 249,999 vertices and left only h=1.
Intermediate even values increase toward the next odd value, so the
same bound controls the reconstructed intermediate phases.

This establishes only the stated bounded absence. No estimate bounds
the h-values supplied by a hypothetical ordinary source by one million,
and no inference about all auxiliary cycles or all source-conditioned
constructions follows. The unbounded source-forcing implication remains open. The bounded absence is neither an unbounded obstruction nor an ordinary-source admission theorem.
