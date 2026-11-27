---
name: theory/models_computation/annular_gluing/L5009_finite_core_record_growth
title: "Record growth outside a finite terminal core"
desc: "A refuted rate-three inequality on coupled integer windows; its conditional logarithmic stopping-time argument has a false antecedent."
tags: []
sources: []
id: L5009
statement: "For every positive odd integer m, use c=8 and the definitions of L5007. Put n_t=S^t m, A_t=sum_(i<t) v2(3n_i+1), w_t=19t-10A_t, lambda_8(n)=10 Lambda_8(n), and mu_t=w_t+lambda_8(n_t). Let T=1+J_8(Sm). If X_8(m)>0 and n_t>=33 for every 0<=t<=T, then mu_T-mu_0<=3T."
status: refuted
tier: 0
depends_on: [L5007, L5142]
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T13:28:19Z
---

# Record growth outside a finite terminal core

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_refutation|_refutation]]: Complete horizons at two actual odd integers violate G3 while preserving the distinct endpoint rank drop.

[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/conditional_bound|conditional_bound]]: A proof that G3 pays both total odd time and the cumulative finite-horizon defect, with no remaining infinite-climb premise.

[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/evidence/_index|evidence/]]: Complete positive-integer G3 certificates, including full endpoint horizons, positive defect and core avoidance.

***

## Statement and standing

Use [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's actual integer horizons and defect]],
with \(c=8\). For one start \(m\), put

\[
n_t=S^t m,\quad w_t=19t-10A_t,\quad
\mu_t=w_t+\lambda_8(n_t),\quad T=1+J_8(Sm).
\]

Thus \(\mu_t\) is ten times the anchored walk maximum in the finite
window beginning at \(t\). The claim is

\[
(G3)\qquad
X_8(m)>0\ \hbox{and}\ \min_{0\le t\le T}n_t\ge33
\quad\Longrightarrow\quad \mu_T-\mu_0\le3T.
\]

The endpoint maximum uses its own full horizon. It is not truncated to
the first window. This universal integer assertion is refuted at author
standing, tier 0, by
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142's complete positive-integer certificates]].
At m=16408062403, the positive defect has 10X_8(m)=43, T=172,
the minimum through T is 20132507, and the gain is 526>516=3T.
The [refutation](_refutation.md) reconciles the exact conventions.
No independent tier is asserted.

## Conditional consequence

All positive odd integers at most 31 reach 1 in at most 41 odd steps.
The [author-recorded conditional argument](conditional_bound.md) proves
that \(G3\), together with this finite fact, would imply

\[
\tau(m)\le2008\bigl(\log_2 m+\Lambda_8(m)\bigr)+50
\le\frac{82328}{5}\log_2 m+50
\]

for every positive odd \(m\), and the explicit cumulative defect bound

\[
\sum_{t\ge0}X_8(S^t m)
\le\frac{81}{10}\left[2008\bigl(\log_2 m+\Lambda_8(m)\bigr)+50\right].
\]

This conditional implication has a false antecedent and supplies no
unconditional route to convergence. Its telescoping argument is retained
as a mathematical implication. No implication from Collatz back to \(G3\), or strict weakening
of the target, is asserted. The logarithmic bound is an additional
quantitative demand on the proposed supplier. L5003 excludes a unit-descent
potential with coefficient-one logarithmic ceiling, not this larger
conditional stopping-time coefficient.

## Tests and integrality

The finite probe passes the 4242 eligible states in the 832482-state forest of
odd starts below \(2^{20}\), plus the eligible named-family windows.
The largest forest ratio \((\mu_T-\mu_0)/T\) is \(101/61\), at 3711,
with endpoint 395 and minimum window value 47. These are finite tests.

The assertion fails for a positive odd rational cycle lying entirely
above 33. Its exact witness and the least positive integer lift are in
[[research/models_computation/annular_gluing/finite_horizon/rational_controls|the rational control analysis]].
The integer lift has a different horizon and zero defect. Positivity
and the affine identity alone therefore do not supply the missing estimate.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5009_finite_core_record_growth/evidence/main.py
```

The local entry point checks both complete integer refutations. The
[[research/models_computation/annular_gluing/finite_horizon/evidence/_index|finite-horizon evidence page]]
retains the separate forest tests and conditional arithmetic at their
finite scopes.

## Roadmap

- [x] Refute \(G3\) on actual positive odd integers with complete horizons.

The [[research/models_computation/annular_gluing/finite_horizon/_index|coupled two-window configuration]]
retains the failed supplier and distinguishes the open rank-descent and
global cost questions. The displayed counterexamples do not refute those
different assertions. A replacement supplier needs its own statement.
