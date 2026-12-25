---
name: theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags
desc: |
  On a common escaping component the lag between a start and
  a moving multiple has a continuous part and an atom. Division
  by a power of two moves the atom to a negative lag. The
  signed comparison along a chain has a cubic error bound.
tags: []
sources: []
id: L14553
statement: |
  Assume the finite-place rational Subspace Theorem. Use positive
  T(2x)=x, T(2x+1)=3x+2. For components under meeting at arbitrary
  dates let e=sum d_E and Q=sum d_E^2 over escaping components
  with natural densities d_E. Set B=log_2 X, theta=log_2 3,
  gamma=1-theta/2, p=theta/gamma^(3/2). Take positive integers
  m with m/sqrt B tending to c>0. Sample u uniformly through X.
  Take v=3^m u, a=0, or v=floor(3^m u/2^l) plus a uniformly
  bounded integer depending on u mod 2^l, l=theta m+O(1)
  integral, a=theta c. Omit nonpositive v. Put h=(c-a/2)sqrt gamma
  and f_h(z)=(exp(-(z-h)^2)-exp(-(z+h)^2))/sqrt pi for z>0.
  On a common escaping component put R=j-i at any T^i u=T^j v.
  The law of R/sqrt B restricted to this event without
  renormalizing converges weakly to an atom e(1-erf(h)) at -a
  plus Q times the image of f_h(z) dz under z -> pz-a.
  For fixed s>0 let H(x,y) indicate T^(t+k)y=T^t x for some
  integer 0<k<=s sqrt B minus the reverse indicator, t=ceil(6B).
  Set Z_m=sum_(i=0..m-1) H(3^i u,3^(i+1)u)-H(u,3^m u).
  Then E|Z_m| << m^3/B^(3/2) for every 1<=m<=sqrt B.
  For m/sqrt B tending to c>0, h=c sqrt gamma, A=s/p,
  E Z_m tends to Q times
  (2h(1-exp(-A^2))/sqrt pi - integral_0^A f_h(z) dz).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14125, L14135, L14311, L14548, L14552]
created: 2026-12-24T06:33:42Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_proof|_proof]]: Vary the time left in a fair comparison to determine the gap
law. Two bounded visits give the lag on escaping paths. Strip
the halving steps before applying the comparison to a rounded
multiplier. Bisect the chain to bound the total error.

***

**If an escaping component exists, multipliers approaching one
can give an atom at a negative meeting lag on the square root
scale. The atom comes from pairs that agree after the halving
times are aligned.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the positive
shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Group paths meeting at
possibly different dates into components. For their natural
densities $d_E$ put
$$
 e=\sum_{E\text{ escaping}}d_E,\qquad
 Q=\sum_{E\text{ escaping}}d_E^2 .
$$
Escape means tending to infinity. Put $B=\log_2 X$,
$\theta=\log_2 3$, $\gamma=1-\theta/2$ and
$p=\theta/\gamma^{3/2}$. Let positive integers $m$ satisfy
$m/\sqrt B\to c>0$. Draw $u$ uniformly from the positive
integers through $X$. Use either choice below.

* Take $v=3^m u$ and $a=0$.
* Take an integer $\ell=\theta m+O(1)$ and put
  $v=\lfloor 3^m u/2^\ell\rfloor+b(u\bmod 2^\ell)$,
  $a=\theta c$. The integer function $b$ can vary with $X$
  under a common absolute bound. Omit inputs giving $v\le0$.

On a common escaping component write $R=j-i$ for any
$T^i u=T^j v$. This is unique since the common path has no
repetition. Put $h=(c-a/2)\sqrt\gamma$ and
$$
 f_h(z)=\frac{e^{-(z-h)^2}-e^{-(z+h)^2}}{\sqrt\pi}
                    \qquad(z>0).
$$
The law of $R/\sqrt B$ restricted to this event, without
renormalizing, converges weakly to
$$
  e(1-\operatorname{erf}(h))\delta_{-a}
     +Q\,(z\mapsto pz-a)_*\big(f_h(z)\,dz\big).                \tag{1}
$$
Here the star denotes image measure and
$\operatorname{erf}(h)=2\pi^{-1/2}\int_0^h e^{-z^2}\,dz$.

**A chain of multipliers.** Use the unrestricted sample of
$u$. Fix $s>0$, put $t=\lceil6B\rceil$ and let $H(x,y)$ be
the indicator of $T^{t+k}y=T^t x$ for some integer
$0<k\le s\sqrt B$, minus the reverse indicator. Put
$$
 Z_m=\sum_{i=0}^{m-1}H(3^i u,3^{i+1}u)-H(u,3^m u).
$$
For every $1\le m\le\sqrt B$,
$$
                  \mathbb E|Z_m|\ll m^3 B^{-3/2}.              \tag{2}
$$
For $m/\sqrt B\to c>0$, with $h=c\sqrt\gamma$ and $A=s/p$,
$$
 \lim\mathbb E Z_m
  =Q\left(\frac{2h}{\sqrt\pi}(1-e^{-A^2})
                         -\int_0^A f_h(z)\,dz\right).          \tag{3}
$$

## What it says

The continuous part has mass $Q\operatorname{erf}(h)$.
The second choice permits $3^m/2^\ell\to1$ along convergents
of $\theta$. The mass at $-\theta c$ is positive exactly when
$e>0$. In (3) the coefficient of $Q$ has a strictly positive
cubic leading term as $c$ decreases to zero. Thus if escape occurs, the
cubic order in (2) is attained in this iterated limit.

## What it does not give

Weak convergence here gives no convergence of unbounded
first moments. The conclusions do not exclude escape or
additional cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
already gives independent limiting labels on permanent
disagreement with moving initial gap. The fixed affine
comparison in
[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]]
uses two finite lists. Here (1) recovers the lag distribution
at a moving multiplier and the shift after division by a power
of two. The same distribution gives the loss in (3).

**The search behind "new".** The comparison covers the theory
pages on coalescence, affine pairs and meeting times and the
paper sections on pair laws and several tracks. It concerns
this corpus only.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) gives the
moving gap calculation, the change of clocks and the chain bound.

**Dependency roles.** We use the component law in L13778, the
progression comparison in L14125, the moving gap estimate in
L14135, the restart in L14311, the fixed edge limit in L14548
and the uniform triple estimate in L14552. The proof identifies
the relevant estimates.

## How to verify

Check the mass of the fused pairs, the direction of the lag
shift and the three-track estimate at each subdivision scale.

## Roadmap

A bound smaller than cubic in (2), uniform as the limiting
ratio decreases to zero, would exclude escape by (3).
Such a bound remains open.
