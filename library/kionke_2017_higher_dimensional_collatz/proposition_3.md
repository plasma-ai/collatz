---
name: kionke_2017_higher_dimensional_collatz/proposition_3
title: "Proposition 3: density-one stopping with widespread divergence"
desc: |
  An explicit two-parameter family on Z^2 has lower divergent density at
  least 1 - arccos((1 + (bd)^(-2))^(-1/2))/pi; for d >= 3 its finite-stopping
  set also has density one. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-04T00:15:10Z
updated: 2026-11-04T00:15:10Z
---

# Proposition 3: density-one stopping with widespread divergence

[[kionke_2017_higher_dimensional_collatz/_index|Source digest]]

***

## Statement and family

Use the Euclidean norm on \(\mathbb R^2\). Let \(d\ge2\) and
\(b\ge1\) be integers. For \(0\le i,j<d\), define

\[
m_{i,j}=\begin{cases}
1,&i=j=0,\\
d-1,&0<\max(i,j)<d-1,\\
d+1,&\max(i,j)=d-1,
\end{cases}
\]

and

\[
r_{i,j}=\begin{cases}
(0,0),&i=j=0,\\
(i,j+bdi),&0<\max(i,j)<d-1,\\
(1,(b+1)d-j),&i=d-1,\\
(d-i,bd(d-i)+1),&j=d-1.
\end{cases}
\]

The last two formulas agree at \(i=j=d-1\). The map of Section 4,
pages 9–10, is

\[
T(x)=\frac{m_{i,j}x+r_{i,j}}d
\qquad\bigl(x\equiv(i,j)\pmod{d\mathbb Z^2}\bigr).
\]

**Proposition 3** (page 10) states

\[
\underline\delta(\operatorname{Div}(T))\ge
1-\frac{\arccos\bigl((1+(bd)^{-2})^{-1/2}\bigr)}\pi.
\]

This lower bound tends to one as \(bd\to\infty\). For every
\(d\ge3\), the same map also satisfies
\(\delta(\operatorname{Stop}(T))=1\), with stopping as defined on the
[[kionke_2017_higher_dimensional_collatz/theorem_3|Theorem 3 page]].
Both densities count starts in expanding Euclidean lattice balls.

## Proof pointer and use

**Read status: claims checked; proof not verified.** The parameter ranges,
branch formulas and conclusion were checked on pages 9–10. The proof on
page 10 uses \(\gcd(d,d\pm1)=1\), the product bound
\((d+1)^{2d-1}(d-1)^{d^2-2d}<d^{d^2}\) for \(d\ge3\), and
[[kionke_2017_higher_dimensional_collatz/theorem_3|Theorem 3]]. The lines
spanned by \((1,bd)\) and \((0,1)\) enclose the shift cone and are
separating; the complementary invariant regions give the divergence
estimate by their angles.

For any prescribed positive error, one can fix \(d=3\) and increase
\(b\) to obtain the two density conclusions simultaneously. Thus
density-one finite stopping alone does not imply eventual periodicity
for this class of lattice maps. This is a prospective comparison for
[[../wiki/theory/g2_divergence/_index|the divergence chapter]]; any
obstruction to an ordinary Collatz argument must match that argument's
additional hypotheses. The displayed family is not the ordinary
one-dimensional map.
