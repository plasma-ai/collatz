---
name: theory/g2_divergence/L4818_selected_correlation_energy_requirement/_proof
desc: "Author proof of L4818: A necessary Schur condition forces order N squared selected autocorrelation energy at critical scale, even for the weaker bounded-sum mass supplier."
tags: []
sources: []
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# theory/g2_divergence/L4818_selected_correlation_energy_requirement/_proof

***

Use [[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807's positive monomial Gram matrix]].
Separating its constant coordinate gives

```text
G=[[1+lambda N,lambda v*],[lambda v,D]],
b=1-1/[1+lambda N-lambda^2 v*D^(-1)v].
```

Here D>=I and ||v||^2=2R, because S is symmetric and its nonzero
frequencies all have nonzero time coordinate. Thus the Schur gain
is at most 2lambda^2 R. The assumption b<=epsilon gives

```text
1+lambda N-lambda^2 v*D^(-1)v <= 1/(1-epsilon),
2lambda^2 R >= lambda N-epsilon/(1-epsilon).
```

This includes an empty nonconstant support. Substitution of
lambda=1/N gives the critical-scale assertion.

Increasing r decreases lambda and enlarges H_(N,r), hence enlarges
the trial support. Each old trial becomes no more expensive and
remains available. Therefore b is nonincreasing in r. Nonnegativity
and (r+1)b_(N,r)<=sum_(k=0)^r b_(N,k) prove the bounded-sum
consequence. The retained-bank supplier bounds these full coherent
costs from above, so it also faces this necessary energy condition
at every applicable critical scale. If J equals r at N=4^r, use
the preceding scale; its lambda N=4 still forces order N^2 energy.
No claim that a selected collision count supplies the inverse-block
gain is made. The
[[theory/g2_divergence/L4814_matched_phase_collapse_failure/_index|matched collapse failure]]
shows why phase alignment remains an additional requirement.
