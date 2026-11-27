---
name: theory/models_computation/burst_compression/L9941_shortest_direction_supplier/_proof
title: "A transverse area bound and the finite-excess obstruction"
desc: "The full area excludes a bad short integral projection when a shortest direction is good; two coprime divisibilities exclude zero numerator."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# A transverse area bound and the finite-excess obstruction

***

All notation is as in the [statement](_index.md) and L9936. Write
$t=q^{8n}z$, $f=(1-t)\sqrt{1-t^2}$, and use $v_3(0)=\infty$.

## Identify the congruence flag

Every $u$ in the unrestricted projected lattice has $3^\beta\mid B(u)$.
The finite sum $S_j$ has exact valuation $-E_j$, since its last summand has
uniquely largest denominator. In L9936's definition,

$$A_j=\frac{A-S_jB}{q^{C_j}},\qquad
v_3(A_j)\ge\beta-j^2-4j$$

is equivalent to $v_3(A-S_jB)\ge\beta-E_j$. Since
$v_3(S_jB)\ge\beta-E_j$, this is precisely
$v_3(A)\ge\beta-E_j$. Evaluation annihilates the common zero fibre,
so this equivalence also holds after projection. Put $k=\beta-E_j\ge0$.

Choose an integral basis of the unrestricted rank-two lattice $\Gamma$.
For a primitive direction $u\in\mathbb Z^2$, let $h=v_3(A(u))$.
The shortest vector on its line in
$\Gamma(k)=\{x\in\mathbb Z^2:A(x)\equiv0\pmod{3^k}\}$ is exactly

$$\pm3^{\max(0,k-h)}u,$$

with exponent zero for $h=\infty$. Every integral vector on the line is
an integer multiple of $u$, and the displayed power is the least positive
permitted multiplier. This law allows a shortest line to persist while its
representative grows by three at each level; persistence need not be
explained by valuation excess alone.

For example, in the actual pure-ramp quotient at $n=8$ one primitive line
minimizes throughout $1865\le k\le1877$, with
$v_3(A(u))=1871$ and $v_3(B(u))=2732$. From level $1872$ onward its
minimizers are $3u,\ldots,3^6u$. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|evidence reconstructs the quotient and all thirteen exact minima]].

## Transverse distance consumes the full area

Let a planar lattice have area $\Delta$, and let $y$ be a shortest nonzero
vector. Gauss reduction gives $\|y\|^2\le2\Delta/\sqrt3$.
For every nonparallel lattice vector $x$, the determinant of $x,y$ is a
nonzero integer multiple of $\Delta$. Therefore

$$\|x\|\ge\frac{\Delta}{\|y\|}
\ge\sqrt{\frac{\sqrt3}{2}\Delta}.$$

Take L4470's original integral vector $r$ with nonzero evaluation and
$\|r\|_\infty\le B_n$. If it fails TG, its nonzero projection $x$ belongs
to $\Gamma_j$, with $\|x\|\le\sqrt N B_n$. Under the stated area hypothesis,
the preceding inequality forces $x$ to be parallel to $y$. Two parallel
vectors of a lattice are nonzero rational multiples of one another. Their
evaluation pairs have the same valuation ordering. Thus a TG shortest
direction cannot be parallel to this TG-failing $x$. This contradiction
shows that the already integral $r$ satisfies TG. No representative of $y$
is required to be short before projection.

At $j=3n$, L9936's area bound and $E_{3n}\le9n^2+18n$, $8f>1$ give

$$\operatorname{area}(\Gamma_{3n})>
\frac{3^{7n^2+15n+3}}{N}.$$

The counting formula gives $B_n\le N3^{7n^2/3}$, and $N\le3^n$.
The ratio of this lower bound to $(2/\sqrt3)NB_n^2$ is at least

$$\frac{\sqrt3}{2}\,
3^{(7/3)n^2+11n+3}>1.$$

This proves the uniform area hypothesis. L4470's paid margin tends to
infinity, so cofinal TG is consumed by L9933 for one fixed three-integral
rational source and the same infinite word.

## A zero numerator never minimizes

The two-adic series value $F_2(z)$ is a unit: its constant term is one and
every later term is divisible by $2^7$. For a nonzero projected vector
$u$ with $A(u)=0$, rank-two evaluation gives $B(u)\ne0$ and the original
precision gives $2^V\mid B(u)$. Also $3^\beta\mid B(u)$. Thus the ordinary
integer $B(u)$ satisfies $|B(u)|\ge2^V3^\beta$.

The functional $Q(z)$ has Euclidean coefficient norm at most
$(1-t^2)^{-1/2}$. It annihilates the zero fibre, so its norm on the
orthogonal quotient is no larger. Consequently

$$\|u\|\ge2^V3^{\beta-E}\sqrt{1-t^2}.$$

Multiply the short nonzero image from L4470 by $3^k$. This gives a competitor
in $\Gamma_j$ of norm at most $3^k\sqrt N B_n$. The ratio of the preceding
lower bound to this competitor bound is

$$\frac{2^V}{3^EB_n}\,
\frac{3^{E_j}\sqrt{1-t^2}}{\sqrt N}>1.$$

Indeed, L4470 gives $2^V/(3^EB_n)>5\,2^{8n^2+2n}$; also
$t<2/3$, $N\le3^n$, and $E_j\ge0$. These bounds already make the
ratio strictly greater than one. The two coprime divisibilities are both
necessary for this comparison. Thus $A=0$ cannot minimize any of the cuts.

## The remaining bad case and source rigidity

A nonprimitive shortest vector must, by the flag scaling law, have primitive
direction $u$ with $h<k\le\beta\le v_3(B(u))$. It therefore has TG.
A shortest vector failing TG must instead be primitive in $\Gamma$.
The zero-numerator argument excludes $A=0$, while $B=0$ already gives TG.
The remaining case has finite valuations and

$$v_3(A)\ge v_3(B)\ge\beta,\qquad
v_3(A)-(\beta-E_{3n})\ge E_{3n}\ge9n^2+12n.$$

This does not bound such finite excess or prove it impossible. Ordinary
height alone gives no suitable bound: its exponent $E=68n^2+46n$ already
exceeds $\beta$ substantially before paying the vector norm.

For clarity, if $F_2(z)=w$ for a fixed three-integral rational $w$, then at
all sufficiently large orders L4470's short vector has $A=wB$. This follows
by applying the ordinary integer height/divisibility comparison to
$vA-uB$ for $w=u/v$ in lowest terms. Its projection $x$ belongs to every
cut. If $\operatorname{area}(\Gamma_j)>NB_n^2$, every shortest vector
$y$ is parallel to $x$: otherwise
$\operatorname{area}(\Gamma_j)\le\|x\|\|y\|\le\|x\|^2\le NB_n^2$.
Thus the source hypothesis forces the same bad shortest line throughout
this area range. The area inequality is essential to this deduction.

All of these arguments use the original integral kernel and its full image
index. Real norms bound finite rational forms; they do not identify real
and two-adic series values. Quinary prices fail the paid comparison, and
signed cycles remain controls. No arbitrary-no33 or actual-H2 reduction
is provided.
