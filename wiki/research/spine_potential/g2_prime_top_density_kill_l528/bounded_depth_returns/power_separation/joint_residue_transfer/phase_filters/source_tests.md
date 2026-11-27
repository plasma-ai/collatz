---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/source_tests
title: Real intervals and the reciprocal-base obstruction
desc: The actual homogeneous-pair shadows fail the small-width hypotheses, and a rational reciprocal expansion need not be eventually periodic.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Real intervals and the reciprocal-base obstruction

***

These are applicability tests, not imported separation theorems. The
homogeneous-pair dictionary and its broader source account are retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/_index|the rational-base path analysis]] and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|its source comparisons]].
The formulas below identify the precise failed hypotheses and an elementary
counterexample to a proposed reciprocal extension.

## The real windows have their actual widths

For successive mixed pairs the endpoint recurrence is

```text
128 z_(j+1)=243 z_j+136+36 epsilon_j, epsilon_j in {0,1}.
```

The inverse maps preserve the interval [136/115,172/115]. Their images
overlap, so this real attractor is an interval rather than a separated
two-piece set. For a hypothetical infinite ordinary chain, write
z_j=c(243/128)^j-rho_j, where rho_j belongs to this interval.
The fractional parts of c(243/128)^j therefore lie in
[21/115,57/115], of width 36/115.

After the first macro, every continuing D chain has z=-4 modulo nine
and z=0 modulo four. Thus v=(z+4)/36 is an integer. With
y=115v-9=(115z+136)/36, the recurrence is

```text
128 y_(j+1)=243 y_j+115 epsilon_j, y_0=106 modulo 115.
```

Its normalized shadow has fractional window
(106/115,107/115), of width 1/115. The alternative nearest-integer
shadow is an arc of width 2/243, not 1/243.

For p=243,q=128, the relevant exact tests of
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto--Lagarias--Pollington Theorems 1.1, 1.2 and 1.4]]
are as follows. Theorem 1.1 requires width at most 1/q. Both 36/115
and 1/115 exceed 1/128. Theorem 1.2 requires
qt-1<=(p-q)s<=q-pt. The wide interval fails its lower inequality:
4493/115>21. The normalized interval satisfies

```text
13/115 <= 106 <= 14477/115.
```

Its consequence is at most one admissible shadow in each unit interval,
not emptiness. Different positive original roots occupy different height
intervals, so this uniqueness does not bound them. Theorem 1.4's spread
lower bound 1/p=1/243 is smaller than each relevant width and gives no
contradiction. These are checked statement-level applications; no source
proof is newly verified here.

The quinary mixed-pair recurrence likewise has a short real confinement
interval, [264/2997,564/2997], despite its different multiplier 3125/128.
Real convergence by itself supplies no distinction between the intended
base-three exclusion and this control.

## The p-adic orientation cannot be reversed for free

[[../library/frougny_klouda_2012_padic_rational_base/_index|Frougny--Klouda Theorem 3.26]]
uses p>q and a field whose prime divides p. At p=243,q=128 this
is Q_3, with a real contraction in its division algorithm. The original
source constraint here instead uses the reciprocal series in Q_2.
Interchanging p and q violates p>q. Rationality of that reciprocal
series does not by itself imply eventual periodicity.

There is a direct full-alphabet counterexample. Put s_0=-1 and define

```text
a_j=the least residue of 243s_j modulo 128, 0<=a_j<128,
128s_(j+1)=243s_j-a_j.                                 (1)
```

All states are negative integers and s_(j+1)<s_j. Iterating (1),
and taking the limit in Q_2, gives

```text
-1=sum_(j>=0) (a_j/243)(128/243)^j.                     (2)
```

The remainder tends to zero dyadically because every s_j is integral.
If the digits were eventually periodic, their sum would be the same
rational number in Q_2 and in the reals, by the finite geometric-series
formula. In the reals the sum is positive: all digits are nonnegative
and a_0=13. This contradicts (2). Hence this rational reciprocal
expansion is not eventually periodic.

The first 32 digits are

```text
13,26,52,104,80,19,127,61,107,69,117,116,87,66,24,22,
64,54,99,105,77,5,22,39,65,48,25,10,17,48,47,16.
```

The [evidence](evidence/_index.md) checks the recurrence, final state
s_32=-1036669013 and equality (2) modulo 2^224. This is a
counterexample with the full canonical alphabet, not with digits {0,115},
and its original source is negative. It refutes only the unrestricted
reciprocal rationality-to-periodicity implication. Excluding a positive
ordinary fixed source with the special two-digit alphabet remains open.

Thus neither an interval uniqueness statement nor the source's forward
periodicity characterization supplies the required same-integer stopping
input. The sparse reciprocal problem and the full joint operator remain
outside these particular obstructions.
