---
name: theory/g2_divergence/L11089_ordinary_arc_equivalence/_proof
title: "Ordinary binary paths and rational-power arcs \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Ordinary binary paths and rational-power arcs — argument

***

Put x=b/a and r=a/b. Along a binary path with M=a-b,

```text
y_n=xi*r^n-f_n,
f_n=(1-x)*sum_(j>=0)e_(n+j)*x^j.
```

Here 0<=f_n<=1. A constant-zero tail would require its initial
positive state to be divisible by arbitrarily high powers of b;
a constant-one tail gives the same contradiction for y+1. Hence
0<f_n<1. If e_n=0 then f_n=x*f_(n+1)<x and y_n=0 modulo b.
If e_n=1 then f_n=1-x+x*f_(n+1)>1-x and y_n=-1 modulo b.
For eta=xi/b these two cases place eta*r^n strictly within1/a
of an integer.

Conversely set g_n=floor(b*eta*r^n) and f_n={b*eta*r^n}.
The arc condition gives either g_n=0 modulo b and 0<=f_n<x,
or g_n=-1 modulo b and 1-x<f_n<1. The integer
D_n=b*g_(n+1)-a*g_n=a*f_n-b*f_(n+1) is, respectively,
a multiple of b in(-b,b), hence0, or congruent to a modulo b
in(a-2b,a), hence a-b. Thus the binary recurrence follows.
All g_n are nonnegative. If one were zero, the forced zero digit
would make all later g_n zero, contradicting eta*r^n tending to
infinity. Therefore all g_n are positive. The bounded f_n also
shows xi=b*eta by the limit g_n/r^n. Endpoint alternatives in a
half-open arc can only produce a forbidden constant tail, so they
do not create additional positive infinite sources.

The two residues0 and-1 modulo b differ. Thus g_0 determines
every digit and state, and the limit determines eta uniquely.
There are at most countably many ordinary survivors. The real-tail
iterated system, which admits every formal binary sequence, does
not contradict this. Multiplication by a noninteger rational on
R/Z depends on the integer representative; it is not a single
well-defined circle map from which ordinary realizability follows.

For (2187,2048,1), put z=139y. Then
2048z'=2187z+139e and 139=2187-2048. The preceding equivalence
applies, with the additional initial condition z_0=0 modulo 139.
It persists because 2187=2048 modulo 139 and 2048 is invertible
modulo 139. Conversely division by 139 recovers the original path.
In the consumer xi_z=139xi_y, S_z=139S_y and P_z=139P_y.
Nonzero charges lie in139Z, so comparison must be with 139,
recovering exactly the unscaled price. No gain is created by the
normalization. GE retains its separate coset106 modulo 115;
the 9/8 normalization needs no additional coset.

This equivalence imposes no complexity ceiling or termination estimate.
It leaves each literal language open. The complete-three and
complete-five analogues retain their actual prices, and the signed
cycle control lacks the positive offset used here.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
