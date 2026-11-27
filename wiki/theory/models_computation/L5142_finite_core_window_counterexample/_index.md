---
name: theory/models_computation/L5142_finite_core_window_counterexample
title: "An integer counterexample to the rate-3 window supplier"
desc: "The odd integer 16408062403 has positive defect and a core-avoiding shifted window, but record gain 526 exceeds 3T=516."
id: L5142
statement: "For S(n)=(3n+1)/2^a(n) on positive odd integers, a(n)=v2(3n+1), A_s(n)=sum_(i<s)a(S^i n), H(n)=floor(log2(n^8)), J(n)=max{s>=0:A_s(n)<=H(n)}, lambda(n)=max_(0<=s<=J(n))(19s-10A_s(n)), and x(n)=max(0,19-10a(n)+lambda(Sn)-lambda(n)), take m=16408062403, n_t=S^t m, T=1+J(Sm), and mu_t=19t-10A_t(m)+lambda(n_t). Then x(m)=43>0, T=172, min_(0<=t<=T)n_t=20132507>=33, and mu_T-mu_0=526>516=3T. Hence the universal G3 implication is false."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# An integer counterexample to the rate-3 window supplier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5142_finite_core_window_counterexample/_proof|_proof]]: Exact horizons, maxima, core avoidance, and the violated G3 inequality for two explicit positive odd integers.

[[theory/models_computation/L5142_finite_core_window_counterexample/evidence/_index|evidence/]]: Complete integer refutation certificates and fixed controls.

***

The explicit integer \(m=16408062403\) refutes the universal implication
\(x(m)>0\) and \(\min_{0\le t\le T}n_t\ge33\Rightarrow
\mu_T-\mu_0\le3T\), with every definition in the statement.
The [finite arithmetic proof](_proof.md) retains the full endpoint window
and its exit. It uses one actual positive odd integer trajectory.

**Standing.** Proved by author-recorded exact integer computation, tier 0.
No independent review or formal verification is asserted. The proof uses
no termination theorem and no unproved premise.

**Scope.** This is a counterexample to
[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|the literal G3 supplier]].
It does not refute Collatz. A second start, \(10383226991\), has record
gain \(519>507=3T\). Both starts still satisfy the strict endpoint-rank
drop \(n_T^{10}2^{\lambda(n_T)}<m^{10}2^{\lambda(m)}\).
They do not refute that weaker test or a supplier with different horizons.

## How to verify

From the repository root:

~~~sh
uv run --no-sync python wiki/theory/models_computation/L5142_finite_core_window_counterexample/evidence/main.py
~~~

The [evidence entry](evidence/_index.md) checks both entire certificates
and compares two implementations. The integer inputs and all their
valuations are retained; cached success output is not an input.

## Roadmap

The literal G3 assertion is refuted. The
[[research/models_computation/coupled_window_refutation/_index|research account separates the refutation from surviving finite-window tests]]
and records the scoped construction tests. A replacement supplier
requires its own statement and proof.
