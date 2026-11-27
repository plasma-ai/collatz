---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/spectral_models
title: Spectral consumers and scoped kernel failures
desc: Finite-alphabet Fourier-Stieltjes representations force periodicity, while specified dyadic and height kernels fail contraction on complete shallow-pd basin examples.
tags: []
sources: []
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T18:20:00Z
---

# Spectral consumers and scoped kernel failures

These author-recorded arguments supplement the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|fixed-source
Hardy sketch]]. The counterexamples have their stated domains;
they do not classify all orbit-adapted models.

## A finite-alphabet spectral consumer

For a sequence a_t in {-1,1}, the following are equivalent:
eventual periodicity; a one-sided Fourier-Stieltjes representation
a_t=integral z^t dmu(z) by a finite complex measure; the inequality

$$
\left|\sum_t c_t a_t\right|
\leq C\sup_{|z|=1}\left|\sum_t c_t z^t\right|
\tag{1}
$$

for finite coefficient lists; a matrix coefficient of a Hilbert
contraction; and bounded type of A(s)=sum a_ts^t.

Here are the implications needed without an attribution-dependent
integer-series premise. Inequality (1) extends the functional on
analytic polynomials by Hahn-Banach to C(T); Riesz representation
gives mu. Conversely integration proves (1). A finite complex
measure is a coefficient of multiplication by z on L2(|mu|),
using its polar density and the constant function.

A contraction C has an isometric dilation on
H plus countably many copies of the closure of the range of
D=(I-C^*C)^(1/2):

$$
V(x,d_1,d_2,\ldots)=(Cx,Dx,d_1,d_2,\ldots).
$$

Extend V to a unitary by adjoining countably many backward copies
of its orthogonal defect K minus VK. Explicitly
U(k,e_1,e_2,...)=(Vk+e_1,e_2,...), with each e_i in that defect.
Positive powers compress to those of C. The unitary spectral
theorem then supplies a finite matrix-coefficient measure.

For a positive finite measure its Herglotz transform has
nonnegative real part; its Cayley transform is bounded analytic.
Its Cauchy transform is therefore a quotient of bounded analytic
functions. Decompose a complex measure into four positive parts
and take a common denominator. This makes A bounded type.
Conversely, write a bounded-type analytic A=g/h with bounded
analytic g,h and h nonzero. Apply
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404]]
with constant integer polynomial coefficients f_t=a_t. It gives
rational A. A fixed rational recurrence determines the future
from a finite tuple of previous coefficients. Only finitely many
such tuples occur in a finite alphabet, so A is eventually periodic.

An eventually periodic sequence has a finite atomic measure for
its periodic part, plus a trigonometric polynomial density for
its finitely supported difference. This closes the equivalences.
Their use for an orbit still requires an estimate such as (1);
representation theory alone supplies none.

## Constant-diagonal contraction kernels must be stationary

Let G be a positive semidefinite Gram kernel on e_0,e_1,... with
G_tt=c independent of t. If S e_t=e_(t+1) is contractive, its
defect matrix D_(t,u)=G_(t,u)-G_(t+1,u+1) is positive semidefinite
and has zero diagonal. Every two-by-two principal minor forces
|D_(t,u)|^2<=D_(t,t)D_(u,u)=0. Hence G is shift invariant.
Any changed off-diagonal entry defeats contraction.

For n_j=(4^j-1)/3,j>=2, the complete orbit begins
n_j,2^(2j-1),2^(2j-2),... and ends in 1,2.
Times 0 and 1 are pd with depths 1 and 0. At time 1 the first
future depth-one state is at distance 2j-1>=3, and later depths
are at most one.

Consider the distance kernel G_(t,u)=B(v_2(x_t-x_u)) off the
diagonal and G_(t,t)=1, where B is the cumulative sum of strictly
positive weights of total one. Then G_01=B(0) and
G_12=B(2j-2)>B(0). The sum vector expands. For
B(L)=(L+1)/(L+2), j=2 gives exactly

$$
\|e_0+e_1\|^2=3<7/2=\|e_1+e_2\|^2.
$$

Thus restriction to shallow pd inputs does not repair this kernel.
A different kernel or an induced-return operator is not excluded.

The Gaussian product
B(v_2(x-y))*exp(-lambda*(log x-log y)^2), lambda>0, also fails.
On two successive even powers in the same basin tail the log
ratio stays log 2 while the valuation decreases by one after a
shift. The unit diagonal is unchanged; the preceding argument
applies. Both input times are pd for j>=3.

## Time averaging loses the original observation

A shift-invariant mean of G_(t+r,u+r) is a stationary positive
kernel, so it gives an isometry. It need not dominate the original
parity functional. The complete source 3 has orbit
3,5,8,4,2,1,2,1,... . The vector represented by 1-s^2 has zero
averaged seminorm, while its anchored parity observation is
a_0-a_2=-2. A finite transient correction repairs this bounded
example. On an actual divergent H2 orbit, a correction of bounded
total cost that controls the original observation remains open.

## Formal genericity does not supply the common source

For Bernoulli bits of parameter p in (0,1), decreasing events and
positive association give the lower bound

$$
(1-p)\prod_{h\geq1}
 \left(1-p^{\lfloor2h/3\rfloor+1}\right)>0
$$

for a depth-zero pd position. Finite positive association followed
by monotone limits proves the product bound; its logarithms are
summable. Ergodicity gives positive frequency. Typical such words
are not eventually periodic and fail the spectral consumer.

These are formal words or two-adic trajectories. They are not a
positive integer-exponent holomorphic orbit with forcing u^n.
Likewise the half-step formal controls fail the consumer but do
not realize the fixed positive source. No extension from these
formal obstructions to the actual source equation is made.
