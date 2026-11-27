---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/moving_filters
title: "Growing filters with a minimal source coefficient"
desc: "Explicit bounded-coefficient filters retain their source as width grows, but complete primitive height or zero evaluation blocks their unbounded supplier."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:10:39Z
---

# Growing filters with a minimal source coefficient

Put p=243,q=128,R=115,r=p/q. For every D>=1 there is an integer
polynomial gamma_D of degree D with

~~~text
gamma_D(1)=0,     q^D gamma_D(r)=R,
max_i |gamma_(D,i)|<=270.
~~~

This is an author-recorded construction. It lies outside the fixed-width
hypothesis of L4293, but the calculation below does not supply a useful
asymptotic certificate.

## Construction

Let n=D-1. Construct psi of degree n with q^n psi(r)=1. Start K_0=1.
For i=0,...,n-1 choose a_i in [-121,121] satisfying

~~~text
a_i q^(n-i)=K_i mod p,
K_(i+1)=(K_i-a_i q^(n-i))/p.
~~~

Set a_n=K_n. Telescoping gives sum_i a_i p^i q^(n-i)=1. After dividing
K_i by q^(n-i), the recurrence contracts by q/p with forcing bounded
by 121q/p. Its absolute value stays below max(1,121q/R)<135, so the
last integer coefficient has absolute value at most 135. For n=0 use
psi=1. Take gamma_D=(X-1)psi. Coefficient differences give the bound
270, and evaluation at r gives the displayed source value R.

## Finite integer carries and full height

For any D-bit word, choose its least positive normalized lift v_0<=q^D.
Truncate the inverse series at D to obtain

~~~text
v_i=C_D r^i+eta_i,     0<C_D<=v_0,     0<=eta_i<=9/R.
~~~

Then u_D=sum_i gamma_(D,i)v_i is an integer of absolute value at most
R+(9/R)||gamma_D||_1. Thus a growing-width source-preserving filter
really can have only linearly growing output on actual finite histories.
The exact full pullback is nevertheless

~~~text
q^D u_D=R v_0+B_D,       gcd(R,B_D) divides R and is odd.
~~~

For ONE fixed v_0, once q^D>2R v_0, either u_D=0 or
|B_D|>=q^D-Rv_0>q^D/2. In the second case primitive height exceeds
q^D/(2R), so the surplus is less than log_2(2R). The first case has
zero evaluation and is ineligible. Hence this particular moving-filter
family cannot provide unbounded useful surplus. The lost quantity is
primitive height, not even content or source cancellation.

The evidence constructs coefficients through degree 128 and tests all
1022 finite words of lengths one through nine. Those finite seeds vary;
their bounded outputs do not prove an infinite integer realization or
a uniform bounded-output theorem. Growing filters with different source
coefficients remain outside this obstruction.
