---
name: theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter/_proof
desc: "Alternating numerals and a suffix-maximum envelope force positive self drift."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter/_proof

***

Standing: author derivations; the sandwich-rate filter consumes L5347 Section 1.
No finite fit is a certificate of universal weakness.

## A power-of-two family excludes negative self drift

Suppose the zero readout has only its self argument,

    (G_0(p))_0=max(0,p_0+z),                z>=-1,

and the odd readout is a min row containing its self argument with weight a.
Then (G_1(p))_0<=max(0,p_0+a), whatever the auxiliary counters do.

Assume z<0 and a+z<0. On the tail (01)^r the upper scalar recurrence is

    u_(r+1)=max(0,max(0,u_r+z)+a).

If a>=0 it equals max(a,u_r+z+a) and reaches a after finitely many steps;
if a<0 it reaches zero. Since a<-z<=1, its eventual value is strictly less
than one. The actual counter is bounded by this recurrence.

The integer n_r=(4^(r+1)-1)/3 has canonical tail (01)^r, and its actual odd
shortcut step is

    n_r -> 2^(2r+1).

The two lengths are 2r and 2r+1. The target readout is eventually zero because
its word consists only of zeros and z<0. Hence W(n_r)-W(C(n_r))<0 for all
sufficiently large r. This is an infinite family of actual failing edges,
not a claim about a divergent trajectory.

The new finite fit has p_0(1)=308217/8, z=-1, a=1/2. Exact replay at r=77055
gives source readout 1/2, target readout zero, and weakness slack -1/2.
The much smaller edge 171->257 already fails with slack -9/8.
All three arguments of its odd min are operationally genuine: arguments
1,2,0 are uniquely minimal at integers 3,7,509 respectively, with their
floors inactive. This differs from merely enabling several syntactic arguments.

## A stronger self-row rate filter

Keep the self-row hypotheses, without a sign assumption on z or a. Let

    U(w)=max(0, sum of weights on a suffix of w),
    weight(0)=z,                         weight(1)=a.

The empty suffix is allowed. The scalar floored recurrence from zero equals
U(w), and p_0(w)<=p_0(1)+U(w). Further,

    U(uv)<=U(u)+U(v).

For fair independent bits its expected rate is

    gamma^+=max((z+a)/2,0).

For completeness, the strong law gives every prefix sum mu*k+o(N), uniformly
in k<=N, where mu=(z+a)/2. Thus every suffix sum is mu*(N-k)+o(N), and its
maximum has rate max(mu,0). The linear bound permits bounded convergence.

The lower envelope zero is superadditive and W>=L. L5347's arithmetic
sandwich therefore makes a universally weak W require

    z+a >= 2*(q0-1)=2*(theta-1)/(theta+1),   theta=log2(3).

A convenient exact rational necessary consequence is z+a>=4/9:
3^7>2^11 gives theta>11/7 and hence 2*(theta-1)/(theta+1)>4/9.
This is imposed only when the zero readout is the singleton self row and the
odd min actually contains the self row. Other support profiles are not narrowed.

## The one-digit cycle threshold

L5980's argument works with any rational c<theta-1, not just c=1/2.
The exact inequality 3^12>2^19 gives theta-1>7/12. Thus any weak certificate
has a nonempty one-digit game region containing the readout, every min edge
and one selected max edge of which satisfy

    w_1ij+v_j >= v_i+7/12.

The same region/potential certificate with this threshold is still only a
necessary condition. No initial-counter or weight bound has been introduced.
The fitted self min weight 1/2 is incompatible even with this simple necessary
condition; large initial constants conceal that failure in finite samples.
