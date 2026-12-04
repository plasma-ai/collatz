---
name: theory/g2_divergence/L4899_binary_run_correction_budget/_proof
title: "Bounded run corrections and the difference obstruction: proof"
desc: "Switch gains have a bounded exact product, and no bounded integer correction repairs the smaller difference into a binary source."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Bounded run corrections and the difference obstruction: proof

***

Let rho=p/q and lambda=q/p. Along a constant run starting at t_j,

~~~text
z_(t_(j+1))+e_(t_j)=rho^r_j (z_(t_j)+e_(t_j)).
~~~

Multiplying the switch corrections therefore gives exactly the
displayed telescoping identity for Theta_J. Iterating the affine
recurrence also gives

~~~text
z_0 <= lambda^t z_t <= z_0+1-lambda^t.
~~~

Adding lambda^t e_t and dividing by z_0+e_0 proves both bounds.
At a switch time t, either correction has absolute logarithm
log(1+1/z_t)<=1/z_t. Since z_t>=z_0 rho^t and all switch times
are distinct positive integers, summing the geometric series gives
1/(z_0(rho-1)). On an infinite nonconstant address the limiting
growth constant C is strictly between z_0 and z_0+1, and the
product tends to C/(z_0+e_0). This uses the same original source.

For consecutive switches with following run length s, a direct
two-run calculation gives the stronger exact identity

~~~text
(1+delta/Y)(1-delta/Y_next)
    =1+delta*(1-lambda^s)/Y.
~~~

Thus the positive paired gains are real, but have a bounded total
product. Their existence does not force unbounded original-source
payments.

For the difference W=z'-z, subtraction gives

~~~text
W_k=R(z_k+e_k)/q,
qW_(k+1)=pW_k+R delta_k,
delta_k=e_(k+1)-e_k in {-1,0,1}.
~~~

If z=106 mod115 then z>=106, 0<W<z because rho<2, and W=0
mod115. Suppose a bounded integer H gives a binary output with
digits eta in {0,1}. It must satisfy

~~~text
qH_(k+1)-pH_k=R(eta_k-delta_k),
H_k=-(R/p) sum_(j>=0)(eta_(k+j)-delta_(k+j))*lambda^j.
~~~

The second equality follows by iterating backward and using
boundedness. Since -1<=eta-delta<=2, it implies -2<=H_k<=1.
The recurrence modulo R, using q=p=13 with gcd(13,R)=1,
gives H_(k+1)=H_k modR. The four possible integers are distinct
modulo R, so H is constant. For a constant H=h the output digit
is eta=delta-h. No h accepts both delta=1 and delta=-1; these
both occur on an aperiodic binary address. Moreover none of
{-2,-1,0,1} has coset 106 modR, so a bounded correction cannot
restore that coset while producing a binary recurrence, even without
aperiodicity. This proof allows
H to depend on the entire future. It does not exclude unbounded H.

The finite check replays 3072 switches and 1212 two-run identities
on actual sources, and enumerates every possible bounded-carry edge.
On the nine-block source 9197231643956315, the first interior
difference repaired by h=-9 has z=50111411884547446 and
x=15687050676901807, with residues 118 and 47 modulo128.
It immediately exits the two-block language. The comparison W<z
is at this interior cut, not a claim that taking a tail decreased
the original n.
