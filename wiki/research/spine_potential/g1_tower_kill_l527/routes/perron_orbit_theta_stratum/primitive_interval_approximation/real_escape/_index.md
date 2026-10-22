---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape
title: Real escape in the dyadic window kernel
desc: |
  A weighted real error certifies the required sign. A one-jump
  family refutes an absolute denominator bound, while cancellation
  preserves the relative criterion. Uniform selection remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T15:01:13Z
---

# Real escape in the dyadic window kernel

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/evidence/_index|evidence/]]: Recheck four retained rows, finite one-jump kernel bases, actual
plateau counterexamples, and priced factor cancellation.

***

This author-recorded argument by Plasma AI addresses the missing
nonvanishing input in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval approximation]]. It retains that page's literal seed,
normalized matrix, height bounds and positive-realizer convention.
It supplies a sufficient sign test and refutes one proposed uniform
supplier for it. It does not exclude the arbitrary-choice
logarithmic-depth family or settle L527.

## The relative real-error criterion

Let c_0=1 and c_(i+1)/c_i in {1,2}, and let
H_M(z)=sum_(i<M)c_i z^i. Suppose integer polynomials P,Q, with
Q nonzero and degrees at most L<M, satisfy

```text
QH_M-P=0 mod z^M.
```

For 1/8<q<1/4 put

```text
N(Q)=sum_j |Q_j| 2^(-j),
E(Q,M,q)=N(Q)(2q)^M/(1-2q).
```

Then

```text
|Q(q)| > E(Q,M,q)                                  (RE)
```

implies P(q)/Q(q)>0. To prove this, extend the coefficient prefix
by any further choices of ratios one or two. The auxiliary real
series F(z)=sum_(i>=0)c_i z^i converges at q and F(q)>=1.
Every coefficient of QF-P below M vanishes, while, for n>=M,

```text
|[z^n](QF-P)| <= sum_j |Q_j| 2^(n-j) = 2^n N(Q).
```

Consequently |Q(q)F(q)-P(q)|<=E(Q,M,q). Under (RE) the quotient
P(q)/Q(q) is strictly positive. This uses an auxiliary real
extension, not an identification of a real sum with the literal
2-adic seed.

At an actual plateau q=x/D, with x=2^a, D=3^d and u=2^d/D,
the cleared form for y=A/B is

```text
I=B(D-2^d)P^h+A D Q^h.
```

For a positive realizer y>0, (RE) makes I nonzero, since
I/[B D^(ell+1) Q(q)]=(1-u)P(q)/Q(q)+y>0.
The previously proved valuation and size bounds for I then apply.
This is a positive-realizer test, not a test for all signed rational
seeds. Failure of (RE) does not imply the wrong sign.

## Height and normalization

Use the parent page's matrix A and vector W, with

```text
r=M-L-1,  u_0=L+1,  t_0=2L+2-M,
Q_j=[c_(L+1)/c_(L+1-j)] W_j.
```

The ratio multiplying W_j is at most 2^j. Hence

```text
N(Q)<=u_0 ||W||_infinity.                           (1)
```

The integer image count can also use each row's actual bound.
Row h of A has entries at most 2^h. The image of
{0,...,H}^u_0 therefore has at most

```text
prod_(h=0)^(r-1)(u_0 H 2^h+1)
    <=(2u_0 H)^r 2^(r(r-1)/2)
```

members. Thus

```text
H^t_0>(2u_0)^r 2^(r(r-1)/2)                        (2)
```

suffices for a nonzero integer kernel vector of norm at most H.
For L=floor(5M/8), choosing the least dyadic H satisfying (2) gives

```text
log_2 H=(9/32)M+O(log M),
log_2 C<=(29/32)M+O(log M),
```

where C bounds the coefficients of both P and Q as in the parent
page. This strengthens the one-row height estimate; it gives no
evaluation lower bound.

The criterion (RE) respects an initial common power of z exactly:

```text
N(z^v Q)=2^(-v)N(Q),
|z^v Q(q)|/E(z^v Q,M,q)
    =|Q(q)|/E(Q,M-v,q).                             (3)
```

Cancelling z^v lowers contact order and degree by v. The cleared
form's margin improves by v(log_2 D-a)>0. An absolute lower
bound on the original Q(q) need not respect this normalization.

There is also room for a more expensive selection operation if
the interval constant is increased. At the plateau start
k=2^(d-6)-1, take

```text
M=ceil(16k/d),  L=floor(5M/8),
log_2 C <= (M/4) log_2 D + O(M),                    (HB)
```

the interval still fits inside the plateau eventually, and

```text
aM-(L+1)log_2 D-log_2(2(L+1)C)
    >=2(log_2 3)k-o(k)>3k+2.
```

Here a=log_2 D-O(1), and log_2 D=d log_2 3.
The positive linear gap also absorbs the fixed constant C_nu
in the realizer-height bound.
Thus even a coefficient cost D^(M/4) times an exponential in M
would leave a sufficient eventual margin at this larger window.
No selector with this cost is supplied. A selection attempt should
price its actual degree and height together; a cost exceeding
exp(O(M)) is not by itself a mathematical obstruction.

## A one-jump counterfamily to an absolute supplier

Consider the proposed assertion that, for every sufficiently late
actual plateau and every choice word, a row can be selected with

```text
L=floor(5M/8),  ||W||_infinity<=2^floor(3M/4),
|Q(q)|>=2^(-M/8),                                  (4)
```

where k=2^n-1, d=n+6 and M=ceil(8k/d). Assertion (4) is false,
including at arbitrarily late actual plateaus.

Set

```text
t=L+2,  v=M-t,
c_i=1 for i<t,  c_i=2 for t<=i<M.                   (5)
```

This is an allowed word with just b_(t-1)=1. Its coefficients
agree with (1+z^t)/(1-z). Since c_(L+1)=c_(L+1-j)=1, its
normalization has Q=W.

Every row of degree at most L and contact order M obeys

```text
Q-(1-z)P+z^t Q=0 mod z^M.
```

The first two terms have degree at most L+1=t-1, and the last
begins at degree t. Their supports are disjoint, so

```text
Q=(1-z)P,  deg P<=L-1,  ord_0 P=ord_0 Q>=v.         (6)
```

Conversely, these conditions imply contact order M. Thus (6)
classifies the whole kernel, not just an inconvenient chosen row.
It has basis (P,Q)=(z^j,z^j(1-z)), v<=j<=L-1, of dimension
L-v=t_0.

For H=2^floor(3M/4), every row in (4)'s height box consequently has

```text
|Q(q)| <= H q^v/(1-q).
```

If q<=1/6 and M>=96, use v>=3M/8-2 and 6>2^(5/2) to obtain

```text
H q^v/(1-q)
  <= (216/5) 2^(3M/4) 6^(-3M/8)
  <  (216/5) 2^(-3M/16)
  <  2^(-M/8).                                    (7)
```

The last inequality follows from 2^(M/16)>=64>216/5.
This contradicts (4) for every nonzero admissible row.

There are infinitely many actual depths with q_d<=1/6.
Indeed q_d=2^(-2-{d log_2 3}), and log_2 3 is irrational:
a rational value would give 2^p=3^q for positive integers p,q.
The fractional parts of multiples of an irrational number are
dense modulo one, so they enter
(log_2(3/2),1) infinitely often. This elementary density fact
follows by the pigeonhole construction of arbitrarily small
nonzero rotations and their successive translates.
At these depths M tends to infinity. The finite windows fit
inside disjoint depth plateaus eventually, so their choices can
also be embedded in one infinite allowed word.
This refutes (4)'s every-window quantifier, not a weaker assertion
that each infinite word has infinitely many other good windows.

This counterfamily does not defeat (RE). Its row

```text
P=z^v,  Q=z^v(1-z)
```

has height one, and

```text
|Q(q)|/E(Q,M,q)
  =(1-q)(1-2q)/[(3/2)(2q)^t]
  >2^(t-2)>1.                                     (8)
```

After cancellation it is simply (1,1-z) with contact order t.
Thus the absolute supplier fails even when a suitable sign
certificate is present. It is neither an integer realizer nor a
counterexample to exclusion of the logarithmic-depth family.

## Exact evaluated zeros can be removed

There is a separate harmless degeneracy. Let a row of degree at
most L, coefficient height C and contact order M satisfy

```text
(L+1) C D^L < 2^(aM).                              (9)
```

If Q(q)=0, then P(q)=0 as well. Contact gives
v_2(P(q))>=aM, since D is odd. The integer D^L P(q) has
absolute value at most (L+1) C D^L. Inequality (9) forces it
to vanish. At the actual plateau scale (9) holds eventually
for L=floor(5M/8) and log_2 C=O(M).

Because x,D are coprime, the primitive polynomial f(z)=Dz-x
then divides both P and Q in Z[z]. Division preserves the
contact order: f has a nonzero constant coefficient, and
QH_M-P=f[(Q/f)H_M-P/f].
It lowers degree and also lowers coefficient height. For T=fS,
backward coefficient recursion gives

```text
S_(j-1)=(T_j+x S_j)/D,
||S||_infinity <= ||T||_infinity/(D-x).
```

The geometric sum has ratio x/D<1. Similarly the weighted norm
satisfies N(fS)>=(D/2-x)N(S), by the reverse triangle
inequality. Repeated cancellation therefore ends with Q(q)
nonzero, no larger height and the same contact order.
It does not bound how close the remaining value is to zero,
or prove the sign required for a positive realizer.

## Remaining selection and post-mortem

The attempted supplier (4) fails because it prices an arbitrary
initial monomial as if it were loss of real accuracy. The
relative criterion (RE), with the contact-order change in (3),
repairs this interface. Exact evaluated zeros can likewise be
removed. Neither repair selects a row with sufficient relative
escape for every word.

The still sufficient target is a constant c such that every
infinite allowed choice sequence supplies arbitrarily late
eligible windows with an order-M row, degrees at most 5M/8,
and coefficient height at most 2^(cM), for which (RE) holds
directly or after the priced cancellations above, using the
resulting contact order in (RE). A stronger
statement for every finite choice word would also suffice.
The parent page's height margin would then contradict a
positive integer realizer. That selection statement remains
unproved. Alternatively, a selector at the larger budget (HB),
with (RE) or either arithmetic nonvanishing test, would suffice
on windows of length ceil(16k/d). The increased budget is an
explicit available interface, not a bound for a proposed algorithm.

Many short rationally independent directions do not settle it:
different rational functions may coincide at q, as the parent's
evaluated-determinant control shows. A full coefficient span is
stronger: the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|integer-selection
alternative]] proves that such a span contains two independently
evaluated rows unless the entire allowed space represents one
reduced rational function. Its Section 6 combines this alternative
with (HB), including the one-run shift and reconstruction cost.
Uniform spanning height and non-equality for the remaining
rational exceptions are still separate open inputs.
A rational-continuation
classification is also stronger than the desired sign conclusion;
the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact|quadratic-delay
family]] already defeats linear exact continuation.
Changing its separate pulse weights to create a small positive
pole does not preserve the dyadic prefix. With t=2z^2, replace
a pulse by z t^(p-1)/(1-beta t^p). At its second isolated
pulse the odd coefficient becomes 2^(2p-1)(1+beta); a dyadic
ratio requires beta in {0,1}. A pole below 1/4 instead needs
beta>8^p. For coprime p,q>=3 the other pulse is absent there.
Thus that deformation fails before providing the needed long
contact; it rules out only this attempted construction.

The appropriate next input is a structural estimate for relative
escape, a sign theorem for the possible rational exceptions, or
the parent page's separate arithmetic selection using the actual
preceding run. The absolute bound (4), more short vectors alone,
and an uncoupled change of pulse weights do not provide it.
No exclusion theorem for the full logarithmic family has moved.

## Evidence and standing

The local evidence rechecks the four retained positive/wrong-sign
rows, finite kernel classifications from (5), and actual depths
15 and 20 in the counterfamily. It tests monomial covariance and
evaluated-factor removal with exact arithmetic and corruption
controls. The universal conclusions above follow from their
displayed proofs, not from a finite census.

This account is author-recorded, without independent review.
Its new conclusions are the sufficient criterion, normalization
lemmas and failure of (4). Uniform selection and L527 remain open.
