---
name: theory/models_computation/tao_power_rate/L1177_composition_window_balance
title: "L1177: exponential balance on a composition window"
desc: "A uniform fine-digit entropy bound above the geometric entropy threshold would imply the power-density target; its arithmetic supplier is open."
tags: []
sources: []
id: L1177
statement: "Let d_(n,h)=log 3-H(X_n mod 3^n | X_n mod 3^(n-1), A_n=h) for the uniform positive compositions of h into n parts, and let s* in (1,2) satisfy s* log s*-(s*-1)log(s*-1)=log 3. There exist s0,R,C,kappa with s*<s0<2<R, C,kappa>0 such that d_(n,h)<=C exp(-kappa n) for all integers n>=1 and h with s0 n<=h<=R n."
status: open
depends_on: [L1176, L1174, L1150]
created: '2026-10-24T22:56:41Z'
updated: 2026-10-24T23:11:46Z
---

# L1177: exponential balance on a composition window

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1177_composition_window_balance/recursion|recursion]]: Pascal decomposition gives a positive information loss and a common-frequency phase recursion, but no uniform lower bound on the actual loss.

***

## Statement and standing

The statement is **open**. It concerns the actual uniform composition
fibers, not arbitrary fine fields with compatible lower marginals.
The [exact recursion and conditional implication](recursion.md) state
what is held and where the estimate fails.

If the statement holds, split the original negative-binomial height law
at $s_0n$ and $Rn$. Chernoff bounds give

$$D_n^A\leq C'\big(e^{-\kappa n}+e^{-I(s_0)n}+e^{-I(R)n}\big),\qquad
 I(s)=s\log2-s\log s+(s-1)\log(s-1).$$

This is a sufficient stronger input than a weighted average estimate;
no equivalence with (H) is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_index|L1176 proves why a window starting strictly below s* cannot work]].
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174 transfers positive entropy decay to joint Fourier mixing]],
and [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150 transfers that hypothesis to power density]].

## Verification and evidence

The conditional implication and Pascal identities are author-recorded.
The [[research/models_computation/tao_power_rate/conditional_entropy|research account]]
records exact count diagnostics through depth 14 and their limitations.
No finite computation proves the uniform bound, and no independent review
or Lean proof is retained.

## Roadmap

The missing input is an arithmetic lower bound on the information gained
by the two actual branches of the Pascal recurrence, or another estimate
of their actual fine imbalance. Height monotonicity is false already at
$(n,h)=(2,7),(2,8)$. A universal posterior spectral gap is excluded by
[[theory/models_computation/tao_power_rate/L1175_positive_posterior_packets/_index|the positive-packet counterexample]].
The actual boundary data must remain part of the argument.
