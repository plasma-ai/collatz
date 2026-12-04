---
name: theory/models_computation/L9720_finite_source_escape_bound/_proof
title: "Proof of the finite source escape bound"
desc: "Native exponent prefixes are stable at precision greater than their cumulative exponent sum."
tags: []
sources: []
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:39:07Z
---

# Proof of the finite source escape bound

***

Write $S_i=e_1+\cdots+e_i$ and $S_0=0$. If
$v_2(x-x_c)>S_j$, the two native trajectories have the same first j
exponents. Indeed, inductively after i common steps their difference is
$3^i(x-x_c)/2^{S_i}$. Before step i+1, the difference between their
unhalved productions has valuation greater than
$S_j-S_i\geq e_{i+1}$. Adding a quantity of strictly greater valuation
does not change the valuation $e_{i+1}$ of the production at $x_c$.
This proves the induction, including the forbidden last exponent.

Here $v_2(x-x_c)=7+v_2(z-z_c)$ because
$93312=2^7 3^6$ and 13 is odd. Thus an admitted source cannot satisfy
$v_2(z-z_c)>S_j-7$. In particular it cannot equal $z_c$. Since
$az+c=a(z-z_c)$, additivity of valuation gives the second inequality.

The argument uses the finite prefix actually computed at the root. The
real sign of the root is irrelevant, and no eventual escape is inferred
from a negative fixed point. The same stability argument applies to other
odd multipliers; by itself it supplies no cycle-exclusion theorem.

For the application with A=PPQ, B=PQ, P=12122 and Q=1212122, the
production zero $z_c=-85223604420608/43046721$ has a forbidden A/B
prefix at step 34 with $S_{34}=53$. Its production coefficient has
valuation -45, so that production's exponent is at most one. In the
larger P/Q language the first forbidden step is 35 and $S_{35}=54$,
giving the weaker cap two. Both finite computations are reconstructed by
the linked evidence; neither compares ordinary sources with negative
real periodic orbits.
