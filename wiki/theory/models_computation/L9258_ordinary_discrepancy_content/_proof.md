---
name: theory/models_computation/L9258_ordinary_discrepancy_content/_proof
title: "Proof of ordinary-source discrepancy and content"
desc: "Actual-source recurrence forces a large first discrepancy and a fixed-coordinate primitive cost."
tags: []
sources: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T19:35:00Z
---

# Proof of ordinary-source discrepancy and content

Put p=243,q=128,R=115, b_j=Rv_j-9 and w_j=b_j+epsilon_j.
The actual source equation is qv_(j+1)=pv_j-9+epsilon_j, where v_j
is a positive ordinary integer and epsilon_j is binary. Therefore
qb_(j+1)=pb_j+R epsilon_j. All endpoints used below must be available.

## The first discrepancy

For an integer polynomial f define

~~~text
s_j=sum_i f_i epsilon_(j+i),   t=s_0,
N_j=sum_i f_i b_(j+i)+t,       delta_j=s_j-t.
qN_(j+1)=pN_j+R delta_j.                                  (11)
~~~

The last identity follows by multiplying each actual source equation
by f_i and summing. Suppose N_0=sum f_i w_i=0. If delta_j=0 for
j<j0, then N_j=0 through j0. At the first nonzero discrepancy a,

~~~text
qN_(j0+1)=R a,             q divides a.                    (12)
~~~

This divisibility follows from gcd(q,R)=1. It already holds for
2-adically integral endpoints and is not by itself an exclusion of
2-adic sources. Ordinary integrality is used in the real size trap
that can force N_0=0, and in the positive-source comparison below.
Since every b_j=-9 modulo R, N_0=0 also implies R|N_j for all j.
Thus C_j=N_j/R are ordinary integers satisfying

~~~text
qC_(j+1)=pC_j+delta_j,
C_0=...=C_j0=0,            C_(j0+1)=a/q.
~~~

In L9257's notation, A>=q and B>=A, so A+B>=2q. These parameters
cannot satisfy A+B<q/(p/q)^alpha for positive alpha. This proves
incompatibility of those premises, not existence of an infinite source.
An independent binary supplier with a small discrepancy could still
prove such a source impossible.

## Primitive content

Assume j0>=m and put r=m-1. Form U,T,g_i as in
[[theory/models_computation/L9257_first_discrepancy_kernel_repair/_index|L9257]]:

~~~text
u_k=X^(j0-k) f,
g_i=a^r E_i-sum_k [a^r T^(-1)c_i]_k u_k.
~~~

Each u_k has zero actual source evaluation, because j0-k<j0 and
N_(j0-k)=0 with the same column constant t. Hence

~~~text
N(g_i)=a^r w_i,       w_i=q(v_(i+1)-v_i).                  (14)
~~~

The second identity is the v recurrence with qv_i subtracted. Its
numerator is 115v_i-9+epsilon_i>=106, so each integer increment
D_i=v_(i+1)-v_i is strictly positive.

For every integer kernel vector gamma, the weighted columns are constant
for j=0,...,m-1. Equation (11) then gives q^m N_m=p^m N_0, so q^m
divides N_0. This applies to each primitive integer vector g_i divided
by its coefficient content.

Every u_k starts in degree at least one. Thus (g_0)_0=a^r. Let D be
the positive content of g_0, write a=qc, and put nu=v2(D_0).
Since q^m divides N(g_0/D)=a^r qD_0/D and q=2^7,
v2(D)<=r v2(c)+nu. Also D|a^r, so the odd part of D divides the
odd part of c^r. Consequently

~~~text
||g_0/D||_1 >= |(g_0/D)_0| >= q^(m-1)/2^nu.               (15)
~~~

For a fixed original, nu is fixed. In comparison with the height trap
q^m/(kappa(p/q)^d+1), the ratio of the lower bound to that threshold
is (kappa(p/q)^d+1)/(q*2^nu), which tends to infinity with d whenever
kappa>0. This rules out this particular original-coordinate repair at
growing widths. It does not bound arbitrary combinations, coordinates
overlapping shifted supports, or an optimal useful selector.

## Increment content and constant runs

Subtract consecutive source equations to obtain
qD_(i+1)=pD_i+epsilon_(i+1)-epsilon_i. For every available r>=0,

~~~text
q^r | D_i  iff  epsilon_i=epsilon_(i+1)=...=epsilon_(i+r). (16)
~~~

For the forward implication, q|D_i forces the binary digit difference
to be divisible by q, hence zero. Then D_(i+1)=pD_i/q; iterate.
Conversely r equal transitions give q^r D_(i+r)=p^r D_i. Since p,q
are coprime and the increments are ordinary integers, q^r divides D_i.
For r=0 both assertions hold automatically.

The identities assert neither occurrence of long runs nor an infinite
binary source. A change of finite source with m cannot be used to treat
nu as the fixed constant of one original.

**Verification.** Author-recorded proof. Exact finite ordinary-source and
primitive-content checks accompany the [[research/cofactor_approximation/kernel_selection/width_repair/_index|width argument]].
No independent review or unrestricted source exclusion is claimed.
