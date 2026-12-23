---
name: theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states
desc: |
  An explicit polynomial recurrence on one arithmetic progression
  of positive shortcut states forces eventual periodicity, even
  with polynomial dependence on time. A finite bound limits the
  number of predictions on distinct samples in terms of the
  order, degrees, sampling interval and first state.
tags: []
sources: []
id: L14432
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers. For integers
  x,q,d,N>=1 and b>=0 put Y_i=T^(b+qi)x for i>=0. Let c(t) and
  P(t,y_0,...,y_(d-1)) be real polynomials with c nonzero. Use
  total degrees and deg 0=-infinity. Suppose for 0<=i<N that c(i)!=0
  and c(i)Y_(i+d)=P(i,Y_i,...,Y_(i+d-1)). If Y_0,...,Y_(N+d-1)
  are pairwise distinct then, with V=2^(q(d-1)),
  E=2^(qd) max(1+deg c,deg P) and M=E(1+2E^2),
  N<=(log_2 3)V(M+1)+log_2(Y_0+1)/q. For each fixed x,b,q
  the full orbit of x is eventually periodic if and only if
  there exist d>=1 and such polynomials c,P for which the
  equality holds at every sufficiently large i. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:05:25Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14432_polynomial_prediction_of_sampled_states/_proof|_proof]]: Substitute each possible sequence of affine branches into the
prediction. Count transitions between irreducible factors by
a determinant and rule out returns along proportional factors.
A repeated branch sequence forces a binary congruence.

***

**An explicit polynomial recurrence on a tail of one arithmetic
progression of samples forces the full orbit to repeat.**

## Statement

Use the positive shortcut map $T(2u)=u$, $T(2u+1)=3u+2$. For
integers $x,q,d,N\ge1$ and $b\ge0$, set $Y_i=T^{b+qi}x$ for
$i\ge0$. Let $c(t)$ be a nonzero real polynomial and let
$P(t,y_0,\ldots,y_{d-1})$ be a real polynomial. Suppose
$$
 c(i)Y_{i+d}=P(i,Y_i,\ldots,Y_{i+d-1}),\qquad c(i)\ne0
 \quad (0\le i<N).                                             \tag{1}
$$
Use total degrees, with $\deg 0=-\infty$, and put
$$
 V=2^{q(d-1)},\qquad E=2^{qd}\max(1+\deg c,\deg P),
 \qquad M=E(1+2E^2).
$$
If $Y_0,\ldots,Y_{N+d-1}$ are pairwise distinct, then
$$
 N\le (\log_2 3)V(M+1)+\frac{\log_2(Y_0+1)}{q}.                \tag{2}
$$

For each fixed $x,b,q$, the full orbit of $x$ is eventually
periodic if and only if some fixed $d,c,P$ as above satisfy
the equality in (1) for every sufficiently large $i$.

## What it says

The bound applies even if the coefficients are chosen after
seeing the samples. It includes inhomogeneous linear recurrences
with polynomial coefficients in time and nonlinear polynomial
rules in the preceding states. Only the sampled states need to
be distinct. No estimate on the growth rate of an escape is needed.

## What it does not give

The rule must specify a unique output wherever it is tested.
For $q=1$ every orbit satisfies the implicit equation
$$
 (2Y_{i+1}-Y_i)(2Y_{i+1}-3Y_i-1)=0.
$$
This equation leaves the branch unspecified. The result gives
no way to construct (1) for a general start. Every cycle
satisfies an explicit rule, regardless of its period.

## What was on file and what is new

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]
characterizes periodic tails by rationality of the full orbit
series for a family of affine maps.
[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_index|L14153]]
gives a natural boundary for the full series of an escaping
positive shortcut orbit.
[[theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits/_index|L4335]]
treats constant-coefficient linear recurrences for a different
integer map, with the multiplier $p\ge3$ on the even branch.
Here the finite estimate applies directly to nonlinear predictions
on a single progression of shortcut dates.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library cards for polynomial
prediction, polynomial recurrence, P-recursiveness, D-finite
series, subsampling and recurrences on arithmetic progressions,
including the forms $c(i)Y_{i+d}$ and $Y_{i+d}=P(i,\ldots)$.
There was no external literature search.

## Standing

Proved at tier 0. The statement and argument come from working
notes on polynomial prediction. Two readers (Astra), separate
from the writer and the card author, checked the transition
count and the final repetition argument. The card author derived
the full bound and equivalence. No verification record is filed.

**Dependency roles.** The proof uses elementary polynomial
algebra and the shortcut formula. The linked results serve
only as comparisons.

## How to verify

In the [proof](_proof.md), check why an integral branch formula
fixes the whole word and why the first edge determines the
substitution between consecutive events. Check the determinant
at a drop in degree and the centered polynomial on a return.
Finally count the forced dates before the first repeated vertex
in the last run. No computation is required.

## Roadmap

The finite estimate and the equivalence are proved. The
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/mt2_holonomic_upgrade/_index|question about holonomic orbit series]]
motivates the linear case with $q=1$. To exclude
escape by (2) one would need to produce a rule on sufficiently
many dates to exceed the bound for its own order and degrees.
