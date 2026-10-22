---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_model_bridge
title: Binary continuation does not supply the finite-model root bound
desc: |
  A symmetric-square recurrence proves continuation only at
  quadratic contact length. Explicit affordable models disprove
  the linear-contact continuation shortcut needed by this route.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# Binary continuation does not supply the finite-model root bound

***

This author-recorded argument by Plasma AI tests the primitive-model
branch of the [relative-width sketch](_index.md). That branch needs
a root bound for a rational model of a finite binary window. An
attempt to obtain it by first proving infinite binary continuation
fails at the relevant degree-to-contact ratio. The root bound itself
is not refuted by this failure.

## A valid finite-to-infinite implication

Let P/Q be a reduced rational series with Q(0)=1, constant
coefficient c_0=1, and deg P<delta, deg Q<=delta. Its coefficients
are the output of a delta-dimensional companion recurrence, starting
at index zero; padding a smaller denominator permits zero eigenvalues.
Define

```text
a_n=(c_(n+1)-c_n)(c_(n+1)-2c_n).
```

The symmetric-square companion state has dimension
T=delta(delta+1)/2, and a_n is a linear functional of that
state. Cayley-Hamilton gives a recurrence of order at most T
for a_n. Therefore T initial zero values force all a_n=0.
If c_0,...,c_(M-1) have the exact binary adjacent ratios and
M-1>=T, all subsequent ratios are binary as well: induction
from c_0=1 makes every c_n positive and each next value either
c_n or 2c_n.

Then c_n<=2^n for every n. The series is analytic on |z|<1/2,
so its reduced denominator has no root in that disk. This would
be more than sufficient for the real-root estimate in
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]].
Polynomial initial transients can be handled by starting after
them, at the cost of their exact prefix length. They do not turn
the quadratic threshold into a linear one.

For the missing common-function branch the known degree allowance
is delta+v<=M-L-1+O(M/d), of linear order in M. It does not
imply M-1>=delta(delta+1)/2. Thus the valid companion argument
does not prove the required root theorem in that range.

## The desired linear continuation shortcut is false

The binary-feedback family in
[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]]
gives an exact failure, without a new recurrence search. Take
its feedback B(t)=1+t and, for any h>=49, put

```text
M=6h-6, t=2z^2,
Q=(1-t)(1-t^h(1+t)),
P=(1+z)(1-t^h(1+t))+z t^(h-1)(1-t).
```

The pair is primitive and coprime, deg Q=delta=2h+4,
deg P=delta-1, and has height exp(O(M)). Its first M
coefficients have binary adjacent ratios. In fact the first
forbidden transition occurs only at index 6h+1, where the
new coefficient is three times its predecessor. These are the
exact formulas and first-forbidden-ratio conclusion of L754.

Here delta<=M-floor(5M/8)-1 and M/delta tends to 3.
So even a model in the small-degree common-function range can
have a long exact binary prefix without being an infinite binary
model. The same rational function cannot be identified with an
infinite binary model from this contact. The successful relative
estimate for this same family is not in doubt; L754 gives it directly.

The [coupled-clock control](coupled_clock_control.md) strengthens
this failure to every fixed linear continuation threshold. For
consecutive coprime clocks j,j+1 it gives a proper primitive
model with delta=4j, coefficient height exp(O(delta)), and
an exact binary prefix of length

```text
M_0=delta^2/8+delta/2-1.
```

The next ratio is three. For j>=6 this is also in the
small-degree common-function range; indeed every admissible row
shares the same rational function by contact uniqueness. Its
denominator roots all have modulus 1/sqrt(2), so it passes
relative escape directly. This shows that the quadratic order
of the sufficient continuation threshold cannot be replaced by
a linear one, even though the desired finite-model root bound
survives on this entire family.

## Consequence for the root route

The attempted chain was finite binary contact, then infinite binary
continuation, then analyticity on |z|<1/2, then relative escape.
Its middle implication fails at the required linear contact
scale. Increasing the coefficient budget does not repair it.

A surviving version must prove the weaker root or sign estimate
directly from the finite binary contact and the available integer
price, without requiring infinite continuation. Continuous ratio
bounds are insufficient by the existing continuous control. No
binary finite-window counterexample to that direct root assertion
is established here, and the formal common-function reduction is
still a separate open premise of the owning sketch.
