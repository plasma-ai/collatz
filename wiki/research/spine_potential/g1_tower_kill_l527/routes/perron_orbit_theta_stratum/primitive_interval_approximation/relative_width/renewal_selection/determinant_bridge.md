---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/determinant_bridge
title: A relative determinant bridge and its unresolved norm price
desc: |
  Restricted renewal degrees make the determinant quotient short.
  The exact two-row relative criterion is valid, but the available
  uniform counting bound cannot certify it at any degree slack.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# A relative determinant bridge and its unresolved norm price

***

This author-recorded reduction by Plasma AI attempts to turn
short renewal rows into the full relative supplier. It grants
nonzero evaluated determinant as a provisional premise, so its
failure below is already visible before that separate selection
problem is solved. No absolute lower bound for |Q(q)| is used.

## A sufficient two-row condition

Fix an initial monomial loss v and put K=M-v, m=L-v,
r=M-L-1. Let s>=1 and suppose two integer renewal rows satisfy

```text
V_i S_K-U_i=0 mod z^K,
deg U_i<=m, deg V_i<=r+s<=m-1, i=0,1.
```

For P_i=V_i-U_i and Q_i=(1-2z)V_i, their determinant is

```text
P_0 Q_1-P_1 Q_0=(1-2z)z^K E,
E in Z[z], deg E<=s-1.                         (1)
```

This follows from cancellation of V_0 V_1, the two contacts,
and m+(r+s)-K=s-1. Assume E(q) is nonzero at q=x/D.
Since x,D are coprime, its denominator divides D^(s-1), so
|E(q)|>=D^(-(s-1)).

Extend the binary coefficients arbitrarily and write F(q) for
the resulting positive real series. Put N_i=N(Q_i). Contact gives

```text
|Q_i(q)F(q)-P_i(q)|<=N_i(2q)^K/(1-2q).
```

If both rows fail strict relative escape, then their Q values
obey the same upper bound. Expanding (1) using these two errors
therefore gives

```text
|E(q)|<=2 N_0 N_1 (4q)^K/(1-2q)^3.             (2)
```

Consequently the following condition would supply a successful row:

```text
E(q) nonzero,
2 N_0 N_1 D^(s-1)(4q)^K<(1-2q)^3.              (3)
```

The supplied row already has the correct degree and contact.
Its integer coefficient price and any further cancellation still
have to meet the owning sketch's bounds. Formal independence alone
does not supply the first line of (3).

## Why the available uniform counting estimate does not close it

The construction in
[[theory/g1_tower/L756_renewal_degree_price/_proof|L756, Section 1]]
normalizes V_j=beta_j W_j, with beta_j<=2^j. Thus a kernel
bound ||W||_infinity<=H gives the useful sharper norm estimate

```text
N(V)<=uH, N(Q)<=2uH, u=r+s+1.                  (4)
```

This avoids the much larger numerator coefficient bound. Even
granting two suitable distinct-function rows at this same cost,
substitution of (4) in (3) would require

```text
8u^2 H^2 D^(s-1)(4q)^K<(1-2q)^3.               (5)
```

The integer counting guarantee chooses H with

```text
H^(s+1)>(2u)^r 2^[r(r-1)/2].                   (6)
```

At q>=1/8, K<=M, and D=3^d, the base-two logarithm of
the left side of (5) is strictly greater than

```text
r(r-1)/(s+1)+(s-1)d log_2 3-M
 >=2 sqrt[r(r-1)d log_2 3]-2d log_2 3-M.        (7)
```

The last step is the arithmetic-geometric mean inequality with
s+1 as the positive variable. Since r=3M/8+O(1), d tends
to infinity and d=o(M), (7) is positive at all sufficiently
late actual scales, for every s. The right side of (5) is
less than one. Hence no choice of degree slack makes this
particular uniform norm bound certify (3).

This is an exact failure of the attempted estimate chain. It is
not a lower bound for the actual norms of every useful pair, and
does not refute (3) or the relative supplier. Word-specific rows
can be much shorter than the worst bound (6), as the period repairs
show. Improving degree alone cannot fix this calculation: it
decreases the norm price while increasing D^(s-1).

## What would repair the argument

The route needs a selected pair with substantially smaller product
N_0 N_1 than (4)-(6) guarantee, together with E(q) nonzero.
Alternatively it needs a binary structural reason for real escape
that bypasses (3), such as direct signed-cone selection. The
integer price theorem alone does not provide either implication.
The original rational-point and fixed-degree conductor controls
retain their separate scopes; neither is being relabeled as a
counterexample to positive-realizer relative escape.
