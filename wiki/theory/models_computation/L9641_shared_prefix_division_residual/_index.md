---
name: theory/models_computation/L9641_shared_prefix_division_residual
desc: "A shared-prefix Bezout identity constructs literal four-coordinate residuals for a precisely bounded whole tail alphabet."
tags: []
sources: []
id: L9641
statement: |
  Fix a nonempty native prefix P with (t,q,b)=(2^a_P,3^k_P,B_P)
  and integers u,v with uq+vt=1 and abs(u)<=t/2. Let permitted nonempty
  tails have one common type and numerator span Delta. Suppose full
  blocks PV have type (K,A), T=2^A>Q=3^K and Delta<2(T+Q).
  Every cyclic concatenation of these blocks using two distinct block
  words has a literal residual u(y_(s+1)-y_s)+v(x_(s+1)-x_s)
  of magnitude strictly between zero and two, for some adjacent cuts.
  Its coefficient sum is zero, support at most four, mass at most
  2(abs(u)+abs(v))<=t+q+1, height at most max(abs(u),abs(v)), and its
  original numerator satisfies tN=rho_(s+1)-rho_s and 0<abs(N)<2D.
  For the full tail alphabet of length l and weight b, its exact
  numerator span is (2^(b-l+1)-2)(3^(l-1)-2^(l-1)).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9641_shared_prefix_division_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9641_shared_prefix_division_residual/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/_index|shared exact evidence]] recomputes the
specified finite domains, original numerators, costs and native controls.
Finite tests do not replace the written argument for an unbounded conclusion.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/_index|source-transfer sketch]] keeps universal interval selection
open and distinguishes restricted family coverage from the cycle-exclusion target.
