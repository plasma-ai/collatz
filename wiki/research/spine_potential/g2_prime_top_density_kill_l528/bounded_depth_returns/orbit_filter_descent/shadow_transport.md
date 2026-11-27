---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/shadow_transport
title: "Changing an affine companion at a real-shadow obstruction"
desc: "A denominator repair preserves one original source; shadow crossing obstructs fixed transport, while coefficient resets need quantitative growth and pole-defect bounds."
tags: []
sources: []
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T20:28:12Z
---

# Changing an affine companion at a real-shadow obstruction

***

The target remains an original integer $0<m<n$ whose literal orbit is
divergent H2 when $n$ is a least hypothetical divergent H2 seed. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_arithmetic|finite adaptive construction]]
pays the source prefix once and then changes coefficient states along
that one output orbit. Enlarging a state collection is meaningful when
it proves properties of a previously fixed source; it does not by itself
choose a new orbit or supply an infinite continuation.

## A finite repair at the same original integer

At unit-gap depth-two/five return anchors put $v=(x+5)/36$, so
$2^{d+1}v'=3^dv+c_d$ with $c_2=0$ and $c_5=-19$.
The ordinary source

\[
 n=1173343695007
\]

has the finite depth word $(5,5,2,5,5,2)$. After the original first
depth five, its normalized values start

\[
 123751092833,\ 469867430600,\ 528600859425,
 \ 2007031388129,\ 7620447301802.
\]

The first is divisible by 17. The initial rule
$y=(435v-68)/17$ pays the original source with

\[
 m=\frac{435n-77}{544}=938243579647<n,
 \qquad T^3(m)=y.
\]

The prefix from $m$ is 111. The following exact affine transitions keep
that same $m$:

| input depth | source $(p,B)$ | target $(p,B)$ | output word |
| --- | --- | --- | --- |
| 5 | $(435,-68)$ | $(435,-73)$ | 111110 |
| 2 | $(435,-73)$ | $(580,-101)$ | 1 |
| 5 | $(580,-101)$ | $(435,-109)$ | 11110110 |
| 5 | $(435,-109)$ | $(1160/9,-568/9)$ | 011 |

Here each state denotes $y=(pv+B)/17$. Each row obeys both the
leading-multiplier identity and the exact carry identity. The last
endpoint is 57775940327384. The new denominator is licensed by the
same ordinary input: following depth five,
$v'=-19/64=8\pmod9$, making $1160v'-568$ divisible by nine.
The mod-17 guard propagates through the exact integer endpoint.

Thus the old finite collection's rejection of $(5,2,5,5)$ does not
exclude this finite extension. The coefficient $1160/9$ escapes its
integer-numerator condition while remaining inside its old real-value
bounds. This is a literal repair, not a proof that the infinite language
is covered. Both displayed ordinary sources in fact converge: they
reach 1 in 183 and 254 shortcut steps, respectively. Any claim that this
finite fixture must escape every bounded affine-state collection is
false, since the two eventually periodic trajectories themselves admit
a finite synchronous affine realization.

## A transport theorem and its fixed-shadow obstruction

[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|L4512 gives a sufficient consumer for infinitely many affine states]].
Write $y_{s_j}=a_jx_{t_j}+b_j$, $a_j>0$, and
$\delta_j=b_j+1-a_j$. Without resets, a uniform strip
$-M\le\delta_j\le-\epsilon<0$ and bounded output edge lengths
transfer divergence and H2, using L683 for finite ordinary input
completion. There is no minimum slope, offset sign, coefficient-height
bound or comparison of the input and output clocks.

However,
[[theory/g2_divergence/L4513_fixed_source_shadow_barrier/_index|L4513 excludes this consumer for the fixed initial rule on its short cylinder, and for all 399 initial rules on a longer common cylinder]].
The bounded input real shadow is below $-1$. Its transported output
shadow crosses above $-1$, forcing every later pole gap to be positive.
Eventually some $\theta>0$ forces $b_j\ge\theta y_{s_j}$.
The same shifted identity gives $\delta_j\ge\theta y_{s_j}+1$.
Thus allowing bounded positive offsets or bounded positive pole gaps
does not repair a divergent companion. This conclusion has no
coefficient or clock cutoff.

The 399-rule obstruction is for the exact initial palette in L4513.
It is not a classification of initial operations. Its common finite
ordinary fixture does not assert the existence of an entire positive
depth-two/five input. Fixed real and two-adic word data alone supply no
ordinary infinite orbit.

## A one-point reset escapes that obstruction

Continue the fixed ordinary fixture to input anchor and output anchor

\[
 x=274336102864867,\qquad y=T^{23}(m)=14443985081846.
\]

Its affine state is $a=145/2754$, $b=-1831/2754$. The same output
value has another exact affine representation:

\[
 a_{\rm new}=a+1/x,\qquad b_{\rm new}=b-1,
 \qquad a_{\rm new}x+b_{\rm new}=y.
\]

The old transported shadow interval is
$[-142/153,-2212/3043]$. For input shadow
$\xi\in[-5,-211/179]$, the reset replaces its output shadow by
$\eta-1+\xi/x<-1$. Its new pole gap is

\[
 \delta_{\rm new}=-988/1377-1/x\in(-1,0).
\]

The next actual input word 110 and output word 011 again obey the
forced multiplier and carry equations from this reset state. The
original integer $m$ is unchanged. The operation changes the leading
real component of its affine certificate, so L4513 no longer applies
across the reset. It does not construct a different smaller source or
establish divergence of this output.

## The quantitative reset gap

Let $P_x(t),P_y(s)$ be cumulative branch multipliers and set
$C_j=a_jP_x(t_j)/P_y(s_j)$. At a reset, write
$g_j=\delta_{j+1}-\delta^*_{j+1}$ for the change in pole gap
relative to the exact forced rule. L4512 proves that the reset route
works if

\[
 \log^+C_j=o(s_j),\qquad
 \sum_{j\text{ in any single output odd run}}g_j^+\le G,
 \qquad 0\le G<\infty,
\]

along with a uniform negative pole strip and bounded output edge
lengths. The sum is over complete edges in that odd run. Finite input
completion, supplied for ordinary divergent inputs by L683 at tier 0,
removes any further clock-comparison hypothesis. Without it,
$\log(t_j+1)=o(s_j)$ suffices instead.

The bound cannot be replaced by small unweighted coefficient resets.
For any even $N\ge2$, take the ordinary input
$n=2^{N+1}-1$ for its first $N$ all-odd steps, and the fixed output
$m=1$ with cycle $1,2$. At synchronous times define

\[
 a_t=\frac{y_t+2}{x_t+1},\qquad b_t=a_t-2.
\]

Then $y_t=a_tx_t+b_t$, $-2<b_t<0$ and $\delta_t=-1$.
Relative to the forced next leading coefficient, the reset is
$-1/[3(x_t+1)]$ when the output step is odd and
$2/[3(x_t+1)]$ when it is even. Since
$x_t+1=(3/2)^t(n+1)$, pairing successive steps gives

\[
 \sum_{t<N}|\Delta a_t|
 \le\frac{7}{5(n+1)}<\frac2{n+1},\qquad
 \frac{C_N}{C_0}=\left(\frac43\right)^{N/2}.
\]

For the second equality use $y_N=1$,
$P_x(N)=(3/2)^N$ and $P_y(N)=(3/4)^{N/2}$.
Thus arbitrarily small absolute reset mass coexists with exponentially
large normalized drift and a bounded output, on arbitrarily long
ordinary finite fixtures. These are not divergent integer counterexamples
to L528 or L4512. They refute a uniform algebraic estimate that would
infer the needed drift control from the unweighted reset sum alone.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|retained exact evidence]]
checks the fixed repair and reset, the complete shadow palette,
the reset family at $N=20,40,60$, and the control-map identities.
The formulas above prove the unbounded family without extrapolating
from those three tests.

## Exact remaining link

**Open:** starting at one original least divergent H2 integer, choose
$0<m<n$ and an infinite companion whose normalized leading drift and
positive pole defects satisfy these bounds. Neither the finite repair
nor the one-point reset supplies that construction. The depth-two/five
tests also leave arbitrary H2 input profiles outside their scope.

The next mathematical test is to tie the reset cost to the actual input
height in the normalized variable $C_j$, or to derive a return-by-return
budget for positive pole defects. A calculation of
$\sum|\Delta a_j|$ alone cannot do this. In parallel, arithmetic
prefix refinement can choose genuinely different initial sources; the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|two refined ternary pullbacks]]
show that this separate repair produces new original-source classes.
