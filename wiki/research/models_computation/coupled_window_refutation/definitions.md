---
name: research/models_computation/coupled_window_refutation/definitions
title: "Coupled integer windows"
desc: "Exact conventions for the finite-height windows, positive defect, and rate-3 supplier."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Coupled integer windows

On positive odd integers, including \(S(1)=1\), put

\[
a(n)=v_2(3n+1),\qquad S(n)=\frac{3n+1}{2^{a(n)}},\qquad
A_s(n)=\sum_{i=0}^{s-1}a(S^i n).
\]

Define

\[
H(n)=\lfloor\log_2(n^8)\rfloor,\qquad
J(n)=\max\{s\ge0:A_s(n)\le H(n)\},
\]
\[
\lambda(n)=\max_{0\le s\le J(n)}(19s-10A_s(n)),\qquad
x(n)=\max\{0,19-10a(n)+\lambda(Sn)-\lambda(n)\}.
\]

All these quantities are finite without a termination assumption:
\(a(n)\ge1\), so \(A_s(n)\ge s\). The empty prefix is included in the
maximum. The horizon is computed by the integer expression
\((n^8).\mathrm{bit\_length}()-1\), never a floating logarithm.

For one positive odd integer \(m\), write

\[
n_t=S^t m,\quad A_t=A_t(m),\quad w_t=19t-10A_t,\quad
\mu_t=w_t+\lambda(n_t),\quad T=1+J(Sm).
\]

The assertion under examination is

\[
(G3)\qquad
x(m)>0\ \text{and}\ \min_{0\le t\le T}n_t\ge33
\quad\Longrightarrow\quad \mu_T-\mu_0\le3T.
\]

These conventions agree with
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's definitions at horizon parameter 8]]:
\(\lambda=10\Lambda_8\) and \(x=10X_8\). Thus positivity of \(x\)
is exactly positivity of \(X_8\), and this is the literal assertion
[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|whose conditional consumer requires G3]].
These links identify definitions and the target, not premises of the
counterexample.

The endpoint window includes every index from \(T\) through
\(V=T+J(n_T)\). Its exit valuation, at index \(V\), determines \(n_{V+1}\)
and certifies that the window is complete. An endpoint maximizing offset
\(u\) is measured after \(T\): its absolute index is \(T+u\).
The distinction \(u>T\) versus \(u\le T\) concerns this local offset.

The related endpoint-rank comparison uses the positive integer

\[
R(n)=n^{10}2^{\lambda(n)}.
\]

A failure of G3 need not imply \(R(n_T)\ge R(m)\). The
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|two integer counterexamples]]
both satisfy \(R(n_T)<R(m)\).
