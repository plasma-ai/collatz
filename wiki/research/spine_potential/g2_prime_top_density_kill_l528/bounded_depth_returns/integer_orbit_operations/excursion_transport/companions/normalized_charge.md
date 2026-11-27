---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/normalized_charge
title: "Pole gaps and normalized terminal charge"
desc: "The exact normalization separates a bounded local pole gap from terminal reciprocal-clock charge."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:05:28Z
---

# Pole gaps and normalized terminal charge

***

Let $m=(n-1)/2$ and keep both full original multipliers $P_x,P_y$.
Write $K_x=(x+1)/P_x$ and distinguish the normalized defect $F$ from
the depth envelope:

$$
F=\frac{2(y+1)}{P_y}-\frac{x+1}{P_x},\qquad
a=\frac{P_y}{2P_x},\qquad
\delta=\frac{P_y}{2}F.
$$

In shifted coordinates each zero at time $t$ deposits $1/P(t)$.
Consequently on every synchronous interval the exact account is

$$
2W=E_x+F_{\rm end}-F_{\rm start},
$$

where $W$ is the output-even reciprocal-multiplier mass and $E_x$ the
input-even mass. A large normalized terminal defect need not be a large
pole gap: the multiplier $P_y/2$ remains part of their relation.

At an entrance $(a,\delta)=(1/6,-1/3)$, an input-one/output-zero step
gives $(1/18,1/3)$. During subsequent output zeros, $a$ is nonincreasing
and at most $1/18$. The exact update

$$
\delta'=(\delta+1-a'(1-\epsilon))/2
$$

keeps $1/3\leq\delta<1$. This follows at an input one by taking the
midpoint with 1; at an input zero, $a'=a\leq1/18$ and the lower
bound is at least $(1/3+1-1/18)/2>1/3$. Thus an excursion can keep
gap ratio three without bounding its normalized terminal defect.

The evidence constructs six ordinary original-source CRT fixtures for
$r=2,4,8,16,32,64$. Their exact words and formulas are in
`evidence/util/positive_gap_transport.py`, function
`check_terminal_charge`. It checks every literal input and output bit,
every original input multiplier at least one, the full reciprocal mass
less than five, the preceding account, and the gap bounds. These finite
fixtures alone assert no unbounded-family or infinite-source theorem.

Conversely, positivity gives a full source-height bound at an endpoint
where $\delta\leq1$:

$$
\frac{F}{K_x}=\frac{\delta}{y+1-\delta}\leq1.
$$

The denominator is positive because it equals $a(x+1)$, and
$y+1\geq2$. This pays by the complete original source height, not by
its reciprocal mass alone. The endpoint hypothesis is substantive:
the actual pair $n=7,m=3$ has all original input multipliers at least
one through time six, but then $x=10,y=2,\delta=7/6$.

These comparisons leave the local transport theorem intact. A finite
excursion is not its full logarithmic future guard, and supplies no
cofinal shallow anchors on one fixed integer pair.
