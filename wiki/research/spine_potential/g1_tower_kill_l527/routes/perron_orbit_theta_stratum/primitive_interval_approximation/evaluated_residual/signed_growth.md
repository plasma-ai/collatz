---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth
title: Signed orbit growth and relative width
desc: |
  A fixed rational denominator forces eventual escape from a bounded
  real interval. Expansion then permits relative width exp(-o(k))
  in the signed literal nonvanishing test.
tags: []
sources: []
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# Signed orbit growth and relative width

***

This author-recorded argument by Plasma AI strengthens the consumer in
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761's signed
depth test]]. It concerns the literal logarithmic-depth family and uses
its supplied rational-denominator and affine-orbit interface, as stated
in the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated-residual
sketch]]. It supplies no row and does not identify the literal 2-adic
series with an auxiliary convergent real series.

## Escape of a signed rational literal orbit

Let rational numbers y_j satisfy

```text
y_(j+1)=t_j(y_j+1-u_j),
t_j=1/(q_j 2^b_j)>2,   0<u_j<1,   b_j in {0,1}.
```

Assume their reduced denominators divide one positive odd integer B,
that v_2(y_j+1)=d_j is finite, and that the d_j are unbounded. These
conditions hold under the hypothetical rational-seed premise for the
logarithmic family: q_j is between 1/8 and 1/4, u_j=2^d_j/3^d_j, and
the run identity is the elementary normalization part of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824]].
Its author standing is retained here.

Define the real distance from the closed interval [-2,0] by

```text
rho(y)=max(y,-y-2,0)=max(|y+1|-1,0).
```

At an index j_0 with 2^d_j0>B, the nonzero integer B(y_j0+1)
has absolute value at least 2^d_j0. Thus |y_j0+1|>1 and
rho(y_j0)>0. Once this occurs,

```text
rho(y_(j+1))>=t_j rho(y_j),
rho(y_k)>=rho(y_j0) product_(j_0<=j<k)t_j
         >rho(y_j0) 2^(k-j_0)       (k>j_0).             (1)
```

For y_j>0, the next value is positive and exceeds t_j y_j.
For y_j<-2,

```text
y_(j+1)+2=t_j(y_j+2)+2-t_j(1+u_j)<t_j(y_j+2)<0.
```

The same negative component is preserved and its distance expands.
These two identities prove (1). The index j_0 and its positive distance
may depend on the hypothetical rational seed; they are fixed as k grows.

Unbounded depths are used only to enter an escaping component. No
inference from TENDING to all run depths is made: the explicit
logarithmic family supplies the conditions above. A fixed-depth
negative rational orbit inside [-2,0] does not satisfy the escape
hypothesis. For example d=6, b=0 has the fixed value -665/601.

## The stronger consumer

At a selected constant-depth window beginning at run k, suppose an
integer row has degree ell<K, contact QH-P=0 modulo z^K and Q(q)!=0.
Use its actual retained contact K and set

```text
N(Q)=sum_j |Q_j|2^(-j),
eta=(1-2q)|Q(q)|/[N(Q)(2q)^K],
xi=-(1-u)P(q)/Q(q).
```

L761's real tail argument gives |xi+1|<1+1/eta, hence

```text
rho(xi)<1/eta.                                         (2)
```

Equations (1)-(2) show that a collision xi=y_k requires

```text
eta*rho(y_j0)*product_(j_0<=j<k)t_j<1.                  (3)
```

Consequently, along any unbounded sequence of selected starts k,
either of the following sufficient hypotheses gives eventual signed
literal non-equality:

```text
eta>=2^(-theta*k) for a fixed theta<1;
log^+(1/eta)=o(k).
```

Here log^+(v)=max(log(v),0), with natural logarithm in the second
condition. No positive-realizer assumption is needed. The fixed
denominator, exact depth and affine expansion jointly supply the
stronger literal argument.

For y_k=A/B_k in lowest terms, homogenizing the row to degree ell
still gives

```text
I=B_k D^(ell+1)Q(q)(y_k-xi).
```

Thus (3) proves actual I!=0. The coefficient-height and degree
inequality required to contradict its 2-adic divisibility remains a
separate obligation. This consumer adds no coefficient cost.

## Consequence for the construction

At d=n+6, k=2^n and M=ceil(16k/d), a width loss O(M log d) is o(k).
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|cyclotomic
value class]] has such a bound. Its uniform row supplier, however, is
refuted there; the width theorem does not assert that an arbitrary
binary window has a denominator in that class.

Removing a common z^v from a row replaces K by K-v and its degree by
ell-v. Its eta is unchanged, because both |Q(q)|/N(Q) and (2q)^K
lose the same factor (2q)^v. Other changes of the row must be priced
and checked on their own contact.

## Verification and limitations

This is an author-recorded proof, without independent verification.
The inherited normalization and moving-height statements remain
provisional author inputs. The new argument is (1)-(3); the real tail
estimate is consumed from L761. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|exact
evidence]] checks positive and negative finite literal cylinders, the
depth identities and the bounded negative fixed-point control. The
unbounded conclusion rests on the proof, not those finite cases.
