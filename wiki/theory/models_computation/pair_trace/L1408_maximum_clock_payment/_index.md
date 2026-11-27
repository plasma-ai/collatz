---
name: theory/models_computation/pair_trace/L1408_maximum_clock_payment
desc: "Open bounded-drift payment for a finite future maximum whose horizon follows the larger positive endpoint."
tags: []
sources: []
id: L1408
statement: |
  For the shortcut 3x+1 map and the positive adjacent configurations and
  compensated energy defined below, there exist finite constants beta>=0
  and C>=0 such that W_(t+1)^(beta)-W_t^(beta)<=C for every original
  positive start n and all t>=0, where W_t^(beta) is the future maximum
  of Qhat_(t+j)+beta P_(t+j)^2-j over 0<=j<=2 bit_length(max(X_t,Y_t)).
status: open
depends_on: [L1407]
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T22:51:42Z
---

# theory/models_computation/pair_trace/L1408_maximum_clock_payment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/_index|evidence/]]: Exact positive window witnesses and a symbolic fixed-gate comparison exclude smaller constants while leaving L1408 open.

***

## Exact open statement

Use the shortcut 3x+1 map and actual original positive adjacent starts.
Define d,a,r,Qhat,H and P as in
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus|the
compensated-energy calculus]], and set

~~~text
h_t=2 bit_length(max(X_t,Y_t)),
W_t^(beta)=max_(0<=j<=h_t)[Qhat_(t+j)+beta P_(t+j)^2-j].
~~~

The open claim asks for some finite beta>=0 and some finite C>=0,
both independent of the original n and t, such that
W_(t+1)^(beta)-W_t^(beta)<=C for every n>=1 and t>=0. Every W is finite
without convergence and satisfies W>=Qhat>=d^2/2.

**Dependency roles.**
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407
supplies the compensated energy and explains why a minimum-only clock fails]].
Its bounded-window counterfamily does not control the larger window here.

## Standing and exact failed strengthening

Open, with no verification tier. The claim would imply convergence through
the least-bad-pair argument in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|fixed-annulus
sketch]]. No converse from convergence to this uniform drift statement is
held. There is no candidate solution of the conjecture on this page.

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
decimal logarithms. A larger C is not excluded. The same example refutes
the assertion that every truncated maximum equals the full future supremum
with penalty j: the latter, when finite, has upper drift at most one.
For this particular orbit its finiteness is checked by reaching {1,2}.

A larger reachable discrepancy strengthens the failed constant without
settling the open quantifiers. At n=156977263,t=506 the configuration is
(233,2,55), and the beta=0 windows have values 3351 and 7301/2.
For every beta>=0 their increment is at least

~~~text
599/2+beta[(log 10935)^2-(log 2673)^2].
~~~

Indeed at (233,2,D), D>=5, the old beta=0 maximum is D^2+6D-4,
and its run-end product is at most 2673. The new window contains a
point of value D^2+11D+41/2 with product 10935, giving an increment
at least 5D+49/2 plus the displayed height difference. An unbounded
*reachable* family of D at this gate would refute the claim; that
reachability is unknown. It cannot be assumed from the symbolic formula.

For beta=0 only, n=844995354,t=178 gives window values 2723/2 and
2137, hence increment 1551/2. These exact positive witnesses exclude
the corresponding smaller constants. They do not exclude every finite C.

## Remaining input and verification

The exact new-record term, its local arithmetic and the C-equivalent
fixed-orbit cumulative variant are developed in
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments|the
boundary-payment argument]]. It also retains the minimum-clock proof's
scope and both cyclic controls. No finite census supplies the missing bound.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/main.py`.
This checks the finite counterexample to the stronger unit bound, not the
open claim.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|first-descent
and discrepancy-clock repair]] removes the old fixed-gate witnesses while
leaving a different surviving-record estimate open. Its local and block
obstructions are scoped separately from this statement.

## Roadmap

Prove the stated upper drift for a concrete coefficient, refute its uniform
quantifiers by a positive family, or replace it with an explicit accumulated
payment on the original finite set of starts. Any replacement must keep
newly exposed records and removed maximizing points in the accounting.
