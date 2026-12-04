---
name: theory/models_computation/pair_trace/L6072_finite_source_renewal/limits
desc: "Exact positive renewal increments, the failed scalar resolvent bound, and the unpaid source-dependent propagation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6072_finite_source_renewal/limits

The [entry estimate](_proof.md) does not count all visits after an entry.
Write \(u_P=\rho^P\mu_P\), omitting the constant leading-even factor
\(a_s\). At \(s=3/2\), the exact quadratic-field computation behind
[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_index|L6071's positive one-count increments]]
splits as follows. Decimals are displays of exact values checked by the
local evidence, not inputs to sign decisions.

| \(B\) | \(u_3([1,B])\) | \(u_4([1,B])\) | near stay | near descent from above \(B\) | wrap |
|---:|---:|---:|---:|---:|---:|
| 5 | 2.303096965 | 2.313493886 | 1.518897900 | 0.580356103 | 0.214239883 |
| 10 | 4.045230997 | 5.437809025 | 2.303708475 | 2.221851047 | 0.912249504 |

The last three columns sum to the fourth-count mass. Both near stays
and descents require propagation control. Even pointwise near-stay
contraction fails: from \(q=1\), the endpoints 2 and 1 have total
weight \((3/2)^s+(3/4)^s>1\).

## The scalar resolvent repair is too strong

Let

\[
R_B(q)=\sum_{t\ge0:T^t(q)\le B}A_t(q)^s.
\]

Multiplying the wrap estimate \(O(B^\kappa)\) by a uniform bound
\(R_B(q)=O(B^{1-\kappa})\) would give a linear payment. At \(s=3/2\)
this proposed uniform bound is false. For odd \(k\ge1\), take
\(q=2^k-1\), a unit modulo three, and \(B=3^k-1\). The word \(1^k\)
is actually realized and gives

\[
T^k(q)=B,\qquad
R_B(q)\ge(3/2)^{sk}=(B+1)^{s\log_3(3/2)}.
\]

The last exponent is about \(0.5536\), exceeding
\(1-\kappa\), about \(0.0493\). A bound weighted by the actual entry
distribution is not refuted: these large rows may receive small entry
weights. The required relation between row size and entry weight is
precisely the missing input.

The strict comparison does not depend on the decimal displays:
\((3/2)^3=27/8>3\) gives \(s\log_3(3/2)>1/2\), whereas
\(\rho/\sqrt3=3/(2\sqrt2-1)>1\) gives \(\kappa>1/2\).

## Reciprocal conjugation leaves residual weight

For an actual odd-to-odd step \(q\mapsto y=(3q+1)/2^a\), conjugation
by \(h(q)=q^{-s}\) changes the clock weight to

\[
(3/2^a)^s\frac{h(y)}{h(q)}
=\left(\frac{3q}{3q+1}\right)^s<1.
\]

This identity supplies a real loss at each step. On a hypothetical
divergent source, however, L6000 bounds the reciprocal sum, so the
infinite product of these factors remains positive. An argument that
deletes that residual weight needs an additional fixed-integer input.
Neither this identity nor a pointwise bound on the entry mass supplies it.

The open term, for the linear target, is

\[
U_{\le}(B)=\sum_{\substack{1\le m\le B,\ t\ge0\\
x_t(m)\le B,\ O_t(m)\ge\lceil\log_\rho B\rceil}} A_t(m)^s.
\]

For the qualitative target replace the count threshold by
\(P_{1,s}\) from the proof and seek \(o(B^s)\). A fixed original source
can enter the canonical range early and then contribute indefinitely
through actual near dynamics. Dropping its source restriction or
resampling its future digits does not bound that contribution. A
pointwise repair \(R_B(q)=O_q(B^{s-\epsilon})\), with
\(\epsilon>0\), would itself exclude divergence of \(q\); it is not an
easier consequence of the entry estimate.
