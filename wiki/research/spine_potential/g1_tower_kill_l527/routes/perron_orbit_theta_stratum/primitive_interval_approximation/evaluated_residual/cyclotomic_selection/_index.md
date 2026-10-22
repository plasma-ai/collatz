---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection
title: Cyclotomic denominators and signed literal values
desc: |
  Products of cyclotomic polynomials at dyadic monomials have enough
  relative width for signed literal exclusion. A binary trace family
  refutes their uniform availability, even with degree slack.
tags: []
sources:
  - "E. M. Matveev, Izvestiya Mathematics 64 (2000), Corollary 2.3, printed page 1219."
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# Cyclotomic denominators and signed literal values

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|evidence/]]: Exact signed-orbit and cyclotomic estimates, one reconstructed
binary trace word, its modular degree-branch certificate and
its failed first recurrence lift, with feedback and Bernstein controls.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/positive_feedback|positive_feedback]]: Binary endpoint ratios force every active lag in a nonnegative
recurrence to repeat the constrained tail. A binomial row follows,
so positive feedback cannot bypass the trace-word obstruction.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction|trace_obstruction]]: Finite-field trace words force a high-order modular pole. They
exclude every dyadic cyclotomic-composition denominator at the
enlarged degree, including a phase in the required formal branch.

***

This author-recorded construction by Plasma AI tests an arithmetic
alternative to pricing the local multiplier of a collapsed pair.
It establishes a signed literal-exclusion class and refutes the
proposed uniform supplier for that class. The general evaluated-row
supplier in the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|parent
sketch]] remains open.

## The value class

Let Phi_m be the m-th cyclotomic polynomial, including Phi_1(T)=T-1.
Consider nonzero integer denominators having an exact factorization
over the rationals of the form

```text
Q(z)=gamma z^w product_i Phi_(m_i)(2^(u_i) z^(v_i)),     (1)
gamma in Q\{0},   w>=0,   u_i in Z,   v_i,m_i>=1.
```

The factors are complete cyclotomic compositions. This is not a
claim about arbitrary divisors of such a product. Let s=deg Q and
N(Q)=sum_j |Q_j|2^(-j). At d>=6, a=floor(d log_2 3)-2,
q=2^a/3^d in (1/8,1/4), one has Q(q)!=0 and the uniform bound

```text
|Q(q)|/N(Q)>=(2q)^s exp(-C_* s log(4ed)),
C_*=2^35.                                               (2)
```

The logarithmic family has positive a>d. The bound is uniform in
the integers u_i and in the factorization. Its large constant is
chosen for a transparent source substitution, not for a practical
threshold.

If (P,Q) has binary contact K>max(deg P,deg Q), its relative width
therefore satisfies

```text
eta=(1-2q)(2q)^(-K)|Q(q)|/N(Q)
   >=(1/2) exp(-C_* s log(4ed)).                         (3)
```

For s=O(M) and M=ceil(16k/d), d=log_2 k+6, this gives
log^+(1/eta)=O(M log d)=o(k). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed
orbit-growth argument]] then proves that the row's value
xi=-(1-2^d/3^d)P(q)/Q(q) differs from every hypothetical rational
literal seed along sufficiently late selected windows. The row must
still meet the required coefficient-height and degree price.

## Cyclotomic factors away from the positive root

For m>=2, write h=phi(m). For every positive real t,

```text
|Phi_m(t)|>=(1+t)^h/3^h.                               (4)
```

If t<=1/2 or t>=2, each root zeta on the unit circle satisfies
|t-zeta|/(1+t)>=1/3. For 1/2<=t<=2, the identity

```text
|t-zeta|^2=(t-1)^2+t|1-zeta|^2
```

gives |Phi_m(t)|/(1+t)^h >= (sqrt(2)/3)^h Phi_m(1).
The last value is a positive integer: Phi_m has integer
coefficients and no root at 1, and its nonreal roots pair by
conjugation; m=2 contributes 1+T. Thus Phi_m(1)>=1 and (4)
follows.

For F(z)=Phi_m(2^u z^v), put t=2^u q^v, A=2^(u-v) and
tau=(2q)^v. Bounding elementary symmetric functions of the
unit-modulus roots gives

```text
N(F)<=(1+A)^h,
(1+t)/(1+A)=(1+A tau)/(1+A)>=tau.
```

Hence |F(q)|/N(F)>=3^(-h)(2q)^(vh). This estimate needs
no logarithmic-form theorem and allows either sign of u.

## The dyadic binomial factor

For m=1, t=2^u q^v cannot equal 1: the equality would identify
a power of 2 with 3^(dv), and dv>0. Set

```text
Lambda=log t=(u+av)log 2-dv log 3.
```

We use only the following specialization of
[[../library/matveev_2000_linear_forms/_index|Matveev's
Corollary 2.3]]: for integers s_1,s_2 not both zero,

```text
log|s_1 log 2+s_2 log 3|
  >-2^33 log(e max(|s_1|,|s_2|))                       (5)
```

when the logarithmic form is nonzero. Indeed, choose the source's
field Q, field degree 1, n=2, A_1=1 and A_2=2. These meet its
height and logarithm floors. The source permits B*=max(|s_1|,|s_2|),
and the second branch of C_1(2) is 2^32. Thus its factor
C_1(2) A_1 A_2 is at most 2^33. The real logarithms of 2 and 3
are nonzero and the required nonvanishing follows from unique
factorization in this application. Zero s_1 is permitted by the
stated corollary.

If |Lambda|>=1, |t-1|/(1+t)>1/3. If |Lambda|<1, then
|t-1|/(1+t)>=|Lambda|/4. Also |u+av|<=4dv in this case,
using log 3<2 log 2 and 1/log 2<2. With Gamma=2^33, (5) gives

```text
|t-1|/(1+t)>(1/4)(4edv)^(-Gamma),
|F(q)|/N(F)>(2q)^v/[4(4edv)^Gamma].                   (6)
```

The first inequality holds in the |Lambda|>=1 case as well.

For a product (1), N is submultiplicative and its monomial
factor contributes exactly (2q)^w to |Q(q)|/N(Q).
Sum the losses in (4) and (6). The elementary inequalities
log v<=v-1, phi(m)<=v phi(m), and the degree identity
s=w+sum_i v_i phi(m_i) show that the total logarithmic loss is
at most 2^35 s log(4ed). This proves (2)-(3). Constant Q is
included directly.

## Uniform selection fails

The natural construction would choose a denominator of form (1)
for each binary window, then use (3) for the literal value even
when no affordable local multiplier is known. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction|trace-word
construction]] refutes this supplier. It produces, for all
sufficiently large logarithmic parameters, a binary window in
the supplied lambda_1<=floor(5M/8) branch with no row of form
(1) at degree 5M/8+o(M), regardless of coefficient height.

This is a degree obstruction for this explicit denominator class.
It is not the fixed-cap full-span conductor, not a counterexample
to an affordable general row, and not an assertion that a chosen
collapsed pair has a bad common value. The obstruction remains
when arbitrary dyadic exponents, scalar contents, common zero
powers and cyclotomic indices are allowed in (1).

The same trace series has a low-degree denominator modulo 3.
Its exact finite control fails the first lift to modulus 9 at
that degree. Consequently neither a cyclotomic factorization
nor that small modular recurrence supplies the missing row.
A replacement must allow genuinely different polynomial factors
and control their real value or local correction price. A
root-order condition in a residue field alone cannot do this.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/positive_feedback|nonnegative-feedback
replacement]] fails as well: binary convexity extracts a binomial
row whenever that sign pattern is possible. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
cone]] permits mixed feedback signs and noncyclotomic factors. Its
width estimate is proved, while uniform existence and an affordable
integer coefficient price remain open.

## Verification and source dependence

The derived arguments are author-recorded, without independent
verification. The source input (5) is a published theorem used
as an external premise, not reproved here. Its Corollary 2.3,
parameter B* and integer-height convention were read in the
held English translation, printed pages 1218, 1219 and 1226,
including the corresponding page images. The source proof was
not read. No new source-fidelity audit or claim promotion is
implied by this consumption.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|exact
evidence]] checks the elementary bounds on specified rational
inputs and the binary obstruction witness. It does not replace
Matveev's theorem or certify the still-open uniform supplier.
