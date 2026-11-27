---
name: theory/models_computation/pair_trace/L1402_repeated_return_budget/reservoir_bounds
desc: "Finite step and run discounts, logarithmic exponential reservoirs, and their bounded tails on the repeated rational-return witnesses."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# theory/models_computation/pair_trace/L1402_repeated_return_budget/reservoir_bounds

***

This proves the reservoir corollaries of
[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402]].
The arguments use only T(x)+1<=(3/2)(x+1) on positive integers, and the
explicit bounded negative cycles in [the proof](_proof.md).

## Step discounts

Write H_x=log_2(x+1). Then
a(T^j x)<=H_x+j log_2(3/2). Thus F_theta and W_theta are finite for
every fixed 0<theta<1, with bounds O_theta(H_x+1) and
O_theta((H_x+1)^2).

At the initial mixed-cycle family and both repeated-return endpoints, the
current height is O(K). There remain at least 3K/4-O(1) matching parity
steps with the corresponding bounded negative cycle. Since the latter
has bounded a and no pole, all valuations before that shortened endpoint
agree as well. The weighted tails are at most
O_theta(K^2 theta^(3K/4-O(1))). The matched part has a bounded infinite
periodic sum. F and W are therefore bounded at all three configurations.

The state is always s_0 and Q is bounded there. Every term except
M_00(s_0)L^2 in family 1 is O(K) or O(1), hence o(K^2). No coefficient
sign is needed.

## Discounting successive odd runs

For odd x let l_0=a(x), the length of its current odd run; for even x
let l_0=0. For i>=1 let l_i be the lengths of subsequent maximal odd
runs, omitting intervening even steps. A positive orbit cannot remain
even forever, so these are defined even without convergence. Set

~~~text
F^R_theta(x)=sum_(i>=0) theta^i l_i,
W^R_theta(x)=sum_(i>=0) theta^i l_i^2, q=log_2 3.
~~~

At the start of the i-th run the logarithmic height is at most H_x q^i.
Indeed l<=H at the start of a run, and that run raises the height by at
most l log_2(3/2), so the next height is at most qH; intervening even
steps decrease it. Induction yields l_i<=H_x q^i and

~~~text
F^R_theta(x)<=H_x/(1-theta q),
W^R_theta(x)<=H_x^2/(1-theta q^2).
~~~

We use both only when 0<theta<q^(-2). Each of the bounded non-pole
negative cycles has a bounded positive run length and a bounded time
between runs. At the configurations used in L1402, at least cK-O(1)
complete runs match, for some c>0, and the height at the last matching
run boundary is O(K). The remaining weighted tails are
O_theta(K^2 theta^(cK-O(1)))=o(1). Both reservoirs stay bounded, proving
family 2 by the same common-beta calculation.

For reference, the exact run transitions are F'=F-1,
W'=W-2a+1 on an odd step; both are unchanged on an even-to-even step;
and F'=F/theta, W'=W/theta on an even-to-odd step. Run discounts cannot
be substituted into step-discount formulas without these changes.

## Exponentiating the valuation before discounting

For theta=1/8, set S_theta(x)=sum theta^j 2^(a(T^j x)) and U=log S.
Since 2^a<=x+1,

~~~text
1/(1-theta)<=S_theta(x)<=(x+1)/(1-3theta/2),
S_theta(Tx)=(S_theta(x)-2^a(x))/theta.
~~~

At the repeated-return endpoint the real size is at most
O(2^K(3/2)^(K/4)). With m=3K/4-O(1) future matched steps, the tail is
bounded by a constant times

~~~text
2^K(3/2)^(K/4)(3/16)^(3K/4)
  =(3*8^(-3/4))^K=o(1).
~~~

The initial endpoints have smaller tails. The matched sums are bounded
because their negative cycles avoid -1. Thus U and Q_U are bounded at
all three configurations. Family 3 again has precisely the common leading
coefficient M_00(s_0).

This reservoir does repair one particular loss of step discounting. At a
fixed negative anchor z first hitting -1 at time tau, a positive lift
x=v2^K+z has a(T^tau x)=K+O(1). One term gives S(x)>=c 2^K, and the
height bound gives S(x)<=C 2^K. Hence U(x)=K log 2+O(1), independent
of the fixed delay in its leading coefficient. This repair is compatible
with the obstruction: it says nothing about the simultaneous costs of
bounded non-pole cycles.

## Nonlinear boundary

The common-beta argument also applies to continuous degree-two homogeneous
corrections in scaled coordinates (L,F_X,F_Y), or (L,U_X,U_Y), with
the same value at the height-axis profile. It does not apply to
L^2 f(F_X,F_Y) when f retains the unscaled reservoir values, since its
leading coefficient may distinguish the two limiting cycles. Nor does it
apply automatically to full endpoint or time-dependent coefficients.
