---
name: theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_proof
title: Proof of balanced excursion two period supply
desc: A complete author-recorded argument with exact coefficient normalization and explicit
  scope.
tags: []
sources: []
created: '2026-10-26T05:50:25Z'
updated: 2026-12-09T08:21:53Z
---

# Proof of balanced excursion two period supply

***

Use the conventions of
[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|the exact statement]].
All coefficients below are ordinary integers, and every prefix is measured
from the original seed. Put `a=3/2` and `beta=log_2 3`.

## Prefix identities and exact mismatch

For any finite word w of length t and odd count O, composition gives

```text
2^t z_t=3^O z_0+E,
E(vw)=3^O_w E(v)+2^(len v)E(w).
```

The branch 1 requires z even and the branch 0 requires z odd. Because
3 is a dyadic unit, integrality of the final affine value recursively
implies these requirements at all earlier steps. Thus every length-t word
has exactly one seed residue modulo `2^t`. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Nested residues give one seed
in Z_2. If two infinite words first differ at position M, their seed
difference has valuation exactly M.

The periodic word 110 has z fixed point -4. The word `1^D0` has fixed
point `-2^D/Delta`, where `Delta=3^D-2^(D+1)>0` for D>=3. Its fixed
point has depth D and the next branch is zero, so these are indeed the
claimed periodic tapes. Pullback through any finite prefix preserves the
comparison. An affine form with odd leading coefficient vanishing at
that periodic seed has exact valuation M at a tape whose first mismatch
is at M. Dividing its coefficients by their odd gcd preserves M.

## Uniform stage estimates

Let D=D_j, r=D+1, k=k_j and `m=3^D/2^(D+1)`. A deep block acts as
`z -> mz+1/2`, and a 110 block acts as `z -> 9z/8+1/2`. Direct
composition of the whole stage gives

```text
z_(j+1)=lambda_j z_j+c_j,
lambda_j=3^o_j/2^(b_j+e_j),
c_j=1+lambda_j[(1-m^(-k))/(2(m-1))+4m^(-k)]-5*2^(-e_j).
```

The definition of e_j gives `4/3<=lambda_j<8/3`. Also e_j>=1:
its minimum occurs at D=8,k=1, where e_j=4. Increasing D increases
the unrounded exponent by k(beta-1)+2beta-3>0; increasing k increases
it by D(beta-1)-1>0. Taking floors preserves monotonicity. All affine deposits
are nonnegative, with at least one positive deposit, so c_j>0.
Since `m>=3^8/2^9>25/2` and k>=1,

```text
c_j < 1+(8/3)[1/(2(m-1))+4/m]
    < 1+(8/3)(1/23+8/25) < 2.
```

Let `(t_j,O_j,E_j)` denote the complete prefix at the stage start,
and `P_j=3^O_j/2^t_j`. Follow the prescribed real affine branches from
the auxiliary value z_0=4. Then

```text
P_j=product_(i<j)lambda_i >= (4/3)^j,
z_j/P_j=4+sum_(i<j)c_i/P_(i+1)<10,
log_2 P_j <= j(3-beta).
```

The last inequality is strict for j>0. Inside each deep block and each
110 block the pure multiplier is at least its block-start value, because
the complete block expands. In the final even chain the minimum is its
endpoint multiplier, still at least 4/3 times the stage-start one.
Consequently the full-time P_t tends to infinity. Since the x-coordinate
normalized deposit S_t is nonnegative, DIV* follows.

The first 110 anchor has depth two. Before the next deep stage all
future depths are at most two. Its distance to that next stage is
`3r_j+e_j>=3D_(j+1)`. Later deep blocks of that stage have equal depth
and are farther away. For any still later stage, its preceding shallow
plateau alone gives the same distance bound from the anchor. Within an
odd run the score `3d_(t+s)-2s` decreases by five at each step.
Hence each first 110 anchor is pd, proving H2. Unbounded deep lengths
and infinitely many zeros rule out eventual periodicity.

## The shallow-period bank

At the first 110 cut q=t+k(D+1), write its complete prefix as
`2^q z_q=3^O_q z_0+E_q`. The raw form is

```text
A_raw=3^O_q, B_raw=E_q+4*2^q, M_shallow=q+3r.
```

The extra zero after the plateau is its first mismatch with the all-110
continuation. Thus evaluation has exact valuation M_shallow. The prefix
ends in `1^D0`. If its earlier data are (p,O_prev,E_prev), then

```text
B_raw=3^D E_prev+9*2^(p+D).
```

Because D>=3, this has 3-adic valuation exactly two. A_raw has no
prime divisor other than three, so the COMPLETE gcd is nine. Let h_s
be the height after dividing by nine. With the auxiliary real seed 4,

```text
h_s=(2^q/9)(P_q+E_q/2^q+4) <= (2^q/9)(z_q+4),
z_q=m^k z_j+(m^k-1)/(2(m-1)),
z_q+4 < m^k(z_j+1) < 11m^k P_j.
```

For the middle strict inequality, put `u=1/(2(m-1))`. It is equivalent
to `4-u<m^k(1-u)`, which follows at k=1 from m>25/2, and its
right side increases with k. Thus

```text
Q_shallow=M_shallow-log_2 h_s
 > 3(D+1)-k[(beta-1)D-1]-log_2 P_j-log_2(11/9).       (S)
```

## The deep-period bank

At the stage start put `Delta=3^D-2^(D+1)` and pull back the fixed-point
form `Delta z+2^D`:

```text
A_raw=Delta*3^O_j,
B_raw=Delta*E_j+2^(t_j+D),
g=gcd(A_raw,B_raw), (A,B)=(A_raw,B_raw)/g,
M_deep=t_j+k(D+1)+2.
```

The first k deep blocks and then the first two bits of 110 agree with
the all-deep continuation. Its third bit is the first mismatch, since
D>=8. A_raw and g are odd, so the primitive value has exact valuation
M_deep and is nonzero. The primitive height h_d is at most its raw
positive height. Using P_j>=1 and z_j<10P_j,

```text
h_d <= 2^t_j[Delta(P_j+E_j/2^t_j)+2^D]
    < 11*3^(O_j+D),
Q_deep > k(D+1)+2-beta D-log_2 P_j-log_2 11.            (D)
```

This lower bound needs no guess about the size of the complete odd gcd.

## Selection on the same nonzero indices

If k_j<=2 infinitely often, apply (S) on exactly those stages. With
D=j+8 and `log_2 P_j<=j(3-beta)`, its lower bound is at least
`(2-beta)j` plus an absolute constant. The coefficient is positive.

If k_j>=4 infinitely often, apply (D) on exactly those stages. Its
lower bound is at least j plus an absolute constant.

Otherwise k_j=3 eventually. Put

```text
theta_j={((k_j+2)D_j+3)beta}, gamma_j=1-theta_j,
log_2 lambda_j=(3-beta)-gamma_j,
log_2 P_j=j(3-beta)-sum_(i<j)gamma_i.
```

On the eventual tail, `theta_(j+1)={theta_j+alpha}` with
`alpha=5beta-7` in (1/2,1), since `3^10>2^15` and `3^5<2^8`.
Separating theta<1-alpha from theta>=1-alpha gives
`(1-theta)+(1-{theta+alpha})>=1-alpha=8-5beta>0`.
Pairing terms shows `sum gamma_i -> infinity`. Formula (D) now gives

```text
Q_deep > 8(3-beta)+5-log_2 11+sum_(i<j)gamma_i -> infinity.
```

These cases cover every multiplicity sequence. In every case the
height bound and nonzero valuation hold for the same selected forms.
If the seed were a fixed rational p/q in Z_2, with q odd, then the
ordinary nonzero integer `Ap+Bq` would satisfy

```text
2^M <= |Ap+Bq| <= (|p|+|q|)(|A|+|B|),
```

contradicting unbounded surplus. This proves irrationality.

## Scope and controls

The auxiliary real endpoint bounds coefficient height. It is neither
identified with a two-adic limit nor set to zero. The ordinary integer
or rational numerator is used only in the final inequality.
For 3x-1 a cycle following its own periodic continuation has zero
fixed-point evaluation, so it does not satisfy the mismatch premise.
For 5x+1 on the same words, the pure multiplier acquires the factor
`(5/3)^O_t`; its logarithm along these stages grows at least quadratically.
The base-three linear bound on `log_2 P_j` used here is therefore false
for that control. No conclusion concerns all divergent 5x+1 orbits.
