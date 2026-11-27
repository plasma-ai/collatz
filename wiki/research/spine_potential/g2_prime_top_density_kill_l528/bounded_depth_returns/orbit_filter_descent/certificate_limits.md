---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/certificate_limits
title: "What affine certificates supply"
desc: "Reset certificates and late-input windows around already chosen outputs separate useful transport consumers from the unresolved source-construction task."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# What affine certificates supply

***

## Certificates and source construction

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|descent sketch]]
constructs an ordinary source and then proves its divergent H2 behavior.
The two obligations must remain distinct. All results here have author
standing; no whole-target conclusion or independent review is asserted.

[[theory/g2_divergence/L4514_even_reset_certificate_equivalence/_index|Free even-edge resets]]
give a negative-strip certificate for any already divergent output with
eventually bounded odd runs, under finite completion. They need no
special relation between the input and output. This covers a special
class of H2 and does not describe general H2 with unbounded odd runs.

## The starting normalized budget alone

Fix an ordinary divergent input of finite completion. For a chosen
ordinary output let

$$
K_x(t)=\frac{x_t+1}{P_x(t)},\quad
\delta=y_s+1-a(x_t+1),\quad C=\frac{aP_x(t)}{P_y(s)}.
$$

For fixed $\gamma<2$, the least possible positive one-point coefficient
with $\delta\le\gamma$ is

$$
C_{\min}(t,s)=\frac{y_s+1-\gamma}{P_y(s)K_x(t)}.
$$

It is positive since $y_s\ge1$. If the output does not diverge, an
ordinary bounded subsequence forces a repeated integer, hence an eventual
cycle. Every positive ternary cycle has multiplier $\mu<1$ because
its affine carry is positive. Thus $P_y(s)$ decays exponentially, while
$K_x(t)$ is bounded and $y_s+1-\gamma\ge2-\gamma>0$.
The cost satisfies $\log C\ge cs-O(1)$, $c>0$, at any cofinal
output cuts, regardless of input clock choices.

Conversely, if the output diverges and has finite completion, then
$P_y(s)\to\infty$, and choosing $\delta=\gamma$ gives bounded
$C$ since $K_x(t)\ge x_0+1$. Thus a subexponential normalized
budget **at the cuts alone** is equivalent to divergence of the chosen
output, under these completion premises. It supplies neither the output
source nor good gaps inside a window. Finite completion for ordinary
divergent orbits is used only as documented in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/real_completion|completion analysis]].

The signed cycle $5,7,10$ has multiplier $9/8$, so the positive-cycle
step fails there. The positive quinary cycle implication by itself
supplies no quinary source or H2 exclusion.

## Arbitrarily long windows around a pre-existing output

[[theory/g2_divergence/L4518_asynchronous_negative_shadow_windows/_index|The rational negative-shadow construction]]
gives arbitrary finite lengths with no internal resets, a common negative
gap strip, cofinal input pd cuts and bounded original cost. Its output
is assumed to have uniformly expanding relative multipliers and bounded
odd runs. Entire D23 B outputs have this property: return lengths are
bounded, every return multiplier is at least $9/8$, and their output
odd runs are bounded by the
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|literal B phase codes]].

Because the construction allows any finite length at each output cut,
it also allows a length prescribed by an actual-height horizon formula.
This observation does not prove a horizon theorem for arbitrary output;
it says only that window length is no obstruction once such a uniformly
expanding output is already present.

For input and output of finite completion and initial gap at most zero,
the least starting cost tends to $\kappa(m)/\kappa(n)$ as both clocks
tend to infinity. The rational shadow construction has the same limit:
its bounded gap term divided by $P_y(s)$ tends to zero. Consequently
delaying input anchors cannot manufacture a fixed strict margin below
one when $\kappa(m)\ge\kappa(n)$. If the ratio is below one,
the margin already reflects the completion-descending output assumed.

## Finite controls with their exact scope

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|evidence]]
replays five negative-shadow templates $y=2^{3L}-5$ for
$L=1,2,4,8,16$. Their first $3L$ literal bits are $(110)^L$;
the rational comparison shadow is $4,6,9$. One ordinary input
$x=2^{8(3L)+16}$ and one output are fixed within each test. Forced gaps
lie in $[-11,-4]$. These prefixes are explicitly shorter than the
complete horizon below. They test the perturbation estimate only.

A distinct complete-length control uses the single original pair
$n=2^{4096}$ and $m=3$, with cuts $(t,s)=(0,5),(2,7),(20,25),(200,205)$.
Here $y_s=1$, and the input remains in its depth-zero pd segment.
Set $a=3/(x_t+1)$ and initial gap $-1$. For ratio cap $Q=32$,
choose positive integers $h,r,k$ with

$$
(5/4)^h>Q,\quad (3/2)^r>Q,\quad3^k>6Q,
\qquad B=h+k+(k+1)r+r+2.
$$

Let $H(y)$ be the least nonnegative integer with
$(y+1)^3 27^{H(y)}\le32^{H(y)}$, and set

$$
N=H(y)+V+\left\lfloor\frac{2(H(y)+B)}3\right\rfloor+2B+1.
$$

At these cuts $V=0$, $H(1)=13$, $B=86$, $N=252$.
All 252 forced steps are checked: each nonzero gap has magnitude
between $1/8$ and $4$, so the ratio is at most 32. The formula is
specified to identify the exact finite test, not relied on here as an
unproved general implication about future envelopes.

Writing $j=(s-5)/2$, the original normalized costs satisfy

$$
\frac{C_j}{C_0}=\frac{2^{4096}+1}{2^{4096}+2^{2j}}(4/3)^j,
\qquad C_0=\frac{32}{3(2^{4096}+1)}.
$$

Every listed cost is below one despite relative exponential growth.
Both sources converge; the input has no finite completion and these
finitely many input pd cuts are not cofinal. Thus even full-length finite
windows and small recorded prices do not give the infinite consumer's
premises. None of these controls is a divergent integer realization.

## Remaining input

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/source_price|source-price consumer]]
allows varying ordinary sources under a fixed strict cap and full depth
envelope control. Constructing that package at actual arbitrary-H2 input
cuts is open. General windows with weaker growth, coordinated clocks,
or an operation choosing new integer endpoints remain outside the two
certificate constructions above. The narrow certificate equivalences
do not refute these broader suppliers.
