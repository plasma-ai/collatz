---
name: theory/g2_divergence/L4290_paired_macro_additive_rigidity/_proof
title: "Proof of low-weight additive rigidity"
desc: "Integer zero propagation forces a periodic binary tail, whose rational fixed point lies below one; multiset counting gives the finite floor."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:10:39Z
---

# Proof of low-weight additive rigidity

This is an author-recorded proof. Put p=243, q=128, R=p-q=115 and r=p/q.

## Integer zero propagation

For the coefficients in the statement define

~~~text
u_t=sum_i c_i v_(t+i),       k_t=sum_i c_i epsilon_(t+i).
~~~

Their zero total weight cancels -9, so q u_(t+1)=p u_t+k_t. Since the
positive and negative weights both equal h, |k_t|<=h<q. If u_0=0,
integrality of u_1 makes k_0 a multiple of q of smaller absolute value
than q. Thus k_0=u_1=0, and induction gives u_t=k_t=0 for all t>=0.

Let d be the largest index with c_d nonzero. Then d>=1, and the relation
sum_i c_i epsilon_(t+i)=0 determines epsilon_(t+d) uniquely from the
preceding d bits. The actual sequence follows this deterministic rule on
at most 2^d states. Two states eventually repeat, so the binary sequence
is eventually periodic.

## A periodic tail cannot have a positive integral realization

Suppose a digit tail of period ell begins at J. One period has the form

~~~text
q^ell v_(J+ell)=p^ell v_J-D,
D=sum_(i=0)^(ell-1)(9-epsilon_(J+i))p^(ell-1-i)q^i.
~~~

Set A=p^ell-q^ell. The digit bounds and a geometric sum give
8/R<=D/A<=9/R<1. Repeating the period k times yields

~~~text
q^(k ell)(A v_(J+k ell)-D)=p^(k ell)(A v_J-D).
~~~

All endpoints are integers and p,q are coprime. Therefore q^(k ell)
divides the fixed integer A v_J-D for every k. That integer is zero,
forcing v_J=D/A<1, a contradiction. This uses one fixed integral chain,
not separately chosen finite completions.

Two different h-multisets with the same sum would give a forbidden zero
relation after cancellation, of positive weight at most h. Their sums
are therefore distinct.

## Counting and its scope

For v>=1, Rv-9+epsilon>0. Thus v_j strictly increases, and
v_j<r^j v_0 for j>0. The binomial number of h-multisets from the first m
endpoints fits in an interval with h(v_(m-1)-v_0)+1 integer values. Hence

~~~text
binom(m+h-1,h)<=h(v_(m-1)-v_0)+1<h(r^(m-1)-1)v_0+1.
~~~

At h=127,m=142 this says

~~~text
v_0 > (binom(268,127)-1)128^141 / (127(243^141-128^141)).
~~~

The integer floor of the right side plus one is
70393769113211895262619608856177380929. The evidence checks this exact
integer inequality. No optimization over all m is needed. At fixed h,
the count grows polynomially in m while the available range grows
exponentially. This gives a finite floor, not exclusion of every seed;
applying it at later, larger endpoints gives no descent.

## Limitation and controls

The high-weight identity

~~~text
243v_t-371v_(t+1)+128v_(t+2)=epsilon_(t+1)-epsilon_t
~~~

has initially zero and then unit evaluation on the literal positive
prefix 0010110 followed by a zero macro. Its positive weight is 371,
outside the proved range. Arbitrary-weight zero propagation is false.

The constants and digit interval are those of this normalized ternary
recurrence. The shortcut 3x-1 cycle 5,7,10 is retained as a control and is
not excluded. The quinary paired multiplier is 5^5/128, not 243/128;
no quinary orbit exclusion is asserted.
