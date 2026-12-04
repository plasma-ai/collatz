---
name: research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation
title: "Rank rotation in three dyadic bands and its induction boundary"
desc: |
  Integer spacing and cycle injectivity force a rank rotation after
  normalization of a cycle in three adjacent dyadic bands. Height
  decorations remain in the cycle numerator, and general first
  returns do not preserve the required circular order.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-12-04T04:00:22Z
---

# Rank rotation in three dyadic bands and its induction boundary

This is an author-recorded argument by Plasma AI, with no independent
verification. It extends the ordering mechanism of
[[theory/g0_cycles/L368_locked_block_exclusion/_proof|L368]] on a
specified bounded-height class. It supplies an itinerary restriction,
not a cycle exclusion. The full unrestricted-cycle link remains open.

## Exact local interface: three adjacent dyadic bands

Let \(M=2^j\), \(j\ge1\), and suppose a nontrivial odd Syracuse cycle
of minimal period \(K\) is contained in \([M,8M)\). For every point \(x\),
write uniquely

\[
  x=2^{b(x)}z(x),\qquad b(x)\in\{0,1,2\},\quad M\le z(x)<2M.
\]

Every \(x\) is odd, so the normalized mantissas \(z(x)\) are distinct.
Define

\[
  H(z(x))=3z(x)+2^{-b(x)}.
\]

**Local order lemma.** On the cycle's normalized points, \(H\) is
strictly increasing. After reduction into \([M,2M)\), its two branches
have disjoint, ordered images. Consequently Syracuse acts on the ranks
of the normalized points by a transitive rotation.

Here is the complete elementary argument. Suppose \(z(x)<z(y)\).
If \(b(y)\le b(x)\), both the \(3z\) term and the correction have the
required weak order, and the former is strict. Otherwise put
\(d=b(y)-b(x)\in\{1,2\}\) and \(q=y-2^d x>0\). Then

\[
 H(z(y))-H(z(x))
   =\frac{3q-(2^d-1)}{2^{b(y)}}\ge0.
\]

The sole possible equality is \(d=2,q=1\), namely \(y=4x+1\).
But \(3y+1=4(3x+1)\), so Syracuse sends \(x\) and \(y\) to the same
odd integer. This is impossible on a minimal cycle. Thus the order is
strict.

If \(y=\operatorname{Syr}(x)\), put

\[
 c=e(x)+b(y)-b(x).
\]

Since both mantissas lie in \([M,2M)\), the equality

\[
 z(y)=\frac{3z(x)+2^{-b(x)}}{2^c}
\]

forces \(c\in\{1,2\}\). The branch cut is \(H=4M\).
No cycle point can be on it, because its image would have normalized
mantissa \(M\), a power of two rather than an odd numerator after its
specified normalization.

The integer endpoint spacing gives a uniform image gap. For height
\(b\), the smallest possible normalized point is at least
\(M+2^{-b}\), and the largest is at most \(2M-2^{-b}\).
Hence every \(c=1\) image is at least \(3M/2+1/2\), while every \(c=2\)
image is at most \(3M/2-1/8\). Thus the rank-rotation proof of L368
applies to this normalized set.

If \(t\) is the number of \(c=2\) steps, then
\(\gcd(t,K)=1\), the \(c\)-word is a mechanical/Christoffel rotation,
and the original exponent word satisfies the identities below.
Here \(E_i=\sum_{h<i}e_h\), \(C_i=\sum_{h<i}c_h\), and \(A=E_K\).

\[
 e_i=c_i+b_i-b_{i+1},\qquad
 E_i=C_i+b_0-b_i,\qquad
 A=K+t.
\]

These identities do not bound the number of circuit defects: they
give no bound on the number of changes in the decoration
\(b_i\in\{0,1,2\}\).
Positivity also forces \(b_{i+1}-b_i\le c_i-1\).

This is an explicit itinerary restriction, not an exclusion. In
particular, it does **not** import L368's coprimality conclusion:

\[
 \rho(e)=2^{b_0}\sum_{i<K}
          3^{K-1-i}2^{C_i-b_i}
\]

has height-dependent coefficients. Adjacent intercepts no longer differ
by the one smooth monomial used in L368. Proving something about these
decorations could be useful, but stopping at the finite-height subclass
would leave the program's hardest global link open.

A computation that is not in the repository, and was not rerun here,
reports that the coprimality conclusion is false on these decorated
words. Write \(D=2^A-3^K\). Of 1,719,116 words of this class with
\(K\le12\), 125,565 have \(\gcd(\rho(e),D)>1\) and none has
\(D\mid\rho(e)\). The first is at \((K,t)=(7,5)\):
\(e=(2,1,3,1,1,1,3)\), \(D=1909=23\cdot83\),
\(\rho(e)=6509=23\cdot283\). No second reader has read the computation.
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368's Roadmap records the same report beside Proposition S7 of its proof, which is for the rotations of the Christoffel word and is not touched]].

## The inexpensive global test already fails

The natural next construction was to take first returns to
\([M,8M)\), normalize them in the same way, and hope the rank-rotation
mechanism survives all higher excursions. That statement is false for
the actual integer Syracuse map.

Take \(M=4\) and the first-return map to \([4,32)\). Three exact paths
are

\[
 23\longmapsto35\longmapsto53\longmapsto5,\qquad
 25\longmapsto19,\qquad
 27\longmapsto41\longmapsto31.
\]

The points 35, 53 and 41 are outside the band; the displayed endpoints
are the first returns. The ordered normalized inputs are

\[
 23/4<25/4<27/4,
\]

whereas their normalized images are

\[
 5,\quad19/4,\quad31/4.
\]

In circular order these images have order first, third, second:
the map is not cyclic-order preserving. Explicitly,
\(19/4<5<31/4\), so the image sequence has two descents when its
cyclic seam is included. No cycle assumption was used to manufacture
this example; it directly refutes the proposed universal first-return
lemma that the induction would have consumed.

The example does not refute a theorem about a full hypothetical cycle,
nor does it rule out an induced interval-exchange or labelled-permutation
argument. It says exactly what the replacement must retain:
**the excursion-induced permutation and its complete affine carry,
not just source and target bands or normalized circular order.**

Post-mortem: integer spacing really does improve the raw rank interface,
and three bands are not already arbitrary. The lost information appears
at the first-return composition: distinct high excursions reorder
mantissas. Retrying the same order-preservation assertion with a wider
scan is unjustified. A replacement must control these permutations
arithmetically, including their unbounded branch/carry complexity; no
such control is supplied here.
