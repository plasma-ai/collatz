---
name: theory/models_computation/sparse_transport/L5194_exact_tail_payment/_proof
title: "L5194: Exact normalization and payment of a coupled tail — proof"
desc: "The complete binary and resonant ternary tail law gives an exact payment cone, four whole paying progressions and unbounded unpaid tails."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5194: Exact normalization and payment of a coupled tail — proof

***

Use $T,\pi,Q$ and canonical rank $\rho$ as in L5150. Fix $p,q\ge1$,
$K\ge4$ in [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|the actual shadow-to-climb constructor]].
Let $a_0=44+7p$, $L=67+11p$. Its source carry $B_0$ is completely
specified as follows: start from the 53-step prefix with odd count 36
and carry $B_{53}=699598486275416597$; append $D$, giving
$B_D=3^8B_{53}+11185\cdot2^{53}$ and length 67; each of the $p$
following $P$ words replaces $(B,l)$ by
$(3^7B+8479\cdot2^l,l+11)$. The final carry is $B_0$.

Set $M_3=3^{a_0+2q+1}$ and choose positive odd $v$ in the class

$$ v\equiv
 [3^{2q}(5\cdot2^L+B_0)-2^{L+3q+2}]
 2^{-(L+3q+K)}\pmod {M_3}. \tag{1} $$

Then

$$ u=\frac{1+2^{K-2}v}{3^{2q}},\quad z=2^{3q+2}u-5,\quad
 n=\frac{2^Lz-B_0}{3^{a_0}},\quad R=n+1,\quad m=\frac{3n+11}{4}. $$

Restrict to $n\ge N_0=2098057969659$. L5190 proves that these are
actual sources in $n=N_0+3\cdot2^{59}\ell$, with boundary

$$ X=2^Kv-1,\quad Y=2^{q+2}3^qu+1,\quad
 X+5=(3/2)^q(Y-1). $$

Here $v$ is a three-unit. The source/companion literal clocks at $X,Y$
are $L+3q,L-2+2q$ and the quotient clocks are $19+2p+q,13+2p+q$.
The next $K$ source odd steps reach $3^Kv-1$. Define its actual tail by

$$ e=v_2(3^Kv-1),\qquad n'=\frac{3^Kv-1}{2^e},\qquad s=v_3(n'+1). $$

Every comparison below keeps this same $n,R,m$.

## Binary and ternary normalization

The value of $e$ is one when $3^Kv\equiv3$ or $7\pmod8$, and two
when $3^Kv\equiv5\pmod8$. The remaining class is $v\equiv1\pmod8$
for even $K$, or $v\equiv3\pmod8$ for odd $K$. On the indicated deep class, there
is a unique $\kappa\in\mathbb Z_2$ with $3^\kappa=v^{-1}$ and parity
matching $K$. Indeed the closure of the powers of three is the union of
the classes one and three modulo eight; the even-exponent part follows
by the usual two-adic logarithm on $1+8\mathbb Z_2$. Even-exponent LTE
then gives

$$ e=2+v_2(K-\kappa). \tag{2} $$

The difference is nonzero: $3^Kv=1$ is impossible for ordinary positive
$v$ and $K\ge4$. Equation (2) is an exact identity at a positive source,
not a distribution law or replacement of the source by a two-adic point.

The complete next canonical rank is

$$ \rho(\pi(n'))=(3^Kv+2^e-1)2^{s-e}3^{-s}. \tag{3} $$

If $e$ is odd, $s=0$. If $e$ is even, put $d=1+v_3(e)$; ternary LTE
gives $v_3(2^e-1)=d$. As $v$ is a three-unit,

$$
s=\begin{cases}
\min(d,K),&d\ne K,\\
K+v_3\bigl(v+(2^e-1)/3^K\bigr),&d=K.
\end{cases} \tag{4}
$$

The resonance in the second line occurs on actual originals: the retained
$p=q=1,K=4,e=54$ seed has $s=7$, not four.

## Small tails remain above the unchanged original

Let $y_D$ be the first $D$ endpoint and $b=2187/2048$. The initial source
endpoint exceeds $16R$, and $y_D+61>6R$. The $P$ return has fixed point
$-61$, so

$$ z+5=b^p(y_D+61)-56>6bR-56>6R. $$

The last strict inequality follows from $R\ge N_0+1$. Hence, again using
this lower bound and $q\ge1$,

$$ X+1=(9/8)^q(z+5)-4>6R. \tag{5} $$

For $e=1$ formula (4) gives $s=0$, and for $e=2$ it gives $s=1$.
In both cases (3) implies

$$ \rho(\pi(n'))\ge\frac{3^Kv}{6}
 =\frac{(3/2)^K(X+1)}6>(3/2)^KR. \tag{6} $$

Thus these classes are unpaid at this endpoint.

## Exact payment criterion and complete progression certificates

Define

$$
\lambda=\frac{2^{L+3q+K}}{3^{a_0+2q}},\quad
\delta=1+\frac{2^{L+3q+2}-3^{2q}(5\cdot2^L+B_0)}{3^{a_0+2q}},
$$

$$ \mu=3^K2^{s-e}3^{-s},\qquad
\eta=(2^e-1)2^{s-e}3^{-s}. $$

Direct substitution gives $R=\lambda v+\delta$ and
$\rho(\pi(n'))=\mu v+\eta$. All of $\lambda,\mu,\eta$ are positive,
and $\delta<0$: the initial carry satisfies $B_{53}/3^{36}>1$,
appending odd letters increases the carry divided by the corresponding
power of three, and $4(8/9)^q-5<0$ in the other part of $\delta$.
For $\theta=8/9$, the endpoint pays precisely when

$$ \theta\lambda>\mu,\qquad
 v\ge\frac{\eta-\theta\delta}{\theta\lambda-\mu}. \tag{PAY} $$

If the first inequality fails, no positive member pays. If it holds,
the normalized rank ratio decreases with $v$, because
$\mu\delta-\lambda\eta<0$. These are necessary and sufficient
inequalities, not only large-$v$ asymptotics.

Here is the finite certificate which makes each stated paying class a
whole progression. Let $v_0$ be the least positive odd representative
of (1). Prescribing exact $e$ is the binary congruence

$$ v\equiv(1+2^e)3^{-K}\pmod {2^{e+1}}. $$

Solve it simultaneously with (1), giving a least seed $v_*$ and step
$\Delta=2^{e+1}M_3$. If necessary multiply the step by a power of three
until $v_3(3^K\Delta)>s$; this stabilizes the exact ternary normalization
at the seed. Every $v=v_*+\Delta t$, $t\ge0$, has the same $e,s$ and
original guards. The exact evidence retains the seeds and steps and checks
$v_*\ge(\eta-\theta\delta)/(\theta\lambda-\mu)$ for

$$ (p,q,K,e,s)=(1,1,4,8,1),\ (1,8,40,32,1),\
 (14,2,8,32,1),\ (1,1,4,54,7). $$

The criterion then proves payment for every nonnegative lift in each
class. It is not an inference from the additional sampled lifts.
The source quotient clock is $20+2p+q$, one more than L5188's boundary
clock, and is bounded by its logarithmic prefix estimate plus one.
The complementary classes are not covered by these four certificates.

## Arbitrarily large unpaid tails

A bounded-even-tail assumption cannot close the complementary family.
For $K=2^j$, $j\ge4$, choose $e=K/4$ and impose its exact binary
congruence on the $p=q=1$ source class. CRT supplies infinitely many
positive originals. Here $s=1$ by (4), and (3), (5) give

$$ \frac{\rho(\pi(n'))}{R}
 >4\frac{(3/2)^K}{2^e}>1. $$

Thus even tails of unbounded size may remain unpaid at this endpoint.
This assertion concerns endpoint payment; it does not extend a fixed
finite no-descent certificate to every preceding parameterized path.
The tests $K=64,128,256,512$ retain all source guards.

## Verification and scope

The evidence uses exact CRT, literal source and companion replay, and
rational seed/slope comparisons. The required seeds and steps are retained
as inputs; the full-progression claim uses (PAY) and valuation stability.
All statements are author-recorded. No control-cycle exclusion, all-source
coverage or positive occupation estimate follows from this partial split.
