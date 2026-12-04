---
name: theory/models_computation/pair_trace/L7832_averaged_inverse_power_window
desc: "The averaged inverse-power coefficient has critical exponents one and two; its interpretation is strictly averaged."
tags: []
sources: []
id: L7832
statement: |
  For w_alpha(y)=y^-alpha, the exact inverse shortcut sum at m is
  w_alpha(m)[2^-alpha+1_(m=2 mod 3)(3/2)^alpha(1-1/(2m))^-alpha].
  The asymptotic mean of this relative coefficient over the three
  endpoint residue classes is f(alpha)=2^-alpha+(1/3)(3/2)^alpha.
  For real alpha, f(alpha)=1 exactly at alpha=1,2 and f(alpha)<1
  exactly when 1<alpha<2. Separately, if #(Gamma intersect [1,N])
  >=N^gamma/K, then sum_(y in Gamma,y<=N)y^-s >=N^(gamma-s)/K
  for s>=0. No pointwise transfer contraction, annular bound,
  negative-s inequality or obstruction to every inverse-square method follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7832_averaged_inverse_power_window

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7832_averaged_inverse_power_window/_proof|_proof]]: Complete argument and precise limits for L7832.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
