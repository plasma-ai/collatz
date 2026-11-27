---
name: theory/g0_cycles/L2645_fixed_residual_331_bounds/_proof
desc: "An ordinary two-letter source with residual 331 has minimum at least 14609375450014855200767 and odd period at least 6667214361676. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2645_fixed_residual_331_bounds/_proof

***

## Integer high states

[[theory/g0_cycles/L2641_two_letter_state_residual/_index|The actual-state
residual law]] makes z_i=(x_i+1)/(2J) positive integers, with

```text
low:  2*z_(i+1)=3*z_i,        z_i even;
high: 2^31*z_(i+1)=3*z_i+331, z_i odd.
```

If a high state w is followed by a low run of length a>=0, its next
high state is F_a(w)=3^a*(3w+331)/2^(31+a). Exact parity gives
a=v_2(3w+331)-31. Every high state is congruent to
w_0=1431655655 modulo 2^31, since 3w_0+331=2^32; positivity gives
w>=w_0. The exact integer inequality

```text
(2^81-3^51)*w_0 > 331*3^50
```

implies F_50(w)<w for all w>=w_0. Since F_a(w) increases with a,
the same holds for every a<=50. At the smallest high state the next
high state cannot be smaller. Its outgoing run therefore has a>=51,
and 3w+331>=2^82. It follows that every high state is at least

```text
w_min=(2^82-331)/3=1611901092819505566274791.
```

Every state immediately after a high row is thus at least 2^51.
All low rows increase z. Every phase lies after a high row followed
by zero or more low rows, so every original state is at least

```text
m_0=2^52*J-1=14609375450014855200767.
```

This argument uses actual positive integer high states, not merely
rational numbers with the same two-adic and three-adic valuations.

## Exact count restriction

The source product and log(1+t)<t give

```text
0 < A/K-log_2(3)
  = (1/K)*sum_i log_2(1+1/(3x_i))
  < 1/(3*m_0*ln 2).
```

Write A=K+30n, where n is the number of high rows. L2641 also gives
ord_331(2/3)|K. This order is eleven: the eleventh power is one and
the element is not one. Thus K=11h and

```text
(11/30)*(log_2(3)-1) < n/h
 < (11/30)*(log_2(3)-1) + 11/(90*m_0*ln 2).
```

Here is a finite exact certificate for a rational denominator bound.
For 0<z<1 define

```text
L(z)=2*sum_(j=0)^119 z^(2j+1)/(2j+1),
U(z)=L(z)+2*z^241/(241*(1-z^2)).
```

The positive series for log((1+z)/(1-z)) shows that L is a strict
lower bound and U a strict upper bound. Put l_2=L(1/3), u_2=U(1/3),
l_3=L(1/2), u_3=U(1/2). Exact rational arithmetic verifies

```text
11746225569/54764468839
  < (11/30)*(l_3/u_2-1),
(11/30)*(u_3/l_2-1+1/(3*m_0*l_2))
  < 118256120626/551345927677.
```

The outer fractions are Farey neighbors: their cross determinant is
one. For neighbors p/q<r/s, any integer fraction n/h strictly between
them has h>=q+s. Indeed the positive integers r*h-s*n and q*n-p*h
obey h=q*(r*h-s*n)+s*(q*n-p*h). This does not require n/h to be reduced.
Here h>=606110396516, hence K>=6667214361676. All displayed
integer and rational inequalities are recomputed by the shared evidence.
No logarithm rounded in floating point or external measure is used.

## What the bound does not prove

For arbitrary high-run words, composition still gives only a rational
anchor C/(2^A-3^K). The run product and both valuation laws can hold
without integer anchoring. All 38 two-high and 5717 three-high words
in the declared bounded coprime test have this defect. None reaches
the necessary ordinary minimum. This bound does not make arbitrary
run count finite or construct a lower-rank ordinary target.

For the changed-forcing control (31,31,1^75), the high-row constant is
331*b with b=526341684176528921673310337912784756839. Replacing
that constant by 331 would discard the hypothesis that makes this
bound an ordinary-source statement.
