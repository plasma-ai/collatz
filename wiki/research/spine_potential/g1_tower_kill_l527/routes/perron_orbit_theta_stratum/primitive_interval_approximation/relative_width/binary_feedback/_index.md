---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback
title: Binary feedback beyond the binomial class
desc: |
  Arbitrary feedback blocks give explicit affordable relative rows with
  general poles. Exact overlapping words rule out immediate cone renewal;
  the full binary selector and its integer price remain open.
tags: []
sources: []
created: 2026-10-21T00:16:15Z
updated: 2026-10-21T00:16:15Z
---

# Binary feedback beyond the binomial class

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence/_index|evidence/]]: Retained feedback words and rows, exact overlapping-window primal
and dual certificates, and the complete runtime input closure.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|overlap_controls]]: A binary overlapping word fails the cone at its first dependence
and one degree later. Both next-bit continuations have cheap
primitive repairs, so the full selector is not refuted.

***

This author-recorded construction by Plasma AI serves the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
sketch]]. It gives a priced family of general denominators and
tests a proposed constructive shortcut to the weak signed cone.
Neither result supplies arbitrary-word selection.

## 1. General poles with an explicit relative margin

[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]]
allows any binary feedback polynomial
B(t)=sum_(j=0)^p e_j t^j with e_0=e_p=1 in the range

```text
M>=288, L=floor(5M/8), h=ceil((M+1)/6),
1<=p<=floor((M-L-2h-3)/2).
```

Set t=2z^2 and

```text
Q=(1-t)(1-t^h B(t)),
P=(1+z)(1-t^h B(t))+z t^(h-1)(1-t).
```

The rational identity

```text
P/Q=(1+z)/(1-t)+(z/t)[t^h+t^(2h)B+t^(3h)B^2+...]
```

gives the literal binary word: for
S={h} union {2h+j:e_j=1}, its consecutive bit pairs
are (1_(n+1 in S),1-1_(n+1 in S)). Take its first M-1
bits. The displayed integral pair has contact M, is coprime,
and has

```text
delta=deg Q=2(h+p+1), deg P=delta-1,
delta+L<M, C=2^(h+p+1),
N(Q)<2, Q(q)>=55/64 for 0<q<=1/4.
```

It therefore supplies strict relative escape throughout the
allowed q interval, at exp(O(M)) height. The normalized integer
kernel costs at most another factor 2^(L+1). No common power
of z or common evaluation factor remains to be priced.

The polynomial 1-t^h B(t) has a positive root theta in
(1/2,1), and theta is an algebraic unit. Its corresponding
denominator root rho=sqrt(theta/2) cannot satisfy
rho^r=2^(-s): that would make theta^r=2^(r-2s) a rational
algebraic unit other than one. Thus Q does not divide any
dyadic-binomial product, irrespective of the product's degree.
Contact uniqueness forces every competing degree-L row to retain
this pole after common-factor cancellation.

This constructs useful rows outside the entire class whose lack
of coverage is proved in
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]].
It also supplies an explicit exclusion from that class, with a
successful relative row on the same words. The word's many
complementary bit pairs remain prescribed. An arbitrary feedback
block is not an arbitrary full word.

## 2. Why this feedback form is not the uniform supplier

The construction has the stronger property N(Q)<2Q(0), hence
constant dominance even at radius 1/2. The exact three-run
family in
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]]
admits no contact row with that property after any allowed
monomial or common-factor removal. Consequently a universal
supplier confined to this strong cone is false, even if its
feedback polynomials, delays and coefficient prices are varied.

The failure concerns the maintained norm restriction. It does not
exclude more general coupled feedback with signed coefficients,
products whose norm is larger, or the weaker radius-1/7 cone.
The constructed general poles are stable: this is not a way to
hide an unstable mode while preserving a long binary prefix.

The replacement remains the weak cone in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows|the
overlapping-window formulation]], with its final integral price.
The [exact renewal controls](overlap_controls.md) show why one
cannot simply stop at the first dependence, or one degree later.
They also retain successful rows at the following degree, so those
failures are not obstructions to the full selector.

## 3. Remaining construction

For r=M-L-1 and u_i=(7^(-i-h)c_(i+h))_(0<=h<r),
the real geometric obligation is still an inclusion
u_i in aconv(u_1,...,u_(i-1)) for some i<=L+1.
The independent-coordinate relaxation loses the overlap and is
not an adequate hypothesis. Even with overlap, the first
available linear dependence can have weighted coefficient sum
larger than one.

A constructive proof must control how long signed repair can be
delayed within the available L-r degrees, and must bound the
integer height of a resulting row by D^(M/4)exp(O(M)).
Neither rational linear-program feasibility nor bounded real
coefficients pays its denominator. A fixed one-step repair rule
is refuted by the retained dual certificates. An adaptive rule
with a proved total delay and integer price remains unbuilt.

The alternative is a different general signed feedback
construction that supplies the full arbitrary word. The displayed
feedback family establishes that non-binomial poles themselves
are compatible with the required price and sign. It supplies no
decomposition of an arbitrary word into such blocks within the
degree budget.

The [evidence](evidence/_index.md) retains exact words, rows and
separating duals with a self-contained runtime closure. These are
author checks, not independent review. The inherited L824
normalization and moving-height fragments retain their accepted
tier-1 scope; the local contact-row implications here remain
author-recorded. This link has positive-realizer scope; L527
and uniform arbitrary-choice selection remain open.
