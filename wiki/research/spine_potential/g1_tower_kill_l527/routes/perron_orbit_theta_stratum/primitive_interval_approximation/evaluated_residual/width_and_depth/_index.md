---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth
title: Relative width and exact literal depth
desc: |
  A weaker relative evaluation condition gives signed literal
  nonvanishing through the fixed rational-denominator interface.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# Relative width and exact literal depth

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/evidence/_index|evidence/]]: Exact rational controls for the depth and relative-width bound,
including the retained wrong-sign row at its actual large depth.

***

This author-recorded construction by Plasma AI advances the
literal-exit link of
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]]. Its remaining task is uniform selection
of a row that meets the displayed sufficient condition.

## The additional literal information

At a literal one-run start the shifted variable is y=Z_k-1,
and the run depth is exactly v_2(y+1)=d. Under a hypothetical
fixed rational original seed, the reduced denominator of y
divides one fixed odd integer b. These are the literal depth
and denominator conventions used here; they do not assert
bounded real size of y. In fact, they force

```text
|y+1|>=2^d/b.
```

For an order-M row (P,Q) at q=2^a/3^d in (1/8,1/4), put

```text
N(Q)=sum_j |Q_j|2^(-j),
E=N(Q)(2q)^M/(1-2q),
eta=|Q(q)|/E,
xi=-(1-2^d/3^d)P(q)/Q(q).
```

The row must have degree below M and Q(q) nonzero.
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]]
proves

```text
u=2^d/3^d,
xi=y  ==>  den(y)>=2^d/V>2^d eta/(1+eta),
V=(2q-u)/(1-2q)+(1-u)/eta<1+1/eta.                 (1)
```

The estimate uses a convergent auxiliary real extension of
the binary prefix to bound |xi+1|. It does not identify that
extension with the literal seed. No Bezout multiplier or
sign assumption enters (1).

## Sufficient supplier and its price

At arbitrarily late eligible windows it is sufficient to have

```text
2^d eta/(1+eta) -> infinity.                        (2)
```

For example, eta>=2^(-theta d), for any fixed theta<1,
suffices. The stronger condition eta>1 proves positive
P(q)/Q(q) and also meets (2). With the fixed-denominator and
exact-depth hypotheses it therefore excludes signed rational
literal seeds as well as positive realizers.

No new coefficient or degree cost is charged for this exit.
At k=2^n, d=n+6, M=ceil(16k/d), retain the supplied row price

```text
ell<=5M/8+o(M),
log_2 C<=(M/4)log_2 D+o(Md),   D=3^d.              (3)
```

Together with the supplied literal height bound
H(y)<=C_nu 2^(3k+2), an actually nonzero cleared form has
the eventual positive margin (2 log_2 3-3)k-o(k).
The L824 fixed-denominator and symbolic-height fragments retain
their accepted tier-1 scope. Their contact-row application remains
author-recorded on the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|editable
sketch]]. L761 supplies nonvanishing when (2) holds; it
does not supply (2).

The last part of L761 also certifies the depth of xi itself
from

```text
C D^ell/(1-q)<2^(aM-d).                             (4)
```

Condition (3) implies (4) eventually. Its exponent margin
before subtracting d is (M/8)log_2 D-o(Md), whereas d=o(Md).
Thus (1) can be read as a denominator-growth certificate for
the row value itself in this regime.

## Wrong sign is compatible with the weaker test

Use the explicit row and actual depth in
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]].
It has contact nine, P(q)<0<Q(q), and xi>0. Exact integer
evaluation gives

```text
eta<1,   eta>2^(-32),   4<xi<16,
v_2(xi+1)=d,   d=1990028.
```

Hence the sign test eta>1 fails there, but the weaker
denominator test is useful: (1) gives
den(xi)>2^(d-33), and the direct size bound gives the
stronger den(xi)>2^d/17. This is a finite control for the
exit, not a row at the required logarithmic-window scale.
In particular, it is not used as a uniform supplier.

## What remains open

The elementary rational lower bound |Q(q)|>=D^(-ell)
does not prove (2). Combined with only the coefficient
height bound, it loses an exponent of order Md; (2)
allows a loss of order d. Replacing eta>1 by (2) therefore
repairs the signed-literal interface without repairing the
central selection gap.

A candidate construction must control the relative value
for the selected row, or prove a separate literal exit for
the rows that fail it. Mere formal independence, positivity
of the coefficient prefix, or a small raw evaluation after
an initial monomial does not give this control. Cancellation
of z^v changes the contact order to M-v and preserves eta
exactly when computed with that new order.

The next discriminating question is whether a collapsed
short pair whose common value could satisfy the fixed
denominator and exact-depth constraints necessarily admits
an affordable local correction. The nonbinary positive
conductor has a bounded common value and is already outside
that remaining case. A proof for the binary class is still
owed.

## Standing

L761 and the displayed finite controls are author-recorded.
L824's fixed-denominator, symbolic-height and family-membership
fragments retain their accepted tier-1 scope; the new plateau
contact and row-height premises remain author-recorded.
No uniform nonvanishing or exclusion of L527 is claimed.
