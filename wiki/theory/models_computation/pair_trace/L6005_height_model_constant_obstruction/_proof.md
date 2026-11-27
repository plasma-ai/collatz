---
name: theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_proof
desc: "Proof of L6005: The height-conditioned square-root survival bound fails for every constant at most 17/2."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_proof

***

[[theory/models_computation/pair_trace/L6004_signed_survival_transport/_index|L6004 defines the actual count and rational-branch reference]]
with the original start and threshold. Direct exact iteration shows
that at time 6 the only survivors of I_16 are 27 and 31, at heights
107 and 121. Their first descents are 59 and 56, so both remain at 55.

For a surviving rational reference branch from x with threshold m,
every length-i prefix with a odd choices obeys

```text
m^(a+1)*2^i <= x*(3*m+1)^a.
```

Indeed its height is at most x*(3+1/m)^a/2^i, as in L6004. Count
binary words satisfying these necessary conditions at every prefix,
by a dynamic program over i and a. Their fraction upper-bounds p_49.
The exact sum of the two fractions is
u=29357014177405/562949953421312. The evidence recomputes the integers
and checks 2>u and (2-u)^2>(17/2)^2*u without square roots.
Since z+kappa*sqrt(z) is increasing for z>=0, the actual smaller
mu also fails the bound. This proves the stated counterexample.

The auxiliary program counts a majorant of rational branches, not
literal residue continuations. Its direction is essential: an upper
bound on mu suffices to refute the proposed upper bound on S.
No unbounded family of required constants is inferred.
