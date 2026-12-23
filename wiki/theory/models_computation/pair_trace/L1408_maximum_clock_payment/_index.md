---
name: theory/models_computation/pair_trace/L1408_maximum_clock_payment
desc: |
  The window of twice the larger endpoint's bit length has unbounded
  upward jumps. The same converging adjacent pairs defeat every
  nonnegative height coefficient.
tags: []
sources: []
id: L1408
statement: |
  For the shortcut 3x+1 map and the positive adjacent configurations and
  compensated energy defined below, there exist finite constants beta>=0
  and C>=0 such that W_(t+1)^(beta)-W_t^(beta)<=C for every original
  positive start n and all t>=0, where W_t^(beta) is the future maximum
  of Qhat_(t+j)+beta P_(t+j)^2-j over 0<=j<=2 bit_length(max(X_t,Y_t)).
status: refuted
tier: 0
depends_on: [L1407, L14134, L14135]
created: 2026-10-24T20:45:00Z
updated: 2026-12-22T21:08:49Z
---

# theory/models_computation/pair_trace/L1408_maximum_clock_payment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_refutation|_refutation]]: Two first visits to 233 at times of the same parity, followed by
a comparison at equal odd counts, give adjacent starts with arbitrarily
large positive discrepancy at (233,1). A new term at lag 17 then
defeats every nonnegative height coefficient.

[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/_index|evidence/]]: Exact positive window witnesses, the first visit from 233 to one and affine score comparisons for both terminal phases.

***

**The larger-endpoint clock fails even on pairs whose two orbits
reach one.**

## Statement

Use T(x)=x/2 on positive even x and T(x)=(3x+1)/2 on positive odd x.
Let A_t count odd departures before time t. For the adjacent starts
n,n+1 use the definitions of
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus|the
compensated-energy calculus]] and the following window.

~~~text
X_t=T^t(n), Y_t=T^t(n+1), d_t=A_t(n)-A_t(n+1),
a(x)=v_2(x+1), r_t=a(X_t)-a(Y_t),
Qhat_t=d_t^2+d_t*r_t+r_t^2/2,
H(x)=log(x+1)+log(3/2)*a(x), P_t=H(X_t)+H(Y_t),
h_t=2 bit_length(max(X_t,Y_t)),
W_t^(beta)=max_(0<=j<=h_t)[Qhat_(t+j)+beta P_(t+j)^2-j].
~~~

The refuted claim asks for some finite beta>=0 and some finite C>=0,
both independent of the original n and t, such that
W_(t+1)^(beta)-W_t^(beta)<=C for every n>=1 and t>=0. Every W is finite
without convergence and satisfies W>=Qhat>=d^2/2.

## Unbounded jumps

The [refutation](_refutation.md) constructs actual adjacent pairs reaching
(X_t,Y_t,d_t)=(233,1,D) with D arbitrarily large and positive.
For D>=5 and every beta>=0 the two windows satisfy

~~~text
W_(t+1)^(beta)-W_t^(beta)
 >=5D+51/2+beta[(log 10935)^2-(log 2673)^2].
~~~

The term at lag 17 from t enters the next window. Its quadratic has
linear coefficient 10 in D, against at most 5 in the old window.
Its height also exceeds every old height. For each finite C>=0 one
pair and time therefore violate the proposed bound for all beta>=0.

## Finite witnesses and the other terminal phase

The value C=1 fails for every beta>=0. For the original pair 27,28, the
two windows at t=16 and 17 have exact simultaneous maxima

| t | (X,Y,d) | h_t | max(Qhat_(t+j)-j) | max R(X_(t+j))R(Y_(t+j)) |
| --- | --- | --- | --- | --- |
| 16 | (233,2,5) | 16 | 51 | 2673 |
| 17 | (350,1,6) | 18 | 201/2 | 10935 |

Here R(x)=3^a(x)(x+1)/2^a(x), and P=log(R(X)R(Y)). One index attains
both maxima in each row, at absolute times 18 and 33 respectively. Thus

~~~text
W_17^(beta)-W_16^(beta)
 =99/2+beta[(log 10935)^2-(log 2673)^2]>1.
~~~

The integer product comparison makes this an exact counterexample without
decimal logarithms. The same example refutes the assertion that every
truncated maximum equals the full future supremum with penalty j.
The latter, when finite, has upper drift at most one.
For this particular orbit its finiteness is checked by reaching {1,2}.

At n=156977263,t=506 the configuration is
(233,2,55), and the beta=0 windows have values 3351 and 7301/2.
For every beta>=0 their increment is at least

~~~text
599/2+beta[(log 10935)^2-(log 2673)^2].
~~~

Indeed at (233,2,D), D>=5, the old beta=0 maximum is D^2+6D-4,
and its run-end product is at most 2673. The new window contains a
point of value D^2+11D+41/2 with product 10935, giving an increment
at least 5D+49/2 plus the displayed height difference. The proof of
unbounded reachability uses the phase Y_t=1. It requires no such
conclusion at Y_t=2.

For beta=0 only, n=844995354,t=178 gives window values 2723/2 and
2137, hence increment 1551/2.

## What it does not give

The proposed uniform bound would imply convergence by the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|least-bad-pair argument]].
The counterexamples vary n. They leave open the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments|cumulative bound for each fixed start]],
which is equivalent to convergence. In the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|first-descent and discrepancy-clock variant]]
the upper start n+1 in this family descends at the first step.
The estimate for surviving pairs remains open.

## Standing

Author-recorded refutation, tier 0. The [argument](_refutation.md)
derives reachability and the window comparison from the following inputs
at their recorded standing.

**Dependency roles.**
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407 defines the compensated quadratic and height]].
Its minimum-clock family alone does not control the larger window.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134 supplies first visits to 233]]
at modulus one, the case independent of the Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135 bounds the loss of simultaneous site and count agreement]]
at zero count offset. Both estimates are used at tier 0.

## How to verify

Check the time parity selection and subtract the unconditional failure
probability before restricting to the two visits. In the window comparison,
lag 17 from t has penalty 16 at t+1.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/main.py`.
This checks the 54 steps from 233 to one, the two phase calculations
and the finite witnesses. Unbounded reachability uses the written proof.

## Roadmap

The uniform upper bound is refuted. The fixed-start cumulative problem
requires separate control of the newly exposed records along one orbit.
