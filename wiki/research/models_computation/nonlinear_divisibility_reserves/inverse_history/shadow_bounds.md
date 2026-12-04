---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/shadow_bounds
title: "Real shadows and the integer lattice gap"
desc: "A nearest-integer dictionary, a narrower-band exclusion and exact failed bridges preserve the native coset."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Real shadows and the integer lattice gap

***

Write p=243,q=128,a=q/p,epsilon_j=9-d_j and y_j=115t_j-9. For an
infinite integral path put M_j=(y_j+epsilon_j)/q. Direct calculation gives

```text
q y_(j+1)=p y_j+115 epsilon_j,
q M_(j+1)-p M_j=epsilon_(j+1)-epsilon_j.
```

The limit C=lim (q/p)^j y_j exists and is positive. With
phi_j=C(p/q)^j-y_j, eta=C/q and z_j=eta(p/q)^j-M_j, one obtains

```text
phi_j=(1-a) sum_(k>=0) epsilon_(j+k) a^k,
p z_j=phi_(j+1)-epsilon_j,             |z_j|<1/p.
```

The strict inequalities fail only for an eventually constant extreme
tail, which would make an ordinary infinite path eventually periodic;
composition would then force divisibility of a fixed positive defect
by all powers of q, a contradiction.

Conversely, nearest integers M_j for a positive eta with |z_j|<1/p
give integral Delta_j=pz_j-qz_(j+1) in {-1,0,1}. No error can be zero:
it would force all subsequent errors to be zero and q^k to divide a
fixed positive M for every k. The signs determine
epsilon_j=1 when z_j<0 and give Delta_j=epsilon_(j+1)-epsilon_j.
Thus y_j=qM_j-epsilon_j is eventually positive and obeys the displayed
integer recurrence, in one preserved coset modulo 115.

This is an all-coset equivalence. Native t is integral only in the coset
y=106 modulo 115. Arbitrary symbolic words give bounded real errors
through the series, but not integer M_j and not that particular coset.
No converse from a one-way Z-number bridge is supplied by this observation.

## A smaller arc and its missing native bridge

[[theory/models_computation/L9912_narrow_rational_power_band/_index|L9912 excludes the symmetric band with half-width c/p]]
when c<1/(1+a^2). At 243/128 the threshold is
59049/75433>3/4, so total width 1.5/243 is excluded. The result is
self-contained and carries no claim of priority or optimality.

The native prefix d=(9,8,8,8) has boundary sequence

```text
38288915, 72689112, 137995736, 261976280, 497345594
```

and original values 1378400935,2616808027,4967846491,9431146075,
17904441379. Every symbolic completion satisfies
p z_0>=1-a^3=12251755/14348907>3/4. Thus local native compatibility
does not imply the smaller band. This is a finite bridge failure,
not an infinite native orbit and not a refutation of a possible eventual
narrowing theorem restricted to infinite integral paths.

At the wider constant c3=(1+a)/(1+a+a^2)=90153/106537<7/8, every
binary word avoiding 000 and 111 satisfies |pz_j|<=c3. Group the series
for phi into triples: the smallest allowed weighted triple is 001,
the largest 110. Summing the geometric progression gives
a^2/(1+a+a^2)<=phi<=(1+a)/(1+a+a^2), proving the bound.
Arbitrary concatenations of 01 and 10 already lie in this subshift,
giving 2^m words of length 2m. The real band therefore does not force
zero entropy. This concerns real symbolic shadows, not integer power orbits.

## Fixed-lag differences do not remove word entropy

For a lag g, actual differences t_(j+g)-t_j obey

```text
q D_(j+1)=p D_j-(d_(j+g)-d_j).
```

Given delta_j=epsilon_(j+g)-epsilon_j and the first g binary digits,
recover all later digits by epsilon_(j+g)=epsilon_j+delta_j. Every
difference word has at most 2^g preimages. Thus for factor counts
P_delta(m)>=P_epsilon(m+g)/2^g. A fixed lag cannot by itself remove
positive factor entropy. A new integer estimate for the difference path
is still possible, but the recoding does not provide it.

The exact finite evidence checks periodic shadows through length 10,
the native 9888 witness, and all binary words of length 14 at lags
1,2,3,4. The respective image counts are 16383,16129,14415,11025;
the maximal fibres are 2,4,8,16. These tests do not produce an infinite
integral shadow.

## Equal windows give an actual integer size inequality

If two m-letter windows agree at positions i<j in one native chain,
their sources lie in the same cylinder modulo q^m. Increasing positive
states give q^m<=t_j-t_i<=lambda^j t_0. Thus

```text
log_2 t_0 >= 7m-alpha*j.
```

If a B-letter history has factor complexity P(m)<=kappa*m and
(kappa+1)m<=B, pigeonhole among its first P(m)+1 windows gives j<=kappa*m.
Hence log_2 t_0>=(7-alpha*kappa)m. For
m=floor(B/(kappa+1))>=1 and kappa<7/alpha, this becomes

```text
log_2 t_0 >= ((7-alpha*kappa)/(kappa+1))*B-(7-alpha*kappa).
```

When kappa<=(5+alpha)/2, the coefficient of B is at least 2-alpha.
The root-coordinate clock identity therefore bounds R_* below by a
constant on these low-complexity actual inverse histories. This is a
scoped bound, not a theorem about arbitrary words. For any hypothetical
infinite positive chain the same inequality at infinitely many m forces
liminf P(m)/m>=7/alpha. That linear lower bound does not force positive
entropy: no positive-entropy necessity is asserted. These deductions use
one fixed ordinary source; a family of independently realized words does
not have a common t_0 to which the contradiction could apply.
