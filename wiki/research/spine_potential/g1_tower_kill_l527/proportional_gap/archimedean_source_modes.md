---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes
desc: A regular three-source archimedean frame leaves an integral dual separation estimate open.
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes

***

These are the archimedean values of the finite source polynomials and their
convergent remainder series. They are never identified with the compatible
dyadic bank. This is a continuation test for SHAPE, not a proof of SHAPE.

## A regular mode frame exists

Fix an embedding of F and write q,z0,z1 for its values. All twenty embeddings
have |q|=2^(13/10)/a<1, and z1/z0=beta=a/2. Let m=floor(18h/5),
n=m+h+1, and keep delta fixed while h grows. Define

```
P_infty(c)=prod_(k>=1)(1-c q^k),
C0=P_infty(1) P_infty(1/beta),
C1=P_infty(beta) P_infty(1),
L_delta=beta^-delta q^(-delta^2),
f_delta=q^delta+beta^-1 q^-delta.
```

All the products are nonzero for the actual a=3 or 5. This follows from
|q|<1 and from beta q^k!=1, which follows from the multiplicative
independence of 2 and a. Let H_delta be the raw root polynomial. Exactly,

```
H_delta(0)/H_0(0)=beta^delta q^(delta^2).
```

The normalized first source satisfies A_delta/H_delta(0)->1. The
coefficient of degree i in H_delta/H_delta(0) is a sum of products of
the reciprocals of i roots. Each reciprocal has absolute value at most
C |q|^(m-|delta|+1). The transform multiplies the coefficient by
q^[-i(i+1)/2], and i<=2h gives i(i+1)/2<=i(h+1/2). Thus the sum
of the nonconstant terms is at most

```
(1+C |q|^(m-|delta|-h+1/2))^(2h)-1,
```

which tends to zero exponentially. This bound respects the two overlapping
root strings. Keeping delta in a fixed finite set is enough here.

For the other two modes use the actual convergent remainder

```
E_s(delta)=Theta(z_s) A_delta-B_s,  s=0,1.
```

The vanished coefficients through n-1 give the exact series

```
E_s(delta)=sum_(r>=0) q^[binom(n+r,2)] z_s^(n+r)
                           H_delta(q^[-(n+r)]/z_s).
```

After division by H_delta(0), its leading r=0 term is

```
q^[binom(n,2)-2hn] z_s^(n-2h)/H_delta(0)
 * product_(k=1..h+delta)(1-(z_s/z0)q^k)
 * product_(k=1..h-delta)(1-(z_s/z1)q^k).
```

The remaining r>=1 terms have relative size O(|q|^(m-h)) for fixed
delta, with constants depending only on the fixed embedding and a.
This follows directly by factoring the leading power in each displayed
term; the finite products and their inverses are uniformly bounded after
the finitely many initial nonzero factors are separated.

Normalize E_s/H_delta(0) by the h-dependent but delta-independent scalar

```
T_s(h)=q^[binom(n,2)-2hn] z_s^(n-2h) C_s/H_0(0).
```

Call the resulting source columns V_delta and V'_delta. They satisfy

```
V_delta=L_delta {1+[q^(h+delta+1)+beta^-1 q^(h-delta+1)]/(1-q)
                      +O(|q|^(2h))+O(|q|^(m-h))},
V'_delta=L_delta {1+[beta q^(h+delta+1)+q^(h-delta+1)]/(1-q)
                      +O(|q|^(2h))+O(|q|^(m-h))}.
```

The constants in O depend on the fixed delta set; no uniform estimate on
the whole macroscopic window is silently substituted. Their confluent
combination

```
W_delta=(V'_delta-V_delta)(1-q)/[(beta-1)q^(h+1)]
```

therefore tends to L_delta f_delta, since m-2h grows linearly. The
three-column source frame at delta=0,1,2 tends to

```
rows [1,L_delta,L_delta f_delta].
```

Its determinant is exactly

```
(q-1)(beta q-1)(beta q^2-1)(beta q^3-1)/(beta^4 q^7),
```

which is nonzero at every embedding. Thus, after the displayed global
source scales are retained, resolving the two tail modes costs only
O(h) logarithmically through q^(-h). Their normalized central frame and
inverse are bounded. The quadratic exponents in the scalars T_s(h) must
still be paid; they have not disappeared into an O(h) assertion.

The numerical first test uses finite A and the full convergent remainder
series at all twenty embeddings, with 90 decimal digits. The maximum
relative errors versus the limit frame at h=12,24,48 are respectively
1.0733193, 0.06100110, and 0.0005069449. The maximum infinity-norm
condition numbers are about 29370,40946,42772. These are numerical
diagnostics, not interval certificates or an inference of the limiting
statement; the product expansion and determinant above prove that statement.

## The dimension count is not an arithmetic estimate

The proposed statement that five real descent parameters cannot put
twenty embedding-wise solutions into their subdominant modes is false as
a statement about real source coefficients alone. Let
Theta_s denote the twenty compatible archimedean values. For arbitrary
v,w in F tensor R, take

```
Gamma=(-Theta_0 v-Theta_1 w, v, w).
```

Its source values are exactly -v E_0-w E_1 at every window. This is a
40-dimensional real space of two-tail-mode solutions, already with the
descent correction phi=0. For any prescribed correction phi in the fixed
five-dimensional space one may instead use gamma=Gamma-phi. Counting
20 against 5 ignores the other two source coefficients. Requiring only
gamma in F^3 also gives no uniform bound without controlling denominators,
because F^3 is dense in (F tensor R)^3.

This is not a counterexample to the arithmetic dual claim. These real
vectors need not belong to the source dual lattice, whose defining
condition is

```
gamma0 A_delta+gamma1 B0_delta+gamma2 B1_delta in O^vee
for every safe window delta.
```

The tested continuation is to use the explicit regular three-mode frame
together with that integral condition and L3699's residual-module
saturation. The exact remaining input is a lower bound, uniform over
those arithmetic gamma and over real descent corrections phi, for the
weighted Euclidean norm of all corrected source values:

```
inf_phi ||(W_delta^-1 u_(delta,e)(gamma+phi))_(delta,e)||_2
   >= 2^[-(8/15+o(1))h^2],
```

unless the restricted functional is zero. Here u_(delta,e) are the
twenty coordinate trace values for each window, and
W_delta=2^(X_delta-Xmin). Both B source components must remain. The
residual bound controls local index, not the ordinary coefficients
of an inverse basis or the proximity of this arithmetic lattice to the
two-tail-mode space. No such coefficient or separation estimate is proved
here. This is the Q55-strength supplier, not an independently confirmed keystone.

The regular-frame first test supports this continuation. Its analytic
part is explicit; the arithmetic separation estimate remains open.


The [quotient sketch](quotient_gluing.md) states the full integer consumer.
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699 proves the covolume supplier]],
while [[theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound/_index|Q55 remains open]].
The optional `--arch-modes-only` evidence selection reproduces the numerical
diagnostics. Its finite precision output is not used as an acceptance test
for an asymptotic statement.
