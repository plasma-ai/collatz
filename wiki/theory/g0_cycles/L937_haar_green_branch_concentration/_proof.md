---
name: theory/g0_cycles/L937_haar_green_branch_concentration/_proof
desc: |
  Haar integration pays every time tail by the exact mean factor.
  First arrivals at the negative fixed point then bound the full
  Green complement; rational pullback poles explain the missing
  pointwise integer transfer.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L937_haar_green_branch_concentration/_proof

***

Use the notation on the
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|claim card]].
All integrals and conditional means below use normalized Haar measure
on $\mathbb Z_3$ or its indicated cylinder. Infinite sums are
nonnegative, so Tonelli's theorem applies.

## The exact Green conditional mean

For each $a\ge1$, the domain $2^a x=1\bmod3$ has measure $1/3$,
and its affine map $R_a(x)=(2^a x-1)/3$ sends normalized restricted
Haar measure to Haar measure. Therefore

\[
 \int T_s f=\frac13\sum_{a\ge1}(3/2^a)^s\int f
 =\gamma\int f.                                         \tag{1}
\]

The function $\ln(2^s-1)-(s-1)\ln3$ has negative second
derivative and equals zero at $s=1,2$. It is positive between them.
Thus $0<\gamma<1$, $\int F_m=\gamma^m$, and

\[
 \int V=\frac1{1-\gamma}<\infty.                         \tag{2}
\]

For fixed $m$, admissibility depends only on $x\bmod3^m$,
so $F_m$ is constant on each such cylinder. The infinite exponent
sums converge uniformly at each fixed depth, since the unrestricted
sum of all word weights is finite.

Fix a cylinder $x+3^t\mathbb Z_3$. For each admissible length-$t$
word, its inverse affine map sends normalized measure on this
cylinder to Haar measure on $\mathbb Z_3$: its linear coefficient is
$2^A/3^t$, with $2^A$ a unit. Applying (1) to the remaining $k$
steps and summing all length-$t$ words gives

\[
 \mathbb E[F_{t+k}\mid x+3^t\mathbb Z_3]=F_t(x)\gamma^k.
\]

This includes every exponent and every later time. Summing in $k$
proves

\[
 \mathbb E[V\mid x+3^t\mathbb Z_3]
 =\sum_{j=0}^{t-1}F_j(x)+\frac{F_t(x)}{1-\gamma}.          \tag{3}
\]

## First arrivals and the complete Green complement

Put $b=2^{-s}$. As in
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]],
consider $U_-(z)=(3z-1)/2^{v_2(3z-1)}$ on positive odd integers.
It fixes one with exponent one. Let $g_0=1$, and for $j\ge1$ sum
$b^{A_j-j}$ over all sources whose first hit of one is at time $j$.
Only sources which actually hit one enter this definition.

All preterminal values are at least three. The literal telescope gives

\[
 b^{A_j-j}
 =(2/3)^{sj}z^{-s}
   \prod_{i<j}\left(\frac{3U_-^i(z)}{3U_-^i(z)-1}\right)^s
 \le \rho^j z^{-s}.
\]

A source has one forward path, and
$\sum_{z\ge3,\ z\text{ odd}}z^{-s}\le1/(2(s-1))=C$. Hence

\[
 0\le g_j\le C\rho^j,\qquad
 F_j(-1)=w^j B_j,\qquad B_j=\sum_{i=0}^j g_i\ge1.         \tag{4}
\]

The last equality includes every possible initial inverse self-loop.
It is a finite-horizon identity, not yet a Green branch estimate.

Now use (3). The exponent-one map sends $C_t=-1+3^t\mathbb Z_3$
to $C_{t-1}$, and its weight is $w$. Therefore

\[
 \begin{aligned}
 A_t&=\sum_{j=0}^{t-1}w^j B_j+\frac{w^t B_t}{1-\gamma},\\
 D_t&=A_t-w A_{t-1}\\
    &=1+\sum_{j=1}^{t-1}w^j g_j+\frac{w^t g_t}{1-\gamma}.
 \end{aligned}                                         \tag{5}
\]

Here $A_0=1/(1-\gamma)$. Equation (5) is about the full Green
complement. There is no omitted time tail. Pointwise the complement
can equivalently be defined as the empty-path mass plus all incoming
branches other than exponent one, avoiding subtraction of infinities
on the null set where a Green value is infinite.

Since $h=w\rho>1$, (4)--(5) give

\[
 A_t\ge\frac{w^t}{1-\gamma},\qquad
 D_t\le1+C h^t\left(\frac1{h-1}+\frac1{1-\gamma}\right).
\]

Dividing proves the stated bound

\[
 \frac{D_t}{A_t}\le(1-\gamma)w^{-t}
   +C\left(1+\frac{1-\gamma}{h-1}\right)\rho^t
 \longrightarrow0.                                    \tag{6}
\]

Weighting the conditional Haar law by $V/A_t$ makes the mean of the
exponent-one branch fraction exactly $1-D_t/A_t$. Thus a common
upper bound $\kappa<1$ for that fraction cannot hold Haar-almost
everywhere. More directly, if it held almost everywhere on $C_t$,
then $D_t\ge(1-\kappa)A_t$, contradicting (6) for large $t$.
By (2) the values of $V$ are finite almost everywhere, so the
violating set can be restricted to finite Green values.

For a concrete adequate threshold, at $s=3/2$ rational square
comparisons give

\[
 w>\frac95,\qquad \gamma>\frac9{10},\qquad
 h>\frac{19}{16},\qquad \rho<\frac{13}{20},\qquad C=1.
\]

Consequently at $t=32$,

\[
 \frac{D_{32}}{A_{32}}
 <\frac1{10}\left(\frac59\right)^{32}
   +\frac{23}{15}\left(\frac{13}{20}\right)^{32}
 <\frac1{400001}.                                      \tag{7}
\]

These are exact rational bounds checked by the evidence. The
Green-weighted mean branch fraction exceeds $400000/400001$,
which is greater than $\exp(-1/400000)$ by $e^x>1+x$.
Thus even the adequate threshold fails on a positive-Haar-measure
set at this surviving base exponent. No positive integer is singled
out by this conclusion.

## Dense poles and the integer boundary

At $x=-1$, the all-one inverse word has weight $w^m$ for every
$m$, so $V(-1)=\infty$. For each $a\ge1$ put $x_a=-2^{1-a}$.
Then $R_a(x_a)=-1$, and a positive weighted copy of $V(-1)$ is
one branch of $V(x_a)$. Thus $V(x_a)=\infty$.

The powers of two have order $2\cdot3^{t-1}$ modulo $3^t$.
One elementary proof starts from $v_3(2^2-1)=1$ and uses
$v_3(y^3-1)=v_3(y-1)+1$ for $y=1\bmod3$; this gives the
order inductively. Hence the residues $-2^{1-a}$ run through
all units modulo $3^t$. These poles are dense in the units.
Moreover each $F_m$ is locally constant, and $F_m(x_a)$ is
unbounded in $m$ at a pole. Thus $V$ is essentially unbounded
in every unit cylinder, not merely infinite at a countable list
whose values could be discarded.

On positive odd integers the same admissibility tests and weights
are precisely those of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]],
so $V$ is finite at all those points. Haar-almost-everywhere
inequalities, mean estimates, and continuity therefore cannot
silently supply the required pointwise integer estimate. In
particular, the positive-measure conclusion above is not an
integer counterexample.
