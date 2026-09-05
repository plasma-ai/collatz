---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import/evidence/DERIVATION
title: Exact derivation and translation
desc: The boxed exact finite tail-minimum bound and the two-part obstruction to the asymptotic instantiation.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Exact derivation and translation

Source: the staged PDF, converted to `source.txt`.  Definition 1.1 is at
`source.txt:70`; Theorem 4.2 and its proof are at `source.txt:525`.

For the shortcut map, a length-\(j\) parity window with \(q\) odd terms has

\[
T^j(n)=Cn+E,\qquad C=\frac{3^q}{2^j},\qquad
1+\frac{E}{Cn}=\prod_{i=0}^{q-1}\left(1+\frac1{3m_i}\right),
\]

where \(m_i\) are its odd terms.  Thus this is the corpus's ordinary
shortcut-clock multiplicative coefficient and positive affine carry; it is
not naturally a single hop \((d,g,m)\) datum.  A translation to the anchor
vocabulary must aggregate all anchor depths and gaps spanning the window.
The only `pd` datum probed here is the endpoint diagnostic
\(v_2(x+1)\le3\); it is not part of the published theorem.

The paper's exact bracket is

\[
1-C=\frac{2^j-3^q}{2^j}
\le \frac En
\le \frac{(3+h^{-1})^q-3^q}{2^j}
=C\left(\left(1+\frac1{3h}\right)^q-1\right),
\]

where \(h\) is the harmonic mean of \(m_0,\ldots,m_{q-1}\).

Now assume \(n\) is a tail minimum, so every later odd term in the window is
at least \(n\) and hence \(h\ge n\).  If \(C<1\), comparison of the two ends
of the bracket gives, with no asymptotics,

\[
1-C\le C\left(\left(1+\frac1{3h}\right)^q-1\right)
\quad\Longrightarrow\quad
1\le C\left(1+\frac1{3h}\right)^q
\le C\left(1+\frac1{3n}\right)^q .
\]

Equivalently,

\[
C\ge\left(1+\frac1{3n}\right)^{-q}.
\]

Taking the monotone natural logarithm yields

\[
0<j\log2-q\log3
\le q\log\left(1+\frac1{3n}\right)
\le \frac q{3n}.
\]

If \(C\ge1\), the left-hand deficit is nonpositive.  Therefore the uniform
finite statement for every \(j\ge1\) is

\[
\boxed{\max(0,j\log2-q\log3)
\le q\log(1+1/(3n))\le q/(3n).}
\]

This is the exact tail-minimum pinch.  Calling it "`o(1)` as \(n\to\infty\)"
requires the additional relation \(q=o(n)\); neither Theorem 4.2 nor
tail-minimality supplies that relation.  The finite bound is meaningful
without that asymptotic gloss.

## The claimed L326 upgrade does not enter

L326(ii), read live from `collatz/lemmas.md`, states

\[
\sum_{i<p}\frac1{x_i}
<\frac{1581}{1000}+\frac25\log(3p-2).
\]

At a tail minimum the elementary bound is instead
\(\sum_{i<q}1/x_i\le q/n\).  L326's displayed right side is independent of
\(n\) and grows with \(q\); it is not a uniform improvement.  Already
\(q=1,n=41\) gives

\[
\frac{1581}{1000}>\frac1{41}
\quad\text{because}\quad 1581\cdot41>1000.
\]

More decisively, the exact implication above contains no use of L326 at all.
Deleting L326 therefore cannot break it.  The docket's required drop-L326
mutation control fails.  This kills the *upgrade/load-bearing
instantiation*, not the published bracket or the finite tail-minimum
specialization.
