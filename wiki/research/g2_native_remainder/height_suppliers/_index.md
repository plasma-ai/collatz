---
name: research/g2_native_remainder/height_suppliers
title: Original-height suppliers for the literal remainder
desc: Adaptive suffix-period shadows and concave zero clocks, their conditional consumers, exact arithmetic states, and the remaining source-payment and arbitrary-H2 gaps.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# Original-height suppliers for the literal remainder

[[research/g2_native_remainder/_index|..]]

[[research/g2_native_remainder/height_suppliers/controls|controls]]: Zero-lift and rational price counterexamples, an illegal denominator-clearing clock and its adaptive repair, formal time-change failures, and correlated inverse and parity controls.

[[research/g2_native_remainder/height_suppliers/evidence/_index|evidence/]]: Replays ordinary and rational witnesses, finite clock and shadow-price banks, complete periodic certificates, and both conditional consumers with exact arithmetic.

***

The target remains
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
The [[research/g2_native_remainder/_index|whole argument]] constructs
one smaller positive original and must prove that its literal future is
divergent with bounded-depth pd returns. Two conditional consumers are
available here. Neither supplies its own original-height hypothesis.
All proved results on this page are author-recorded, without independent
review; the [[research/g2_native_remainder/height_suppliers/controls|failure scopes]]
and [[research/g2_native_remainder/height_suppliers/evidence/_index|exact tests]]
are part of the argument.

## A suffix-period certificate for one fixed output

In shifted coordinates, $S(z)=3z/2$ for even $z$ and $(z+1)/2$ for
odd $z$. The binary source blocks are $M_0=1101110$, $M_1=1110110$.
Write $c_i=172-36s_i$, $128z_{i+1}=243z_i+c_i$, and
$R_i=(13z_i-c_i)/128$. The initial output is the one ordinary integer
$R_0$, with $3\le R_0<z_0$. Its actual states, counts and carries are
never replaced by formal remainders.

For a finite $N$-symbol prefix, let $F_w(z)=(243^Lz+C_w)/128^L$ for
each subword $w$ of length $L$. For every $1\le L\le N$, put $j=N-L$
and close the suffix $w=s_j\cdots s_{N-1}$ periodically:

$$
a_{N,L}=rac{128^j[-C_w/(243^L-128^L)]-C_{s_0\cdots s_{j-1}}}{243^j},
\qquad A_{N,L}=rac{13a_{N,L}-c_0}{128}.
$$

These negative rational source shadows share the first $N$ blocks of
the actual source. Their remainder shadows share the actual output's
first $T_N=7(N-1)$ letters. Define

$$
w_{N,L}=S^{T_N}(A_{N,L}),\qquad
H_N=\min_{1\le L\le N}\operatorname{ht}(w_{N,L}),
\qquad \operatorname{ht}(P/Q)=\max(|P|,Q)
$$

for a reduced fraction with $Q>0$. The selected rational is a
certificate for the actual parity word, not the output of the descent.

The precise original-paid candidate is
[[theory/g2_divergence/native_remainder/L9143_joint_shadow_height/_index|SH]]:
$H_N\le r_N$ for every word, where $r_N$ is its least positive native
source. It is open. All 8188 prefixes of lengths two through twelve and
thirteen selected longer words pass the first tests. The largest tested
ratio is $43/1175$, at word 00 with $r=4700$, $R=476$ and selected
height 172. The denominator-only minimum also passes, with largest ratio
$23/940$ at the same word. These are finite statements only.

## The exact count and intercept state

Let $Z_N=S^{T_N}(R_0)$ and $O_N$ be the actual output one count. For
$j=N-L$ define

$$
\Delta=243^j(243^L-128^L),\qquad Q=13\,3^{O_N}(z_N-z_j).
$$

The suffix fixed point $p=-C_w/(243^L-128^L)$ satisfies
$z_j-p=128^L(z_N-z_j)/(243^L-128^L)$. Inverting the actual prefix
therefore gives

$$
z_0-a_{N,L}=\frac{128^N(z_N-z_j)}\Delta.
$$

Multiplication by the remainder coefficient $13/128$ and the actual
output multiplier $3^{O_N}/128^{N-1}$ yields

$$
w_{N,L}=Z_N-Q/\Delta,
\qquad
\operatorname{ht}(w_{N,L})
=\frac{\max(\Delta,|\Delta Z_N-Q|)}{\gcd(\Delta,Q)}. \tag{ID}
$$

This is a joint count and affine-intercept price, not merely a denominator
estimate. For a constant tail equal to the last symbol, with $i=N-1$,
the original carry of
[[theory/g2_divergence/native_remainder/L9138_paid_positive_carry/_index|L9138]]
gives the simpler exact identity

$$
w_{N,1}=\frac{115B_i-c_i}{115\,3^{K_i}},\qquad
K_i=5i-O(7i),\qquad B_i=3^{K_i}S^{7i}(R_0)-R_i.
$$

The suffix selector changes the rational certificate and its cancellation,
while the ordinary output and its initial price stay fixed. The live
arithmetic task is to find a suffix for which both reduced terms in (ID)
are bounded by the original. Neither a local charge only at nonzero
source lifts nor a bound on an unreduced exponent has proved this.

## What the height supplier would buy

[[theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_index|L9144 proves]]
that uniformly bounded selected shadow denominators force divergence of
the literal output. A uniform bound on both numerator and denominator
also bounds every future one-run. With joint height at most $C$, it gives

$$
v_2(S^t(R_0))\le
14+\left\lceil\max\left\{
\frac72\bigl(\lceil\log_3(2C)\rceil+\log_3C\bigr),
\log_{3/2}(2C^2)\right\}\right\rceil
$$

for every $t$, hence bounded full-future discounted depth and cofinal pd
times. The proof uses the interval $[-172/115,-136/115]$, contraction
of source inverse blocks, rational separation at shadow changes, and
complementary small- and large-count-deficit estimates.

If one infinite ordinary source is fixed first, then $r_N\le z_0$ and
eventually $r_N=z_0$. SH at every length would therefore supply the
consumer with $C=z_0$. This fixes the source before taking any estimates;
it does not turn finite CRT representatives into an infinite integer.

## Concave clocks as a separate repair

The alternative
[[theory/g2_divergence/native_remainder/L9142_concave_height_budget/_index|CC supplier]]
asks for a concave $f_N$, starting at zero, with slopes in $[4/5,1]$
and $|V_k-f_N(U_k)|\le(\log_2r_N)/2$ at all comparable actual zeros
below $7(N-1)$. Fixed-slope HB implies CC, but CC allows nonlinear
displacement from every straight clock. Its exact finite constraints are
the endpoint, lower-secant, origin and curvature inequalities of
[[theory/g2_divergence/native_remainder/L9146_concave_budget_facets/_index|L9146]].

For example, the retained 300-block ordinary witness with 180 initial
constant symbols has $\lfloor\log_2r\rfloor=2099$. It admits the clock

$$
f(t)=\begin{cases}
(4/5)t+(333/2510)t,&0\le t\le1255,\\
(4/5)t+333/2,&t\ge1255,
\end{cases}
$$

with error $173/2$. No affine fit in the same slope interval has error
at most $255/2$; the least half-integral affine budget is 128. The exact
word and original are retained, not inferred from these summary values.
This is a finite nonlinear gain, not a CC proof.

[[theory/g2_divergence/native_remainder/L9141_concave_clock_consumer/_index|L9141 consumes]]
an all-future concave clock with fixed error and proves full-future depth
transport. A separate weighted-product reserve gives divergence. It is
automatic at binary lower slope $4/5$ because $3^9>2^{14}$. For a
general divergent ordinary source it is automatic at lower slope one;
below one it remains another hypothesis. CC on every finite prefix of
one fixed ordinary source gives a limiting clock by compactness of the
estimates. The source and output do not change in that argument.

The special alternating prefixes in both phases have their whole price
proved by
[[theory/g2_divergence/native_remainder/L9145_alternating_clock_budget/_index|L9145]].
That result uses a periodic integer norm and complete rational cycles;
it does not cover arbitrary symbols.

## The remaining target link

SH, CC, HB and the count cone remain distinct open suppliers. The
suffix-period height formulation supplies an exact reduced integer state
and a conditional consumer for both required conclusions. A useful next
attack is a bound on the common divisor and numerator in (ID), retaining
unused original credit across zero-lift intervals. The square-root price
and opposite-tail quota failures delimit that attempt without refuting it.

For arbitrary H2, first height crossings still construct a smaller actual
ordinary original. They do not supply this binary shadow interval,
uniform inverse contraction, or a bound of five source denominator
factors per seven output steps. A corresponding source-specific shadow
construction or a concave clock with a paid growth reserve is open.
Binary extraction is not a premise. The unrestricted supplier of a
smaller H2 original is equivalent to L528 by well-ordering and vacuity;
no strictly weaker keystone classification is asserted.
