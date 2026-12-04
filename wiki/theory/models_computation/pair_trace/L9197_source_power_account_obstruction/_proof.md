---
name: theory/models_computation/pair_trace/L9197_source_power_account_obstruction/_proof
desc: "Complete argument and scope for L9197."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9197_source_power_account_obstruction/_proof

***

For the positive odd map S(x)=(3x+1)/2^a, a=v_2(3x+1), write
x_i=S^i(y), A_i=sum_(j<i)a_j, c_i=3^i/2^A_i, L_i=x_i/c_i,
w_i=L_i^(-2), and tau for the first hit of 1. The inverse operator is
(P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3) when its predecessor is a
positive odd integer, and zero otherwise; P=sum_(a>=1)P_a.
All sums over sources or endpoints below are over positive odd integers.
Every inverse term retains its whole affine carry and terminal oddness.
The identity L_(i+1)=L_i(1+1/(3x_i)) gives L_i>=y and the limit
L(y)=lim_i L_i(y) in [y,infinity].

The preceding obstruction leaves a concrete repair: make the discount
depend on the original source. For real p,s>=0 with s-p<1 define

    r_p(y)=y^(-p), H_s(y)=y^s, q_s(y)=H_s(y)/(1+H_s(y)),
    V_(p,s)(x)=sum_(y odd,n>=0:S^n y=x)
                     c_n(y)^2 r_p(y)q_s(y)^n.               (P13)

This retains the source tag, includes every depth, and gives larger
sources a growing waiting scale when s>0. Its original cost is finite:

    sum_x V_(p,s)(x)/x^2
      =sum_y r_p(y)sum_n L_n(y)^(-2)q_s(y)^n
      <=sum_y [y^(-p-2)+y^(s-p-2)]<infinity.                 (P14)

Repeated visits on a cycle are included. The exact defect is

    V_(p,s)(x)-(PV_(p,s))(x)
      =r_p(x)-sum_(y,n>=1:S^n y=x)
          c_n(y)^2 r_p(y)(1-q_s(y))q_s(y)^(n-1).            (P15)

Despite the finite cost, every member of this declared two-parameter
family has negative surplus at an actual endpoint. One path y->x of
length n contributes the following debt divided by the birth reward:

    R=c_n(y)^2 (x/y)^p H^(n-1)/(1+H)^n,    H=y^s.           (P16)

Two witnesses cover the entire range.

* For 0<=s<=1 take y=255, word 1^7, x=4373 and c=2187/128.
  Then 1<=H<=255 and (x/y)^p>=1. The function H^6/(1+H)^7
  increases through H=6 and then decreases, so its minimum on this
  interval is an endpoint. Both c^2/2^7=(9/8)^7 and
  c^2*255^6/256^7 are greater than one. Thus R>1.
* For s>=1, the cost condition implies p>s-1. The actual source 27
  reaches x=1079 in n=26 odd steps, with c=3^26/2^36 and x>27^2.
  Replacing p by s-1 lowers R to

      c^2 (27/x)(x/27^2)^s q_s(27)^26.

  Both s-dependent factors increase. At s=1 the expression is
  (c^2/28)(27/28)^25. Bernoulli gives (27/28)^25>=3/28,
  and 3c^2/784>1. Thus R>1 again.

All other liabilities are nonnegative, so each witness already forces
negative surplus. The two witnesses cover the two independent exponents at once.

This is an exact failed construction of a source-dependent all-depth
account with a proved finite original cost. It does not refute arbitrary
source scales, an additional freely chosen multiplicative scale,
non-power rewards, or a credit depending on the realized history. No
logarithmic horizon cutoff, generic real average or changing original
measure was used.
