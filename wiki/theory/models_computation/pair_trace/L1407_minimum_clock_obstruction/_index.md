---
name: theory/models_computation/pair_trace/L1407_minimum_clock_obstruction
desc: "A positive family with one terminal endpoint defeats every finite minimum-endpoint window with fixed run-end height credit."
tags: []
sources: []
id: L1407
statement: |
  For the shortcut 3x+1 map, define Qhat,H,P and V_t as below. For every
  finite nonnegative integer-valued h on positive integers, fixed finite
  beta>=0 and fixed finite real-valued waiting penalty psi, no finite
  C satisfies V_(t+1)-V_t<=C for all positive adjacent starts and all
  t>=0. The maximum defining V_t uses h(min(X_t,Y_t)). If psi(0)=0,
  each V_t is finite and at least d_t^2/2.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1407_minimum_clock_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_proof|_proof]]: A modular exponent progression produces positive adjacent trajectories with unbounded six-step growth in every fixed minimum-clock score.

[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus|calculus]]: A compensated odd-count square pays terminal phases, while run-end height identifies the exact remaining even-reset costs.

[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence/_index|evidence/]]: Exact modular progressions, six-step positive witnesses, and compensated-energy identities for L1407.

***

## Definitions

Let T be the shortcut 3x+1 map and let A_t count odd entries before time t.
For an ordinary positive adjacent start (n,n+1), write

~~~text
X_t=T^t(n), Y_t=T^t(n+1), d_t=A_t(n)-A_t(n+1),
a(x)=v_2(x+1), r_t=a(X_t)-a(Y_t),
Qhat_t=d_t^2+d_t*r_t+r_t^2/2,
H(x)=log(x+1)+log(3/2)*a(x), P_t=H(X_t)+H(Y_t).
~~~

Fix any h from the positive integers to the finite nonnegative integers,
any finite beta>=0, and any fixed finite real-valued function psi on the
nonnegative integers. Define

~~~text
V_t=max_(0<=j<=h(min(X_t,Y_t)))
       [Qhat_(t+j)+beta P_(t+j)^2-psi(j)].
~~~

The theorem excludes a finite uniform upper drift constant for this V.
If psi(0)=0, then V>=Qhat>=d^2/2; all the maxima are finite without
assuming convergence. The obstruction requires no convexity of psi.
Time-dependent or endpoint-dependent penalties, and horizons depending on
the larger endpoint, d, the original start, or time, are outside the claim.

## Standing and significance

Author-recorded proof, tier 0. [The proof](_proof.md) gives an explicit
positive adjacent family. [The calculus](calculus.md) derives the
compensated quadratic, its terminal-cycle invariance, and the exact
run-end height account. Those are partial payments, not a convergence
estimate.

This theorem refutes placing run-end height credit inside the finite
future maximum in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments|arithmetic
boundary-payment attempt]]. The example h(x)=2 bit_length(x), psi(j)=j
includes every fixed beta>=0. The repair using the larger endpoint is
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|open
at a different boundary estimate]].

The counterfamilies vary their positive initial integer. They do not refute
a bound whose constant may depend on that original integer or a fixed
annulus, and do not refute the Collatz conjecture.

## How to verify

Read the modular construction and its six-step comparison. From the
repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence/main.py`.
The finite evidence checks the arithmetic progression, affine identities,
exact square increases, and local energy calculus without floating arithmetic.

## Roadmap

The stated uniform exclusion has an author proof. A clock retaining the
unsettled endpoint, or a payment accumulated on the fixed original orbit,
needs its own estimate; neither is excluded by this theorem.
