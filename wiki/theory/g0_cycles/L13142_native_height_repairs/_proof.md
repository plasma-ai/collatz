---
name: theory/g0_cycles/L13142_native_height_repairs/_proof
desc: "An eighteen-letter binary obstruction has a height-two repair; a seventeen-letter peak obstruction has a nonpeaked repair. Complete argument and exact finite domain."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# theory/g0_cycles/L13142_native_height_repairs/_proof

***

## Binary obstruction and height-two witness

The eighteen-letter source has $D=686321335$, $G=91595$
and $c=7493$, computed from its exact cyclic numerator.
Enumerate every binary tuple with $H_0=1$, at least one zero,
and $e_i+H_{i+1}-H_i\ge1$, including the seam. There are
13823 such tuples. Direct weighted sums and an independent
full-residue automaton find none with
$\sum_iw_iH_i=0\bmod91595$.

The following normalized profile is admitted:
$$
H=(2,2,1,0,1,0,1,1,1,1,0,2,1,0,0,1,1,1).
$$
Its target word is
$$
f=(1,1,1,2,1,3,1,1,2,1,3,1,1,1,3,2,2,3),
$$
and its states are
$$
\begin{aligned}
Y={}&(13291,23683,39271,62653,48863,77041,\\
&29827,48487,76477,59231,92593,35659,\\
&57235,89599,138145,52741,41429,32945).
\end{aligned}
$$
Every row $2^{f_i}Y_{i+1}=3Y_i+7493$ is checked exactly.
The normalized carry $2^HY-X$ is a nonnegative integer
vector with charge $7493(2^H-1)$, and its weighted
numerator pays the full determinant, not a proper factor.

## Peak obstruction and nonpeaked witness

For $e=(1^8,2,2,1^5,3,7)$, exact native reconstruction gives
$D=5077565$, $G=355$, $c=14303$, minimum 386593 and maximum
43968211. By L13141, every normalized legal profile has
$\max H\le A-K=10$. For each $h=1,\ldots,10$, the full-G
automaton exhausts heights in $[0,h]$, anchored $H_0=h$,
with a zero and both local and seam legality. No such
profile is admitted. This covers every normalized peak.

Remove the peak requirement and use
$$
H=(2,2,2,2,2,2,2,2,2,1,0,1,1,1,3,4,4).
$$
The target word is
$(1^{10},2,1,1,3,2,3,5)$, and the exact cost is
$C=409540425$. It is divisible by $G=355$ and is smaller
than $G(2^2-1)386593=411721545$.
The literal target starts at 385057 and has maximum
38863411. All seventeen states and carries are retained in
[native_witnesses.json](../../../research/g0_cycles/source_context_carries/profile_selection/evidence/assets/native_witnesses.json);
each recurrence, height relation and full determinant is
recomputed. L13141 also gives the strictness implication
directly from the cost.

These are obstructions to two restricted native suppliers,
with exact repairs outside them. They do not provide an
ordinary nontrivial source or an ordinary existence theorem.


The [[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence entry point]] reruns the stated finite checks under optimized Python.
