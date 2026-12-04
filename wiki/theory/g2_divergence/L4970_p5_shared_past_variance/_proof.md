---
name: theory/g2_divergence/L4970_p5_shared_past_variance/_proof
title: "A single variance budget across the entire past tree"
desc: |
  Rank-one correction, pure-leaf telescoping and weighted Cauchy
  bound every retained covariance term without a toll per prefix.
tags: []
sources: []
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T19:53:23Z
---

# A single variance budget across the entire past tree

***

This proves [[theory/g2_divergence/L4970_p5_shared_past_variance/_index|the shared-budget identity and conditional pair-path inequality]].
The only arithmetic input here is
[[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|the exact complete-prefix factorization and its phase agreement]].

## The exact signed correction

At a prefix write the actual 2 by 2 weight matrix with rows r=8,12
and columns d=2,3. For T>0 elementary algebra gives

```text
W_(r,d)=n_r t_d/T+kappa sigma_r sigma_d,
kappa=Delta/T,        sigma_8=sigma_2=1, sigma_12=sigma_3=-1.
```

For each refinement h, define

```text
R_pi(h)=sum_(r,d)(n_r t_d/T) A_(r,d)(h),
D_pi(h)=A_(8,2)(h)-A_(8,3)(h)-A_(12,2)(h)+A_(12,3)(h).
```

Then the actual prefix count is R_pi(h)+kappa D_pi(h). This identity
does not assume independent current and next-depth states. The L4969
phase pin gives D_pi(h)=0 for h<=2 and D_pi(3)=0 also when K_pi>ell.
Thus only nodes of odd cost exactly ell can contribute a correction
at q=27. In particular the same node cannot contribute at two levels.

## The whole-tree identity

Each p in P'_b follows its unique canonical history. A full past leaf
has congruence modulus 3^K>2^(b+1), so at most one ordinary p in I_b
can own it. Every nonempty leaf is pure in the binary current label.

At an internal node, direct algebra gives

```text
n_8 n_12/T
  - W_(8,2)W_(12,2)/t_2
  - W_(8,3)W_(12,3)/t_3
    = Delta^2/(T t_2 t_3)=V_pi.
```

For an empty child the corresponding summand and V_pi are zero;
the equality still holds. Telescope this identity over the finite
tree. Interior variance terms cancel and all leaf variances vanish.
Hence

```text
sum_(internal pi) V_pi = B_b,
B_b=n_(root,8)n_(root,12)/|P'_b| <= |P'_b|/4 <= |P_b|/4.
```

The statement is also true for an empty tree by the zero convention.
Only ordinary-integer ownership and the exact binary partition are
used; no equidistribution premise enters.

For an unresolved level ell restrict the sum to K_pi=ell. Since

```text
kappa_pi^2=V_pi t_(pi,2)t_(pi,3)/T_pi,
```

Cauchy--Schwarz yields

```text
|C_b(ell)|^2 <= V_b(ell) Q_b(ell),
sum_ell V_b(ell) <= B_b,
e_b(27m)=R_b(ell)+C_b(ell)
        <=R_b(ell)+sqrt(B_b Q_b(ell)).
```

Overshooting nodes are excluded from the V sum: their mixed coefficient
is zero, and charging their variance at every first-crossing cut would
spend the same budget repeatedly. Resolved or exactly evaluated steps
have zero assigned correction and variance; omitting these terms only
reduces the total assigned variance.

## All cross-band terms along the path

At every step let e'=R+C be the actual child vector, using the exact
evaluation convention at q=9 and at any other designated band-step.
Put

```text
M_s=Psi(R_s)-Psi(e(m_s))/q_s,
Gamma_s=Psi(R_s+C_s)-Psi(R_s)
       =2 sum_(i<j)(R_(i,s)C_(j,s)+C_(i,s)R_(j,s)+C_(i,s)C_(j,s)).
```

All R values are nonnegative. The positive-part triangle inequality
therefore bounds the actual step error by [M_s]_+ plus

```text
2 sum_(i!=j) R_(i,s)|C_(j,s)|
  +2 sum_(i<j)|C_(i,s)C_(j,s)|.
```

For each ordered i!=j, apply Cauchy across the path:

```text
sum_s w_s R_(i,s)|C_(j,s)|
 <=sqrt((sum_s V_(j,s))
         (sum_s w_s^2 R_(i,s)^2 Q_(j,s)))
 <=sqrt(B_j sum_s w_s^2 R_(i,s)^2 Q_(j,s)).
```

The path levels strictly increase. Its q=27 corrections therefore
use disjoint sets of exact-cost past nodes, justifying the same B_j
for the entire path. For each unordered pair,

```text
sum_s w_s |C_(i,s)C_(j,s)|
 <= max_s(w_s sqrt(Q_(i,s)Q_(j,s)))
      *sum_s sqrt(V_(i,s)V_(j,s))
 <=sqrt(B_i B_j max_s(w_s^2 Q_(i,s)Q_(j,s))).
```

Combining these inequalities proves the stated bound on E_pair.
The empty-path maximum is interpreted as zero. At the prescribed
pair cut,
[[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|the initial-mass and occupancy consumer]]
then gives

```text
(H_J)_2 <= C J^2 2^(-B/180)+E_pair
         <= C J^2 2^(-B/180)+(the stated right side).
```

If the right side beyond the initial term is o(J^2), H_J=o(J),
contradicting eventual selected-band occupancy from one fixed infinite
positive P5 source. That arithmetic hypothesis is not proved here.

## Persistent zeros and the exact remaining gap

Suppose all bands smaller than the last are resolved. Set
Z=sum_(i<J)N_(b_i) and A0=Z^2-sum_(i<J)N_(b_i)^2. Then

```text
Psi(e')-Psi(e)/q=(1-1/q)A0+2Z(e'_J-e_J/q).
```

At q=27 the decomposition above reads

```text
M=(1-1/27)A0+2Z(R_J-e_J/27),       Gamma=2Z C_J.
```

Nothing in the variance identity bounds A0. It remains in the marginal
defect, together with the arithmetic future coefficients. Also B_b
may grow exponentially with b. Thus a uniform estimate on the weighted
marginal defect and mixed future squares is still needed. The result
replaces a separate covariance toll for every prefix by one budget
per band; it does not obtain the missing decay estimate.

The same matrix and variance algebra holds for a binary partition in
other systems. The 3x-1 positive cycle z=4 contributes the resolved
zero R=N=1,C=Q=0 and is preserved. The 3x+1 current-row exclusion
cannot be imported into 3x-1, and 5x+1 lacks the no-skip occupancy
input. No exclusion follows there from this algebra. Unrestricted H2
has not been reduced to the P5 grammar or this consumer.
