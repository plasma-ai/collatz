---
name: theory/models_computation/burst_compression/L9951_origin_index_eight_repair/_proof
title: "Certificate for the origin index and its repairs"
desc: "An invertible minor modulo eight and nine actual polynomial lifts certify the complete boundary index."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Certificate for the origin index and its repairs

***

The word is the absolute Thue--Morse window at indices $49,\ldots,71$.
All polynomials and selected coefficient equations are retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/_index|the evidence assets and exact checker]].
Here $E=68\cdot8^2+46\cdot8=4720$ and
$V=120\cdot8^2+75\cdot8+7=8287$.

Select the recorded $828$ equations and $828$ pivot columns of $C_{56}$.
The checker recomputes this submatrix from the monomial equations and
verifies its inverse modulo eight by multiplication on both sides.
Solving these selected equations gives a relaxed kernel modulo eight.
The inverse image in $\mathbb Z^9$ of its free-constant image has index
eight, computed by integer HNF after adjoining $8I_9$. Every actual
integral polynomial solution lies in this relaxed image. Hence its
actual origin image has index at least eight, in the divisibility sense.

Nine retained integer polynomial rows satisfy every equation of
$TR=0$, have degrees at most $56$, and their free constant determinant
has absolute value eight. Their image is contained in the actual image.
The two index divisibilities force equality. The same constant matrix
has rank eight modulo two. Its rational rank is nine, proving the
claimed failure of automatic mod-two lifting.

For these same nine rows, the own-degree leading matrix has rank nine
modulo three. Full homogenization gives independent integer vectors in
the original local kernel. Direct arithmetic checks coefficient height
$647443973$, evaluated maximum bit length $206$, and

$$5H3^{4720}2^{597}<2^{8287}.$$

This is the repair at the original cutoff. It distinguishes the mod-two
boundary condition from the weaker independence actually needed.

The retained degree-$57$ family has coefficient height $35$, full
constant rank modulo two, and free constant determinant of absolute
value $51$. The degree-$56$ rows also belong to $M_{57}$. Together
their constant images generate all $\mathbb Z^9$: the index divides
both $8$ and $51$, whose gcd is one. Thus the complete degree-$57$
image is unit, not merely odd. The selected nine degree-$57$ rows alone
are independent at $8/9$ and satisfy

$$5H3^{4720}2^{618}<2^{8287}.$$

No general claim that one extra degree always repairs an image is made.
