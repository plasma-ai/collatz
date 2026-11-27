---
name: theory/g2_divergence/L4885_escaping_carry_inward_mass/_proof
title: "The exact inward product and its scope"
desc: "A positive product tending to zero must spend infinite inward correction; ordinary controls delimit proposed source budgets."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# The exact inward product and its scope

***

Use the [statement's notation](_index.md), writing primes for the next
clock. The exact half-source transition, with \(a'=a+f-e\), gives

\[
E'=AE+\eta,\qquad A=3^f/2,\qquad
\eta=\frac{(1-f)-3^{a'}(1-e)}2.
\]

For \(c\ne0\), division by \(AE\) simplifies to

\[
\frac{E'}{AE}=1+\frac{J}{c},\qquad
J=q(1-f)-p(1-e). \tag{1}
\]

For the first summand the factor \(3^f\) disappears when \(f=0\),
and for the second \(3^{a'-f}=3^{a-e}\) becomes \(3^a\) when
\(e=0\). This proves (1) without approximating its coefficients.
The four actual parity cases are

| \((f,e)\) | \(00\) | \(01\) | \(10\) | \(11\) |
| --- | --- | --- | --- | --- |
| \(J\) | \(q-p\) | \(q\) | \(-p\) | \(0\) |

In particular \(|J|\leq3^K\). Since \(|c_t|\to\infty\), choose
\(T\) with \(|J_t/c_t|\leq1/2\) for all \(t\geq T\).
The factors in (1) are then positive, so the carry sign stabilizes.
As \(G'=AG\), exact multiplication yields

\[
\frac{E_N/G_N}{E_T/G_T}
=\prod_{t=T}^{N-1}\left(1+\frac{J_t}{c_t}\right). \tag{2}
\]

L4880 supplies \(E_N/G_N\to\Delta=0\). The left side of (2)
therefore tends to zero through positive values. For \(|u|\leq1/2\),
\(\log(1+u)\geq-2\max(0,-u)\). If the total inward correction
were finite, the logarithms of (2) would have a common finite lower
bound, contradicting convergence of the product to zero. Thus

\[
\sum_{t\geq T}\max(0,-J_t/c_t)=\infty.
\]

Since \(\max(0,-J_t/c_t)\leq3^K/|c_t|\), the reciprocal
carry sum diverges too. No convergence of the positive part or of a
quadratic error series has been assumed.

For eventually positive carry, the inward events are \(10\), with
weight \(p/c\), and \(00\) with \(a>0\), with weight \((p-q)/c\).
For eventually negative carry they are \(01\), with weight
\(q/|c|\), and \(00\) with \(a<0\), with weight \((q-p)/|c|\).
These are events on the fixed actual words, not available choices of
the next bit. Common odd steps contribute zero.

## Source-budget controls

A charge of every inward event to a new nonzero binary source digit is
false. On the ordinary source \(n=5535\), at paired clock \(t=20\),

\[
(X,Y,a,c)=(113642,12635,2,-81),\quad(f,e)=(0,1),\quad J/c=-1/81.
\]

All thirteen source bits are already fixed, and the full input prefix
minimum is still \(5535\). A cumulative budget must pay zero-lift
events as well. This finite control does not refute a finite total
budget on an escaping divergent pair.

Escape also matters. The ordinary \(n=11\) pair reaches
\((X,Y,a,c)=(1,2,0,-1)\) at \(t=9\). It alternates with
\((2,1,1,-3)\). The two factors have \(J/c=1,-1/3\), so every
cycle contributes inward mass \(1/3\), although the carry is bounded.
Consequently an unrestricted finite inward budget is false.

The product lemma itself works for positive-multiplier affine recurrences;
it is not a sign-sensitive exclusion of \(3x-1\) or \(5x+1\).
Its ordinary content here is the two-source completion premise and the
fact that the tested words belong to one fixed original. The missing
source-budget theorem must supply additional arithmetic; generic carry
algebra does not provide it.
