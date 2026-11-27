---
name: theory/models_computation/L7701_finite_fibre_length_obstruction/_proof
title: "Padding tails and the two exact graphs"
desc: "Finite-fibre pumping, unbounded binary length gaps, and the distinction between exact reachability and order extension."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Padding tails and the two exact graphs

***

Let a deterministic automaton for the convolution have \(q\) states.
If \(L(y)-L(x)>q\), examine the portion after the source track has
ended and strictly before the final target symbol. There are more than
\(q\) states along a sufficiently long such tail, so two coincide.
Pumping the intervening nonempty segment leaves the source fixed and
produces arbitrarily long accepted target words. The padded source stays
legal. The leading and final target symbols can be kept outside the
pumped segment, so canonicality is preserved in either digit convention.
This contradicts a finite fibre. A harmless enlargement, such as
\(c=q+2\), handles all endpoint conventions. The converse relation has
the same property.

For a legal \(Q\) step,

\[
 Q(x)+10=\frac{9(x+10)}8,
 \qquad v_2(Q(x)+10)=v_2(x+10)-3.
\]

Every fixed positive source has only finitely many iterates. For each
\(k\ge2\), starting at \(8^k-10>0\) gives exactly \(k\) legal
steps to \(9^k-10\). The intermediate values plus ten are
\(9^j8^{k-j}\); before the last step they are divisible by eight,
which is precisely the input guard. The length difference grows without
bound because \((9/8)^k\) does. Finite-fibre pumping excludes the exact
closure.

This does not exclude an automatic well-founded extension. The order
with decreasing lexicographic key \((v_2(x+10),x)\) contains every
\(Q\) edge. To realize the first key automatically use the binary power
\(2^{v_2(x+10)}\), not a binary encoding of the exponent. A finite carry
machine forms \(x+10\) and marks its first nonzero bit; comparison of
the two powers is synchronous. Its downward cones may be infinite.

For the second graph write \(4z+1=3^s u\). The domain implies
\(s\ge2\), with \(u\) odd and not divisible by three. Therefore
\(v_2(p+1)=s-1\), and one recovers

\[
 s=v_2(p+1)+1,\quad u=(p+1)/2^{s-1},\quad z=(3^s u-1)/4.
\]

The graph is injective, so its converse has singleton fibres. For every
even \(s\ge2\), take \(u=5\). Then
\(z=(5\cdot3^s-1)/4\) is odd and congruent to two modulo nine, and
\(p=5\cdot2^{s-1}-1\). The binary length of \(z\) exceeds that of
\(p\) without bound. This contradicts the converse length lemma.

The constructor is realized by the legal inverse macros \(I_1,I_2\)
followed by \(s-2\) copies of \(I_1\): after the first two,
\(q+1=2\cdot3^{s-2}u\). Thus its forward word is
\(O^{s-2}OEO\). It has \(p<z\), since
\(p+1\le2(4z+1)/9<z+1\). Ordinary numerical descent is therefore an
automatic well-founded extension in direction \(z\to p\), although
it need not pay a smaller earlier source. All these statements concern
one positive integer at each end, not a formal family of unrelated words.
