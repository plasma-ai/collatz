---
name: theory/g1_tower/L3205_logarithmic_plateau_exclusion/_proof
desc: "Author-recorded proof of two specified logarithmic-depth formal H1 words, including one with shallow bursts, have no positive integer realizer."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# theory/g1_tower/L3205_logarithmic_plateau_exclusion/_proof

***

Write $d(t)$ for the number of successive odd letters starting at time
$t$, and call $t$ a pd time when $3d(t)-2t$ attains the future maximum
from $t$ onward. This is the positional definition; it does not presume an
integer realization. Between deep anchors let $G_i$ denote the complete gap
after the depth-$d_i$ run, including shallow odd letters, and put
$Q_i=3d_{i+1}-2G_i$.

For the first word $G_i=1$ and $Q_i=3d_{i+1}-2<5d_i$.
For the second $G_i=1+2b_i$, and
$\lceil\sqrt{d_i}\rceil\le Q_i\le\lceil\sqrt{d_i}\rceil+3<5d_i$.
Deep-anchor scores therefore strictly decrease. Every shallow depth-one
score lies below the next deep score because $Q_i>1$. Within the deep run
the remaining depth $r$ is pd exactly when $5r\ge Q_i$. Thus the least
pd depth in each deep run is $\lceil Q_i/5\rceil$, tending to infinity.

At $I=2^k-1$, $k\ge2$, a constant-depth plateau starts. Its first $L=I$ blocks
are copies of a single word $V$; leave the last plateau block, whose next
depth changes, unused. Let $p$ be the number of odd letters of $V$ and $O$
the number before it. In both cases $O\le Ip$. For the burst word this
uses monotonicity of the integer bounds for $b_i$: at depth $d-1$ the
largest possible odd count is no greater than the new count at depth $d$,
since consecutive ceiling square roots differ by at most one.

Put $\alpha=\log_2 3<8/5$. The full prefix length $T$ is at least $O$.
Consequently the exponent in L3204 satisfies

$$H-\alpha(O+p)\ge Ip-(\alpha-1)O-\alpha p
\ge((2-\alpha)I-\alpha)p\longrightarrow\infty.$$

Each period has multiplier greater than one. More strongly, in the first
word $3^{d_i}/2^{d_i+1}>2$. In the burst word $b_i<3d_i/4$, so

$$\frac{3^{d_i+b_i}}{2^{d_i+2b_i+1}}
>2^{d_i/8-1}\ge2,$$

using $3^2>2^3$ and $d_i\ge16$. Inside each block the cumulative
multiplier never falls below its value at the block's start: the initial
odd run raises it, and the later $10$ pairs decrease it only to an endpoint
still above that start. If $A_t=3^{\#1}/2^t$, this gives $A_t\ge2^i$
inside block $i$. An even letter at time $t$ contributes exactly $1/A_t$
to the nonnegative real carry $f(2/3)$. Hence

$$f(2/3)\le\sum_i e_i2^{-i}\le2\quad\hbox{or}\quad55/2,$$

respectively; for the second bound use $e_i\le1+3(16+i)/4$.
The actual word agrees with the periodic continuation for at least two
complete periods, so their carry coefficients agree through degree $O+p$.
If one positive integer $M$ realized the entire word, every nonzero form
constructed in L3204 would have gain at most $M+1+f(2/3)$. Indeed,
$|P(\theta)|\le D_n(P)/3^n$ and
$|B(\theta)|\le D_n(P)f(\theta)/3^n$ for the polynomial convolution
truncation, while a nonzero integer multiple of $2^H$ has magnitude at
least $2^H$. The bound is at most $M+3$ or $M+29$. This contradicts
the divergent gain just proved. Every form is evaluated at the same $M$.

The first specified word is also covered by the fixed-term argument in
L3160; this proof uses the explicit periodic form. The burst extension
keeps the entire original prefix and every shallow letter.
