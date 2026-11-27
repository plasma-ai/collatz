---
name: theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows/_proof
title: Proof of quadratic multiplier growth with unbounded shadows
desc: |
  L1010: an explicit bounded-depth tape has positional divergence and a
  convergent real seed series, while its shadow tends to infinity at every
  time. Its two-adic seed is not classified as a positive integer.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:23:56Z
---

# Proof of quadratic multiplier growth with unbounded shadows

***

Use the conventions of [[theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows/_index|the statement]].

Write a_N=(N+C)^2/C^2. Minimality of O_N gives

```text
a_N <= P_N < 3a_N.                                      (1)
```

The threshold `2^N(N+C)^2/C^2` increases at each step by
`2((N+C+1)/(N+C))^2`, a number strictly between one and three.
Thus its base-three ceiling increases by zero or one. Across two
steps the threshold ratio is greater than three, so two consecutive
zero symbols are impossible. Across three steps the ratio is at most
`8(67/64)^2<9`, so three consecutive one symbols are impossible.
These conclusions follow by comparing the first threshold with its
minimal bounding power of three; they include ceiling boundary cases.
In particular every depth is at most two.

For any t, maximize `3d_(t+s)-2s` over s>=0. For s>=4 this quantity
is at most `6-8<0`, while its value at zero is nonnegative. A maximizer
therefore lies in [t,t+3]. If u is a maximizer, comparing it with all
later positions shows that u itself is pd. Hence pd times are cofinal,
and all have depth at most two. Equation (1) proves both multiplier
divergence and zero exponential growth.

The real seed term at i is `omega_i/(2P_(i+1))`. Equation (1) bounds
its total sum by

```text
(C^2/2) sum_(i>=0) (i+C+1)^(-2) < infinity.
```

Shifting the word multiplies its tail sum by P_t. At least one symbol
in each pair `(t+2k,t+2k+1)` is one. The upper bound in (1), followed
by an integral comparison for the decreasing square function, gives

```text
sum_(i>=t) omega_i/(2P_(i+1))
  >= (C^2/6) sum_(k>=0) (t+C+2+2k)^(-2)
  >= C^2/[12(t+C+2)].
```

The lower bound in (1) and the other integral comparison give

```text
sum_(i>=t) omega_i/(2P_(i+1))
  <= (C^2/2) sum_(i>=t) (i+C+1)^(-2)
  <= C^2/[2(t+C)].
```

Multiplying by the two bounds for P_t proves the asserted shadow
inequalities. The lower bound tends to infinity, so even cofinal
selection cannot produce bounded shadows.

All deductions concern this single infinite word. Its compatible
parity residues define a two-adic seed, but compatibility alone does
not make that seed an ordinary positive integer. This is exactly the
hypothesis absent from the counterexample. ∎
