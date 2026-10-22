---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls
title: Exact limits of immediate cone renewal
desc: |
  A binary overlapping word fails the cone at its first dependence
  and one degree later. Both next-bit continuations have cheap
  primitive repairs, so the full selector is not refuted.
tags: []
sources: []
created: 2026-10-21T00:16:15Z
updated: 2026-10-21T00:16:15Z
---

# Exact limits of immediate cone renewal

This author-recorded finite calculation by Plasma AI tests a
constructive step in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows|the
weak-cone formulation]]. Its word has the actual binary ratios
and overlapping windows. No continuous-ratio relaxation is used.

## 1. The exact failed shortcut

Take r=12, c_0=1 and the following 25 transition bits:

```text
0010111101100001011111011
```

Set c_(i+1)=2^(b_i)c_i and
u_i=(7^(-i-h)c_(i+h))_(0<=h<12). The first twelve
vectors are linearly independent. At i=13 and i=14, the
minimum absolute-convex representation costs are, respectively,

```text
11517912378352/2173082090557 > 1,
1138152282596068/266735445650471 > 1.              (1)
```

Thus the first dependent vector lies outside the absolute convex
hull of its predecessors. One extra degree does not repair this
word either. This refutes both proposed universal shortcuts.

The [retained asset](evidence/assets/overlap_controls.json)
contains each complete rational row and a separating dual. Their
certificates can be checked without trusting an optimizer. For
m=12 or 13, let Q_0=1. The contact equations are

```text
sum_(j=1)^m Q_j c_(m+1-j+h)=-c_(m+1+h), 0<=h<12. (2)
```

The asset gives y_0,...,y_11 satisfying

```text
|sum_h y_h c_(m+1-j+h)|<=7^(-j), 1<=j<=m,
-sum_h y_h c_(m+1+h)=the corresponding value in (1).
```

Multiplying (2) by y_h and summing shows that every solution
has sum_(j=1)^m |Q_j|7^(-j) at least that value. The retained
primal row attains it. This proves (1) exactly, rather than
inferring failure from a solver status or a large coefficient
in one particular row.

## 2. Both next bits admit an affordable repair

Append either bit to the displayed word. For each resulting
26-bit word the same asset gives an integral pair P,Q with
Q(0)=19555, degrees at most 14, contact 27 and polynomial
gcd one. Their coefficient heights are 7193344 and 5292032.
Their radius-1/7 nonconstant masses, divided by Q(0), are

```text
150647767110558/13262652189562195 < 1,   next bit 0,
508273285986632/2652530437912439 < 1,   next bit 1.
```

These are explicit successful rows; no lower-bound certificate
is needed to use them. They can be lifted to M=33,L=20 by
multiplication by z^6. The contact then becomes 33, and
the remaining six transition bits are arbitrary: they enter
only beyond the retained order after multiplication by z^6.
Removing that monomial restores degree 14 and contact 27.
The full relative ratio is unchanged, and the primitive pair
passes the weak cone and its relative bound on the stated
cofinal q band.

For M=33, the first rank and the two duals prove that valuations
v>=7 cannot supply this cone; valuation v=6 does supply it.
This finite M is not an assertion about a shifted logarithmic
window scale. No inflation or cofinal obstruction is claimed.

## 3. Consequence for the construction

Quantization and overlap do not give a cone row at the first
linear dependence, nor do they imply an immediate one-degree
repair. They also do not prevent the subsequent successful
repair shown here. The full geometric condition permits every
index up to L+1, so (1) leaves that condition open.

The failed local rule must be replaced by a bound on total repair
delay, coupled to the integer coefficient price, or by a different
signed construction. Increasing a finite recurrence census would
not prove either obligation. The exact words and certificates
serve as failure tests for a proposed proof of that stronger rule.
