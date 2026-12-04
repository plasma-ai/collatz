---
name: theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces/_proof
desc: |
  Native congruences, integer-floor conjugacy, periodic divisibility and the failure of height-free fixed memory.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces/_proof

***

## Integer remainder formulation

The shortcut bit words 1101110 and 1110110 have maps
f0(x)=(243x+287)/128 and f1(x)=(243x+251)/128, on residues
91 and 39 modulo 128 respectively. Requiring an odd endpoint gives
the odd-map words M0,M1 and strengthens these to residues 91 and
167 modulo 256. All interior native valuations follow from the
full odd-endpoint congruence by backward substitution.

After the first letter, an infinite native path has x_k=4 modulo 9.
The next letter requires x_k=3 modulo 4; thus x_k=31 modulo 36.
Write x_k=36u_k-5. Direct substitution gives

\[
243u_k=128u_{k+1}+d_k,\qquad
d_k=8\ (M0),\quad d_k=9\ (M1).
\]

This is exactly the asserted floor map and remainder restriction.
Conversely that restriction on positive integers u_k gives positive
odd x_k=36u_k-5 and the appropriate full native word. Discarding
the first letter in the forward direction therefore preserves the
existence question. No escape theorem follows merely from the real
expansion factor 243/128.

## Periodic tails

For a word of m letters put p=243^m,q=128^m,D=p-q.
The individual carries are 251 and 287, both strictly between zero
and 3(243-128). Composition therefore gives 0<C<3D.
The N-fold iterate has numerator

\[
p^N x+C\frac{p^N-q^N}{p-q}.
\]

Multiply the native integrality relation by D. Since p is odd and
q is a power of two, q^N divides Dx+C. Hence

\[
128^{mN}\le Dx+C<243^m(x+3).
\]

For fixed x and word, the positive integer Dx+C cannot be divisible
by arbitrarily high powers of two. This excludes an infinite repeated
word and, by starting at the positive point of a periodic tail, excludes
eventual periodicity. For N>=2 the same inequality yields

\[
7mN<\frac{7}{7-(5/2)\log_2 3}\log_2(x+3).
\]

The factor is about 2.305. No argument forcing an aperiodic path
to contain sufficiently long repetitions is supplied.

## Fixed memory and the missing height bound

For any fixed word w of j letters with total A=7j,T=5j and carry C,
its endpoint Y must satisfy Y=C*2^(-A) modulo 3^T. Conversely, any
sufficiently large positive odd Y in that residue gives the positive
odd source x=(2^A Y-C)/3^T and the full native word w. Backward
induction gives integral intermediates, and oddness of Y makes every
specified valuation exact.

Impose either next-letter source residue 91 or 167 modulo 256 on Y.
The moduli 3^T and 256 are coprime, so each choice has arbitrarily
large positive solutions. The same preceding j-letter word can
therefore be followed by either letter in native integer realizations.
For j=1 the examples are 21083 -> 40027 followed by M0, and
5211 -> 9895 followed by M1, with each displayed arrow one M0.

The last j letters do determine the endpoint modulo 243^j. Under
the additional height guard Y<243^j that residue determines it
exactly. But a hypothetical infinite path satisfies

\[
(243/128)^k(x_0+251/115)-251/115\le x_k
\le(243/128)^k(x_0+287/115)-287/115.
\]

Thus the least sufficient memory length j obeys
j/k -> log(243/128)/log(243)>0. Increasing memory does not imply
eventual periodicity. The remaining problem is integer remainder
escape, not the periodic case proved here.
