---
name: theory/g1_tower/L3196_slow_h1_no_integer_realizer/_proof
desc: Distinct deep integer entries exclude the slow balanced formal H1 word while preserving its positive-real construction.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# theory/g1_tower/L3196_slow_h1_no_integer_realizer/_proof

***

The general statement follows from
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195's subpolynomial carry bound at pd anchors]].
If $P_i\le C i^{\alpha_0}$ eventually, choose
$0<\epsilon<1-\alpha_0$. Then
$y_{c_i}=YP_i\Omega_{c_i}=O(i^{\alpha_0+\epsilon})$.
The first $R$ selected states are distinct positive integers, but their
maximum would be $o(R)$, an impossibility.

[[theory/g1_tower/L3185_slow_formal_h1/_index|L3185 proves that every anchor of the stated word is pd and that its multiplier is of square-root order]].
An integer realization would have its positive real trajectory, which
diverges, and so would contradict the general assertion.

## Direct sparse-counting proof for the stated word

There is a separate elementary exclusion not requiring the grouped-gap
theorem. L3185 gives $y_i=O_Y(i)$ and $d_i\to\infty$. In an integer
realization these anchor values would be distinct. For any fixed
$q=2^s$, all sufficiently late $y_i$ would be positive multiples of $q$.
If $y_i\le C i$, then $R-O(1)$ such multiples would lie below $CR$.
Choose $q>C$ and let $R$ tend to infinity.

An explicit version follows from the bounds
$P_i<2\sqrt{i+1}$ and $y_i/P_i\le Y+4\sqrt{i+1}$ in L3185.
Set $R=2^{4k-1}$ and use $R\le i<2R$. These $R$ depths are at least
$k+3$, and every corresponding real value is at most
$2^{2k+1}Y+2^{4k+3}$. If they are distinct positive integers with the
prescribed depths, their maximum is at least $2^{k+3}R$. Therefore

$$
Y\ge2^{2k+1}(2^k-2).
$$

No fixed positive integer $Y$ satisfies these inequalities for all $k$.
Independently chosen finite realizers can grow with $k$ and are not
excluded. The real trajectories and all formal-word assertions of
L3185 remain valid.

## Controls and limitation

Distinct positive multiples of $2^s$ are the decisive arithmetic input.
An auxiliary positive real trajectory cannot supply them. The cycle
controls repeat states and have bounded depths. The particular floor
construction balances the multiplier three; its square-root multiplier
statement is not transported to five. Fast multipliers, including the
increasing one-even-gap ramp, are not excluded by this theorem.
