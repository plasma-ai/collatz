---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/cut_products
title: "Same-source cut products and remainder costs"
desc: "Divided differences recover word data, Newton normalization leaves the deepest precision, and peeling replaces the cheap power by a large ordinary remainder."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# Same-source cut products and remainder costs

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/_index|exact exponent cylinders]] retain
one ordinary N. In the coordinate u=Y/7, inverse branches are
Phi_2(u)=8u/9-9/7 and Phi_3(u)=16u/27-11/21. For a prefix w_i
with data T_i,O_i,E_i, its centre is c_i=Phi_(w_i)(1). At a literal
cut with endpoint z_i,

```text
3^N-c_i=(22/7)*2^T_i*3^(-O_i)*z_i,
q_i=v_2(3^N-c_i)=T_i+1+v_2(z_i).                       (1)
```

The two-cut divided difference depends only on the intervening
affine word. Subtracting the bank erases the source; restoring the
source restores the return identity. Aitken normalization changes
this coefficient data but supplies no additional independent
precision. This is a failure of that explicit elimination, not of
all nonlinear use of several cuts.

More explicitly, if w_j=w_i v then

```text
c_j-c_i=(2^T_i/3^O_i)*(Phi_v(1)-1).
```

The difference between exponent logarithms is log_3(c_j/c_i),
also determined by the word. For three distinct centres a,b,c,
the Aitken comparison is c_star=c-(c-b)^2/(c-2b+a), when defined.
If the two intervening words agree, it is exactly the prefix image
of that repeated word's fixed centre. The checker retains both the
rational numerator/denominator charge and its modular logarithmic
normalization; it does not treat c_star as a new free power.

## Power-retaining Newton product

For increasing accepted cuts, q_i strictly increases. Define

```text
F_j(X)=product_(i<=j)(X-c_i),
D_j=product_(i<j)(c_j-c_i),          Q_j=F_j/D_j.
```

Ultrametricity gives v_2(c_j-c_i)=q_i for i<j. Consequently

```text
v_2(F_j(3^N))=sum_(i<=j)q_i,
v_2(D_j)=sum_(i<j)q_i,
v_2(Q_j(3^N))=q_j.                                    (2)
```

The original power remains, but all earlier precision is in the
normalizer. Clearing the normalizer restores those bits at their
denominator cost. Its odd parts are charged too.

Each reduced c_i has denominator three-valuation O_i: the unreduced
numerator is prime to three. By Gauss's lemma the product of primitive
linear factors is primitive, with leading coefficient divisible by
3^(sum O_i). Hence, with L=log_2(3),

```text
log_2 H_coeff(F_j) >= L*sum O_i,
sum q_i <=sum T_i+4j,
log_2 H_coeff(F_j)-sum q_i >=(2L/3-1)*sum T_i-4j.
```

Since T_i>=3i, the last lower bound grows quadratically with j.
Neither the raw product nor its Newton normalization supplies a
height surplus in this construction. At the final accepted cuts:

| N | Order | Raw precision | Normalizer valuation | Remaining precision |
| ---: | ---: | ---: | ---: | ---: |
| 122420 | 4 | 50 | 32 | 18 |
| 5334230 | 7 | 115 | 88 | 27 |
| 1215047510 | 13 | 338 | 293 | 45 |

For a periodic past use e_i=(7Q*c_i-7Q+22E_u)/(22C) and the same
fixed source 3^(on). Empty accepted futures have no such cuts.

## Greedy peeling and real remainder comparison

At an actual switch put p=(Y+c(current depth))/72. A run of length
n transports p to (3^d/2^(d+1))^n p-1 for 2 to 3, and to the same
multiple plus one for 3 to 2. With alternating orientation, the
remainder relation is

```text
q_next=1-q/g,           g=(2^(d+1)/3^d)^n.
```

It preserves kappa(q_next-1)=kappa(q) when both remainders are
integers. It does not preserve kappa(q_next). Even the first switch
of each named Z fixture has a large ordinary remainder core, while
the original source cost was log_2(7). Keeping that low cost requires
keeping the original power and the remaining bank.

Choose a finite real terminal remainder in (0,1) and propagate
backwards by q_r^R=g_(r+1)(1-q_(r+1)^R). Every real remainder stays
in (0,1), but subtraction from the integer remainder gives exactly

```text
q_r-q_r^R=(-1)^r*(3^O_r/2^T_r)*(q_0-q_0^R).
```

The discrepancy grows, and only its rescaled version is invariant.
For an infinite formal word the inverse products tend to zero in
both R and Q_2, but their sizes multiply to 3^(-O), precisely the
ternary denominator scale. The two limits need not be the same
rational number. This does not produce an arithmetic separator.

The signed fixed point has a zero centre form. The literal quinary
prefix has the same real expansion and telescoping behavior. Both
nonpower fixtures obey these identities with their actual large
source cores. These controls defeat conclusions from convergence
or uncharged remainder replacement, not a theorem using the
original ternary power.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/evidence/_index|finite checks]] keep all cuts at their
original sources. The [[theory/g2_divergence/L4775_paid_switch_matching/_index|paid bank construction]] is an
alternative that keeps the original power rather than declaring
these normalized products to be separated.
