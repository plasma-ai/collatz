---
name: theory/models_computation/L5141_coupled_window_residue_criterion
title: "An exact residue criterion for integer window failures"
desc: "Complete finite valuation words characterize integer G3 counterexamples by three height intervals and two record inequalities; the system is realized."
id: L5141
statement: "With the positive odd integer map and window definitions below, an integer G3 counterexample exists if and only if there are N>=2, positive integers a_0,...,a_(N-1) with a_0=1, and 0<=j<T<=V=N-1 satisfying the finite arithmetic system below: A_0=C_0=0, A_(i+1)=A_i+a_i, C_(i+1)=3C_i+2^A_i, E=A_N, R=((2^E-C_N)3^(-N)) mod 2^(E+1) in (0,2^(E+1)), n_i=(3^i R+C_i)/2^A_i, and w_i=19i-10A_i; n_i>=33 for i<=T; 2^A_j<=R^8<2^A_(j+1); 2^(A_T-1)<=n_1^8<2^(A_(T+1)-1); 2^(A_V-A_T)<=n_T^8<2^(A_N-A_T); max_(1<=i<=T)w_i>max_(0<=i<=j)w_i; and max_(T<=i<=V)w_i-max_(0<=i<=j)w_i>3T. Every such system has 2^(A_T-6)<=R^8<2^A_T and A_T>=41. Every actual integer counterexample is the least positive representative R of its complete endpoint-exit cylinder."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# An exact residue criterion for integer window failures

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5141_coupled_window_residue_criterion/_proof|_proof]]: Proof of the finite arithmetic equivalence, its least-residue necessity, and its realized and rejected fixtures.

[[theory/models_computation/L5141_coupled_window_residue_criterion/evidence/_index|evidence/]]: Complete fixed residue fixtures and integer counterexamples.

***

Use \(S(n)=(3n+1)/2^{a(n)}\), \(a(n)=v_2(3n+1)\), on positive
odd integers. Set \(A_s(n)=\sum_{i<s}a(S^i n)\),
\(H(n)=\lfloor\log_2(n^8)\rfloor\), and
\(J(n)=\max\{s:A_s(n)\le H(n)\}\), including \(s=0\). Define

\[
\lambda(n)=\max_{0\le s\le J(n)}(19s-10A_s(n)),\qquad
x(n)=\max\{0,19-10a(n)+\lambda(Sn)-\lambda(n)\}.
\]

An integer G3 counterexample is a positive odd \(m\) with
\(T=1+J(Sm)\), \(n_t=S^t m\), \(w_t=19t-10A_t(m)\), and
\(\mu_t=w_t+\lambda(n_t)\), satisfying

\[
x(m)>0,\qquad \min_{0\le t\le T}n_t\ge33,\qquad
\mu_T-\mu_0>3T.
\]

The [proof and finite system](_proof.md) show that such counterexamples
are exactly the least positive odd residues satisfying the displayed
word conditions. In particular all three horizons are determined by
the reconstructed integer heights, including the entire endpoint window.

**Standing.** Author-recorded proof, tier 0; no independent review or
formal verification. The result uses no termination premise.

**Scope.** This is an equivalence, not an exclusion theorem. The
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|explicit integer failures realize the system]].
That link is an application, not a premise of the equivalence.

## How to verify

Read [_proof.md](_proof.md). From the repository root:

~~~sh
uv run --no-sync python wiki/theory/models_computation/L5141_coupled_window_residue_criterion/evidence/main.py
~~~

The finite fixtures reject the frozen rational horizon configuration,
retain an integer control satisfying G3, and realize the criterion with
two actual integer counterexamples. The equivalence itself rests on the
written proof.

## Roadmap

The equivalence and shell are proved at author-recorded standing.
The system is explicitly realizable, so a universal arithmetic
exclusion is false. The
[[research/models_computation/coupled_window_refutation/_index|research account]]
states the consequences for the finite-window route.
