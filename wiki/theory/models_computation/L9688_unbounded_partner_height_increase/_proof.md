---
name: theory/models_computation/L9688_unbounded_partner_height_increase/_proof
title: "Proof of L9688"
desc: "Two affine fixed points, irrational balance and explicit complete heights give the unbounded family and its fixed-floor consequence."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T06:46:00Z
---

# Proof of L9688

***

Use the blocks and maps from
[[theory/models_computation/L9687_global_peak_pq_descent/_index|L9687's exact global-height constructor]].
Put

$$
f=\frac{211}{13},\quad g=-\frac{3443}{139},\quad
a=\left(\frac{243}{256}\right)^p,\quad
b=\left(\frac{2187}{2048}\right)^q.
$$

Suppose $ab<1$. In the grouped P/Q word, let $U$ be the cut before
$P^p$ and $V$ the cut after it. Solving $U=H^q(F^p(U))$ yields

$$
U=f+\frac{(b-1)(f-g)}{1-ab},\qquad
V=f+\frac{a(b-1)(f-g)}{1-ab}.
$$

All cuts lie in $[V,U]$, with $V>f$. The W/G cuts are $2u-3$.
Both words have the positive rational periodic points supplied by their
positive numerators over $D=2^E-3^n>0$. Their exact native valuations
follow from the cyclic numerator recurrence. Their complete heights are

$$
M_{WG}=\frac{81U-79}{8},\qquad
M_{PQ}=\frac{243U+211}{16},\qquad
M_{PQ}-M_{WG}=\frac{81U+369}{16}>0.
$$

Let $\alpha=\log(256/243)>0$ and $\beta=\log(2187/2048)>0$.
Their ratio is irrational. An equality $p\alpha=q\beta$ with positive
integers would imply $2^{8p+11q}=3^{5p+7q}$, impossible by unique
factorization. By density of irrational rotations, choose unbounded q
with the fractional part of $q\beta/\alpha$ approaching 1 from below,
and put $p=\lceil q\beta/\alpha\rceil$. Then

$$
\delta=p\alpha-q\beta\longrightarrow0^+,
\quad ab=e^{-\delta}\longrightarrow1^-,
\quad a\longrightarrow0,
\quad b\longrightarrow\infty.
$$

Consequently

$$
V-f=\frac{(ab-a)(f-g)}{1-ab}\longrightarrow\infty.
$$

Each internal label of the four fixed blocks is an affine function of its
cut with positive slope. There are only finitely many such functions, so
both cycles' minima tend to infinity. Also $U\to\infty$, making the
height ratio tend to $3/2$. The equality
$E\log2-n\log3=\delta$ gives $E/n\to\log_2 3$ from above.
Both block exponent ratios are below 2, hence $2^E<4^n$ throughout.

Here is the exact fixed-floor consequence. For a positive prefix of k
exponents and total A, let $r$ be its odd native input residue in
$[1,2^{A+1})$. A positive ordinary nonterminal cycle label in that cylinder
must obey $x\geq r$ when $r>1$, and $x\geq1+2^{A+1}$ when $r=1$.
These are only necessary real inequalities, not integrality assertions.
All exponents in both constructed cycles are at most 4. Thus for every
prefix of length at most a fixed K, either required floor is at most
$2^{4K+1}+1$. Eventually the minimum of both cycles exceeds this bound.
Every phase then satisfies every stated fixed-prefix floor, despite the
strict height increase. Rational native congruences remain exact; no
ordinary integer source is supplied.
