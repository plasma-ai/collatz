---
name: research/spine_potential/late_source_green/source_paid_returns/source_payments
desc: "Canonical source atoms, ordinary-time distinctness bounds and tested likelihood reweightings retain every prefix and full future."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# research/spine_potential/late_source_green/source_paid_returns/source_payments

***

The [[theory/spine_potential/L10870_even_return_source_identity/_index|exact source identity]]
starts from each original z with v=v_3(z+1), c=(z+1)/3^v and
m=2^v c-1. The first v actual steps of m are odd and lead to z.
For q=1/4 it retains the atom exactly as

```text
w(z)lambda_n(z)^q
 =kappa^v(m+1)^(-7/4)lambda_(v+n)(m)^q,
kappa=2^(17/5)/9.
```

The marked sources above a fixed m are z_v=3^v(m+1)/2^v-1,
0<=v<=v_2(m+1). Their geometric price is less than
7(m+1)^(1/4). This is a charge for every original atom and its own shifted
clock, rather than a new sample from a regular source band.

## Ordinary-time distinctness

There is an elementary pointwise consumer distinct from finiteness of an
inverse-source Green column. Suppose the first T inputs of one positive
orbit are distinct. Its odd inputs are distinct positive odd integers, so
their carry product obeys

```text
P_t=product_(odd inputs x before t)(1+1/(3x))
 <=product_(0<=j<O_t)(6j+4)/(6j+3)
 <=(4/3)max(1,O_t)^(1/6).
```

The last estimate telescopes from
(6j+4)^6 j<=(6j+3)^6(j+1), j>=1. The difference polynomial has
nonnegative coefficients 729,5381,15624,22140,15120,3888,0,0 in
ascending order. Since lambda_t P_t=T^t(z)/z, ordering the T distinct
positive endpoints gives, for every q>0,

```text
sum_(t<T)lambda_t(z)^q
 >=(3/(4z))^q T^(1+5q/6)/(q+1).
```

Indeed P_t<=(4/3)T^(1/6) for t<T, and the sum of T distinct positive
integer q-powers is at least T^(q+1)/(q+1). Thus finite forward
G(z)=sum_t lambda_t(z)^q implies eventual periodicity. Conversely a
positive cycle has positive additive carry, so its homogeneous multiplier
is strictly below one. Every eventually periodic positive orbit therefore
has finite G(z). These are author arguments; no global summation estimate
is supplied.

In particular finiteness of
sum_(3 not dividing m+1)(m+1)^(-3/2)G(m) would imply L529, by the
canonical source payment. Its early, large-source part is bounded:

```text
sum_(m>=2^t)(m+1)^(-3/2)lambda_t(m)^(1/4)
 <=C2^(-t/2)rho^t,
rho=(1+3^(1/4))/2^(5/4)<1.
```

To prove it, split m>=2^t into complete dyadic bands. Each contains an
integer number of complete first-t residue blocks, whose multiplier
mean is rho^t. Bounding the smooth weight by its band maximum and summing
the geometric band tail gives the result. For rho<1, use
3^(1/4)<4/3 and 7/3<2^(5/4), certified by fourth powers. The remaining
small-source late terms are open. The power-bound route in L10871 avoids
requiring this stronger all-time summation.

## Tested likelihood reweightings

For a general likelihood t^O/h^K, the canonical atom calculation has
ratio kappa_t=2^(7/5+7/4)3^(-7/4)h/t. It is tested on each original's
own 28-window time, including its canonical prefix. At t=2,h=3/2,
kappa_t^20=2^23/3^15<1. However the tilted logarithmic drift is positive:
the odd probability is 2/3, giving (2/3)log_2 3-1>0. For the smooth
power transfer with exponent beta>=1, its homogeneous mean is

```text
(2/3)2^(-beta)+(4/9)(3/2)^beta.
```

It equals one at beta=1, has positive derivative there and positive
second derivative. Thus it expands for every beta>1. Canonical source
contraction alone does not propagate an integrable power envelope.

At t=6/5,h=11/10, the canonical sum is bounded by a regular source
of exponent 7/5: its ratio is greater than one but less than 2^(7/20),
as the exact twentieth-power certificates in the evidence show. The
homogeneous mean at that exponent is at most 272/275<1, using
2^(-7/5)<19/50 and (3/2)^(7/5)<177/100.
Nevertheless [[theory/spine_potential/L10876_tilted_even_resolvent_domination/_index|the complete even-resolvent profile fails at exact sources]].
Its moving family retains an infinite-tail upper enclosure; the failure is
not inferred from a truncated series.

The quarter root-coordinate power envelope also fails pointwise. For
m=2^H-1, the root return in L10870 has r=H,v=0 and
F(m)=(3^H-1)/2. With u(m)=(m+1)^(-3/2), the ratio of the one
transported contribution d(m)u(m) to u(F(m)) has fourth power

```text
3^H(3^H+1)^6/2^(7H+7)>=(3/2)^(7H)/128,
```

which is unbounded. This is the root-coordinate version of the same
need for aggregate source payment. No local profile failure refutes the
fixed-source global bound in L10872.

The repairs change what has to be estimated: first the original atom is
paid, then the true even-return kernel removes the ambiguous root horizon,
and integer distinctness makes a subcritical polynomial mass bound enough.
The remaining estimate concerns the actual transported law at every age.
