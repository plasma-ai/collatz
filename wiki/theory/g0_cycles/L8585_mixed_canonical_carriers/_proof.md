---
name: theory/g0_cycles/L8585_mixed_canonical_carriers/_proof
desc: "Simultaneous canonical carriers and transported local prime tails."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8585_mixed_canonical_carriers/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

**Proved at the same author scope as L8572, L8573 and L8579, by the following
explicit change of law.** Their fixed-recipe cylinder arguments extend to BOD
with r<=k0 and weaker absolute exponential rates. The binary short-support
bound keeps beta!=0; the long-support binary argument has no such restriction.

Condition on all tau bits. The closing k and every complete-block slope are
now fixed. Virtual pinning modulo 2^r for r<=k0 follows from exactly the
same backward identity and k>=k0. Backward residue decoding uses 4 or 6 bits
for a block of fixed type. A free 1113-permutation block has four different
residues modulo 2^6; a fixed 1111 block has no entropy but can be removed
exactly. Forward decoding at three uses four ternary digits per complete
block and distinct beta modulo 81. Even across the closing row it loses
only one ternary digit, since k is fixed under this conditioning.

The virtual magnitude bound, support coefficient-size bounds, and the
binary unit-selection argument of L8573 use only nonclosing exponents in
{1,3}, the minimum block growth 81/64 and the bounded partial multipliers.
These properties all hold for every type assignment. All positions, integer
coefficients and proposed heights are fixed before exposing fresh
permutations; actual realization remains part of the event. On a selected
fresh interval of m complete blocks, the conditional mass is at most 4^-J.
Averaging over types makes it at most (5/8)^m. This proves the same needed
exponential tails with a smaller absolute rate. No rate is claimed equal to
the UOD constants displayed in those claims.

L8579's unpaid case is still a short wrap arc. In that reduction replace the
cutoff 1/8192 by a sufficiently small absolute epsilon, if necessary to
absorb the actual resultant constant C in the mixed wrap-content bound. A wrapped arc of length
L<epsilon*r crosses a drop with k>=k0~cK, so its realized height span and
largest height J are Omega(K) when r is a sufficiently small multiple of J.
Consequently log K=o(r). The mixed wrap-content bound gives joint content <r/2 on its simultaneous
good event; this contradicts the residual's required joint content >=r/2.
The first-gap and large-complement cases retain their exponential cylinder
bounds. Choosing r<=k0 rather than r<=k preserves r<K/8 throughout.

For each fixed a>0, the resulting useful simultaneous statements are:

* with probability 1-o(1), every nonzero original canonical triangle or
  primitive ordinary pair of maximum height J has t=v3(DT)<=aJ;
* with probability 1-o(1), every such nonaligned form has s=v2(DT)<=aJ;
* with probability 1-o(1), a form with s>aJ has standard nonclosing support
  span L< aJ/C_B, even if it is aligned, for an absolute C_B>4. This is the
  long-support binary proof, for which beta!=0 was never needed.

To justify simultaneity, labels of height at most J occupy the first O(J+1)
positions, uniformly in the word. Enumerating their labels and integer
height recipes costs a fixed polynomial in J. For J>=b0->infinity that
polynomial times the fixed-recipe exponential tail is summable. If a is
large, use a smaller absolute fraction of J so r<=k0; the implication only
gets stronger. Failure of the simultaneous wrap-content bound is charged once, rather than once
per triple. These are carrier statements for triangles and pairs; they are
not a strict-member theorem for the larger bounded family.

Exact tests include 64 completions in each of the two internal binary
cylinder configurations and 64 in a ternary cylinder through the drop.
Later binary residues stay pinned; each selected form has 64 different
residues.
