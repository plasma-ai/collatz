---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/fourbits
title: "Binary expansion in blocks of four"
desc: |
  Splitting into sixteen fibers reduces the expansion estimate to
  155 pairs of histograms and a variance comparison under tilting.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Binary expansion in blocks of four

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Let $A\subseteq\mathbb Z/2^m\mathbb Z$ have density $x$ and let $u$
be odd. Consider the ordered shifts
$$
 T_{m,r}=\left\{u\sum_{i=1}^k 3^{1-i}2^{b_i}:
       0\le k\le r,\quad 0\le b_1<\cdots<b_k<m\right\}
$$
where inverses are taken modulo $2^m$. These are the available low
moves up to a common translation in the [variable row](sweep.md)
when a header certifies $r$ marks.

Define $z_0=2$, $z_{j+1}=z_j^2/(z_j-1)$, and
$$
  V_m=\tfrac7{10}z_{\lfloor m/4\rfloor}.
$$
Let $P_V$ be the distribution function of the sum of a centered normal
of **variance** $V$ and an independent Laplace variable with density
$(\ln 2)2^{-|s|}/2$. For $r\ge1$ put $R_r=r-.66$, and put $R_0=0$.

**Claim.** The density of $A+T_{m,r}$ is at least
$$
        P_{V_m}\left(P_{V_m}^{-1}(x)+R_r\right).                 \tag{1}
$$
Extend this expression continuously to $x=0,1$. It is concave, so it
can replace the binomial column for the corresponding radius in a row
policy. Its main advantage is for capped comparisons at large $m$.
The variance $V_m$ grows as $.175m+O(\log(m+2))$. The ordinary
binomial column remains useful for very small densities.

Use all 16 displacements
modulo 16 and reduce the comparison of arbitrary fiber sizes to 155
pairs of histograms. Laplace smoothing permits the use of intermediate
histograms. The [finite check](evidence/util/histograms.py) uses only integer arithmetic.

## Comparing distribution functions

For a distribution function $P$ with positive density write
$J_P(x,a)=P(P^{-1}(x)+a)$. For $a\ge0$ it is concave in $x$ when
the density $p$ is log concave, since $p(t+a)/p(t)$ decreases with $t$.
If $J_P\ge J_Q$ for all $x,a\ge0$ in their domains, call $P$ less
dispersed than $Q$. Equivalently $P(t)-Q(t+c)$ has at most one change
of sign, from negative to positive, for every $c$. Indeed
$Q^{-1}(P(t))-t$ is then nondecreasing, and conversely.

Adding the same independent noise with positive log-concave density
preserves this order. To see this, convolve each difference with that
density $k$. For $s'>s$, $k(s'-t)/k(s-t)$ increases with $t$, so the
convolution at $s'$ is nonnegative if it was nonnegative at $s$.
Also adding arbitrary independent noise to a law with log-concave
density increases dispersion, by Jensen applied to $J_P(\cdot,a)$.

The density $p_V$ of $P_V$ is strictly log concave and satisfies
$1/2\le p_V(t+1)/p_V(t)\le2$. The ratio bounds follow by integrating
the same inequalities for the Laplace density. For strictness write
$p_V(t+c)/p_V(t)$ as the conditional mean of
$\exp(-cY/V-c^2/(2V))$ for $c>0$, where the conditional density of
$Y$ is proportional to $\exp(-Y^2/(2V))2^{-|t-Y|}$. As $t$ increases,
the likelihood ratio is nondecreasing in $Y$ and nonconstant, so that
mean strictly decreases. This also proves the concavity asserted in
(1).

Here is the variance comparison used below. If a finite random
variable $U$ has variance at most $v$ under **every** exponential
tilt of its law, and $V>v$, then
$$
             P_V+U \quad\text{is less dispersed than}\quad
             P_{V^2/(V-v)}.                                    \tag{2}
$$
The notation on the left denotes addition of an independent $U$.
First omit the Laplace noise. For the density $f$ of the normal plus
$U$, differentiation gives
$$
    (\ln f)''(t)=-1/V+\operatorname{Var}_t(U)/V^2,
$$
where the weights are proportional to the original masses times
$\exp(tU/V-U^2/(2V))$. This variance is still at most $v$.
Choose the pure exponential tilt with the same mean, which exists by
continuity unless $U$ is constant. The ratio of the new masses to
these masses is log concave in the location. Their difference is
positive on at most one interval. Multiply it by a monic quadratic
with roots at the ends of that interval and sum. The constant and
linear terms cancel, so the new second moment cannot have increased.

Thus $(\ln f)''\le-1/W$ with $W=V^2/(V-v)$. Let $I=f\circ F^{-1}$
for its distribution function $F$, and let $I_0$ be the same function
for the centered normal of variance $W$. Both extend by zero at 0
and 1. We have $I''\le-1/(WI)$ and $I_0''=-1/(WI_0)$. An interior
negative minimum of $I-I_0$ is impossible, giving $I\ge I_0$.
Integrating the reciprocal inequality for derivatives of quantiles
proves the dispersion comparison. Restore the Laplace noise by the
convolution observation. This proves (2).

## Small numbers of marks

For $r=0$ use the identity move. Split a width $m+1$ set into its
two low-bit fibers with densities
$x_i=P_{W_m}(t_i)$, where $W_m=z_m/4$. The induction claim here is
the auxiliary bound $J_{P_{W_m}}(x,r)$ at width $m$ for every integer
$r\ge0$. For $r\ge1$ matching the bit costs zero and changing it
costs one, with an odd multiplier and a fixed carry on the remaining
coordinates. Thus the output at bit $i$ has density at least
$P_{W_m}(s_i+r)$, with $s_i=\max(t_i,t_{1-i}-1)$. The cases of
two empty fibers or one full fiber are immediate. Otherwise the
$s_i$ are finite, $s_i\ge t_i$ and $|s_0-s_1|\le1$. Apply (2) to
the uniform law on $-s_0,-s_1$, whose variance under any tilt is
at most $1/4$. This gives the induction claim since
$W_{m+1}=W_m^2/(W_m-1/4)$. The width-zero case is immediate.

The increments $z_{j+1}-z_j=1+1/(z_j-1)$ decrease with $j$, and
$z_3<4z_0$. Hence $z_{4j+3}\le4z_j$ by induction, so
$V_m\ge.7W_m$. For $1\le r\le4$ let $c=(r-.66)/r$.
We have $c^2\le.835^2<.7$. Scaling the law $P_{W_m}$ by $c$
gives the same profile with shift $cr$. This scaled law can be
broadened to $P_{V_m}$ by independent noise. For the normal part add
the missing variance. For the Laplace part add zero with probability
$c^2$ and a fresh Laplace variable otherwise, as follows immediately
from the characteristic function $\lambda^2/(\lambda^2+t^2)$ with
$\lambda=\ln2$. Jensen now gives (1) for these radii. At width
$m<4$ and $r\ge5$ every displacement is available, since the first
differing mark gives different sums modulo $2^m$.

## The four-bit step

Suppose (1) holds at width $m$. To prove it at $m+4$ with $r\ge5$,
write $P=P_{V_m}$ and $R=r-.66>4$. Split the set by the low four
bits. Relabel these 16 indices by multiplication by $u^{-1}$.
The minimum costs $k_j$ of the displacements $j=0,\ldots,15$ are
$$
       (0,1,1,4,1,3,3,2,1,2,2,3,2,2,2,3).
$$
There is exactly one subset of the four positions for each
displacement. After choosing it, the carry gives a fixed translation
and the remaining marks have first coefficient $u3^{-k_j}$.
The remaining radius $r-k_j$ is at least one.

Write $P(t_i)$ for the input densities and take
$e_j=\max_i(t_i-k_{j-i})$, using indices modulo 16. The output
density on fiber $j$ is at least $P(e_j+R)$ by induction.
At fixed mean input density $0<x<1$, minimize
$\sum_j P(e_j+R)$ over the $t_i$. A minimum exists by compactness in
the fiber densities. It is below 16 by the constant input, so
$t_{\max}=\max_i t_i$ is finite. Every minimizer has
$$
       t_i=\min_j(e_j+k_{j-i}).                                 \tag{3}
$$
Otherwise increase $t_i$ to this minimum, leaving all $e_j$ unchanged,
then translate all heights down to restore $x$, strictly decreasing
the objective. This also handles any initially empty input fibers.
Consequently all $t_i,e_j$ lie in $[t_{\max}-4,t_{\max}]$.

Form the bipartite graph of tight pairs $e_j=t_i-k_{j-i}$.
It is connected. Otherwise translate the heights of one connected
component together by a small amount. All strict inequalities persist
for sufficiently small translations. As a function of this component's
input mass, the derivative of its output mass is
$$
  \frac{\sum_{j\text{ in component}}p_{V_m}(e_j+R)}
       {\sum_{i\text{ in component}}p_{V_m}(t_i)} .
$$
It strictly decreases as the translation increases. Indeed every
$e_j+R$ is strictly greater than every $t_i$, and the density is
strictly log concave. Both sides of every component are nonempty by
(3) and the defining maximum. Varying two components with fixed total
mass contradicts minimality by strict concavity.

Thus all heights lie on a common translate of the integers. Translate
the index of a highest input to zero. Subtract $t=t_{\max}-4$ from
all heights to leave integers in $[0,4]$. Let $a_l,b_l$ count the input
and output heights equal to $l$ respectively. The finite comparison
below gives a probability vector $c$ on these five levels with
$$
 \frac1{16}\sum_l a_l P(s+l)
 \le \sum_l c_l P(s+l)
 \le \frac1{16}\sum_l b_l P(s+l) \qquad(s\in\mathbb R),            \tag{4}
$$
and variance at most $.7$ under every exponential tilt. Take $U$
with $\Pr(U=-l)=c_l$, which has the same variance property.
Apply (4) at $s=t$ for inputs and $s=t+R$ for outputs. The resulting
mean output is at least $J_{P_{V_m}+U}(x,R)$. By (2) this is at least
$J_{P_{V_{m+4}}}(x,R)$, since $V_{m+4}=V_m^2/(V_m-.7)$.
This proves (1).

## The finite comparison

Starting with height 4 at input index zero and all other heights
zero, the script enumerates every choice of the next height from
0 through 4. Only the output vector of running maxima needs to be
retained. The calculation gives 58662 distinct output vectors.
Restoring the input by (3) leaves 155 histogram pairs. Each pair
admits a witness $c$ with denominator 64.

For either inequality in (4) take $d_l$ to be the scaled coefficients
on the right minus those on the left. They sum to zero. The
difference is
$$
 \sum_{j=1}^4\left(\sum_{l\ge j}d_l\right)
              (P(s+j)-P(s+j-1)).
$$
The four positive interval masses have successive ratios in $[1/2,2]$.
The test minimizes the expression for all such ratios by working
backwards, multiplying the accumulated suffix by $1/2$ if positive
and by 2 if negative. It clears the denominators along the way.

Finally put $C_i=64c_i$. For any $z>0$ the required variance bound
under masses proportional to $C_i z^i$ is equivalent to
$$
  7\left(\sum_i C_i z^i\right)^2
     -10\sum_{i<j}C_i C_j(i-j)^2 z^{i+j}\ge0.
$$
Substitute $z=u/(1-u)$ and multiply by $(1-u)^8$. The code checks
nonnegative Bernstein coefficients of this polynomial, subdividing
at midpoints as necessary. All integer checks are independent of the
choice of the radius and of the sweep clocks. This result has not been
formalized in Lean.

## Applying the bound to capped rows

Rows 106 through 121 of [the policy table](evidence/assets/variance.txt) are the 16 rows with $h=132$,
$q=22$, $r=14$, $m=d-h$. The weight on $q=22$ is one and every
other weight is zero. The [ordinary header](evidence/assets/headers.txt)
allows all these low moves. Shorter durations work by lifting the
input set to all extensions of its low bits and reducing each move
modulo the shorter power of two, as in the
[variable row](sweep.md).
The reference here is always the one at the nominal width.

For instance, the certified exponent at $d=532,K=13$ is $.530$.
The [policy checker](evidence/util/gaussian.py) verifies
$$
 J_{P_{V_m}}(x,13.34)\ge \min(x^{1-\beta},x2^{\beta K})
 \qquad (0\le x\le1).
$$
It suffices to check the power for $x\ge2^{-K}$, by concavity
and the endpoint zero. The recurrence for $z_j$ is monotone on
$[2,\infty)$ and is rounded up on a grid of step $2^{-40}$.
Using a larger normal variance is valid by Jensen, or equivalently
by adding independent normal noise.

Write $\Phi$ for the standard normal distribution function,
$\lambda=\ln 2$, $s=\sqrt V$, $u=t/s$, $w=\lambda s$. Splitting
the convolution at zero and completing the square gives
$$
 P_V(t)=\Phi(u)+\frac12 e^{w^2/2}
 \left(e^{\lambda t}\Phi(-w-u)-e^{-\lambda t}\Phi(u-w)\right).
$$
For grid values of $t$ the test rounds $P_V(t)$ up and $P_V(t+13.34)$
down on a common grid of denominator $B=2^{80}$. These are lower
points for the increasing profile, so all their connecting chords
are valid by concavity. Include the exact endpoints. On a chord
$Y=(a+bX)/c$ with $X=Bx$ and $Y$ in units of $1/B$, compare
$Y$ to $B^\beta X^{1-\beta}$. The ratio has no possible interior
minimum except at $X=(1-\beta)a/(\beta b)$ when $b>0$.
All endpoints in range, the cutoff, and any such interior minimum
are checked after raising to the denominator of $\beta$.

The distribution function calculation uses intervals with endpoints
on a grid of step $2^{-320}$. For the constants, use
$\pi=16\arctan(1/5)-4\arctan(1/239)$ and
$\ln2=2\operatorname{arctanh}(1/3)$. The first 100 terms of the
alternating arctangent series and the first 110 terms of the positive
hyperbolic arctangent series leave positive remainders below one
grid step by the alternating and geometric bounds, respectively.
The square root uses integer square roots with outward rounding.
For the exponential, the dyadic argument is converted exactly to
decimal, then Python's correctly rounded Decimal exponential at
precision 130 is widened by one neighboring decimal on each side.
The standard normal integral for $x\ge0$ uses
$$
 \Phi(x)-\tfrac12=\frac{e^{-x^2/2}}{\sqrt{2\pi}}
       \sum_{j\ge0}\frac{x^{2j+1}}{(2j+1)!!}.
$$
The series solves $S'=1+xS$ with $S(0)=0$. Once the next and all
subsequent ratios are at most $1/2$, the omitted tail is at most
the last included term. Negative arguments use symmetry and an
interval crossing zero uses the density bound one.
