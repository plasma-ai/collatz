---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase
desc: |
  Restricting the actual fixed point to 0<x<=A preserves the full
  conditional cycle consumer. The cut bounds the suffix offset and
  slope and makes unit-window integer endpoints positive and bounded.
  Its uniform quantitative upper estimate is open.
tags: []
sources: []
created: 2026-10-21T06:18:48Z
updated: 2026-10-21T06:18:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase

***

The broad coarse estimate carries the additional
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-cycle
obligation]]. A restriction of the real fixed point removes the
specific expanding suffix families responsible for that burden while
preserving the full positive-cycle consumer. These reductions are
author-recorded. The remaining upper estimate is unproved, and no
independence after the real restriction is asserted.

## A sufficient restricted kernel

Keep every definition, original word weight and cell condition of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|the
coarse consumer]], but put

\[
 G_q^{\mathrm{loc}}(A,K)=\frac1{\binom AK}
    \sum_w J_q(\theta_q(w))\,\mathbf1_{\{0<x(w)\le A\}}.
 \tag{1}
\]

The denominator is the full word count. This is not the conditional
expectation divided by the probability of passing the restriction.
The sufficient unproved estimate is

\[
 G_{3^m}^{\mathrm{loc}}(A,K)\le C A^d3^{\epsilon m},
 \quad 0\le\epsilon<\alpha_*,                          \tag{L-BULK}
\]

uniformly on `2^A>=2*3^K`, `K/A>=kappa_1` and
`1<=m<=sqrt(K)`, with explicit constants.

For a hypothetical nontrivial positive cycle, the consumer constructs
words whose fixed points satisfy `|x(w)-x0|<=1/4`. Its lower bound
therefore remains inside (1) as soon as `A>=x0+1`. Add the bound

\[
                 r\ge\lceil\sqrt{x_0+1}\rceil           \tag{2}
\]

to the consumer's explicit choice of `r`; its `A=r^2 A0^2` then
suffices. Every remaining equation in its lower bound and final
contradiction is unchanged. Thus (L-BULK), together with the already
checked finite minimum input, excludes every nontrivial positive cycle.
No original small cell or minimum is left to a further search.

## The exact suffix law after restriction

Use the unique cut `w=uv` before the last `m` ones and its original
weights `pi_b` from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|joint
window identities]]. Define

\[
 P^{\mathrm{loc}}(T)=\Pr[0<x(w)\le A,\ d_q(w)\le T].
\]

The former intervals `I_(v,j)(T)` must now be intersected with

\[
 0\le\beta_u\le\frac{\delta A-\beta_v}{\lambda_v},
 \qquad \delta=1-3^K/2^A.
 \tag{3}
\]

An interval with negative upper endpoint contributes zero. The
last-bit recursion for the prefix measure and every cut weight remain
exact; all translates are still present.

In particular, a contributing suffix must satisfy

\[
              0\le\beta_v\le\delta A\le A,
              \qquad \lambda_v\le A+1.                \tag{4}
\]

For the second inequality note that both formal affine branches send
`[-1,infinity)` into itself. Hence `F_v(-1)=beta_v-lambda_v>=-1`.
This elementary real constraint is stronger than merely taking the
absolute value of a closing conductor, but supplies no exponent gain
on its own.

For a negative cycle suffix `v0^r` with fixed point `-M` and
expanding slope `rho`, its offset is `M(rho^r-1)`. Condition (4)
therefore excludes it whenever `M(rho^r-1)>A`. In the negative
decorations with `A` polynomial in `r`, this happens for every
sufficiently large `r`; the same holds for the rotations used in the
negative-shadow lower bound. The linear-window counterfamily with
suffix `1^m` is excluded for the same reason. This only disposes of
those particular constructions. It does not prove a window estimate
or classify other suffixes.

## The positive endpoint interface

At unit windows `T=1`, every selected integer lattice point `y` is
positive and bounded:

\[
                1\le y\le A+1,\qquad 3\nmid y.         \tag{5}
\]

Indeed `0<x(w)<=A` and `|x(w)-y|<=1` rule out negative integers.
Also `S(v)` is nonzero modulo three, because only its last odd
summand survives modulo three. Thus the actual residue `r_v` is a
unit modulo three and `y=0` is impossible. The integer

\[
 z=\frac{2^b y-S(v)}{3^m}
\]

has actual parity word `v` and `T^b(z)=y`. It is positive: the
shortcut map preserves negative integers and fixes zero. The exact
prefix interval still has center `z-lambda_u y` and radius
`delta/ lambda_v`. Neither the correction nor the prefix law has
disappeared.

For general `T>=1` the elementary endpoint bound is only
`-T<y<=A+T`; positivity must not be extended beyond the unit window
without an additional argument. A restricted window estimate with
power `s<8` would imply (L-BULK) by the same explicit kernel-tail
sum. Any proposed inverse-orbit supplier must therefore carry both
the prefix interval mass and the remaining distances, not only count
inverse paths to the endpoints in (5).

## Live proof obligation

The wider upper-bound attempt is (L-BULK). Its restriction preserves
the complete positive lower bound and removes the exhibited expanding
negative shadows by an exact real inequality. These are concrete
interface changes, not an upper estimate. The polynomial-height
potential remains unavailable at its proved all-path scope; a finite
positive endpoint bound alone does not repair it.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
tent refinement]] preserves the consumer and has no wider real tail.
It retains the original weighted prefix masses and actual suffix
predecessors. Its unconditional upper estimate reaches the critical
inverse exponent, still above the required one. Replacing realizable
suffixes by all positive odd integers fails even with the exact prefix
law and real cut retained. Thus the compact construction still owes a
strict arithmetic gain; the wider (L-BULK) additionally owes its tails.
The fixed-endpoint transfer in
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908]]
pays the original conditioning for a geometric inverse estimate.
A strict inverse bound at the density fence would therefore compose
with the compact cycle consumer. That strict premise, both sufficient
full phase estimates and L526 remain open.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_phase_interfaces|positive
inverse comparison]] specifies how a unit-window endpoint is completed
to an odd root and how the geometric inverse weight depends on the
suffix length. With the compact tent, its exact endpoint bound transfers
the critical Green estimate while keeping the original denominator.
The result has no strict exponent gain. The wider kernel tails are
still unpaid, and the separate nonlinear inverse consumer does not
assume a bound for them.
