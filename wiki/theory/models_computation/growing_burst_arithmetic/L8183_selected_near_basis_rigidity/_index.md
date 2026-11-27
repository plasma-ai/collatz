---
name: theory/models_computation/growing_burst_arithmetic/L8183_selected_near_basis_rigidity
title: "L8183: Selected near-basis rigidity"
desc: "Selected near bases do not force Hankel degeneracy."
tags: []
sources: []
id: "L8183"
statement: "For every binary word of length at least 32, let Lambda_m(J) be the integer kernel of the m by J matrix (epsilon_(i+k))_(0<=k<m,0<=i<J), with (m,J)=(8,18),(9,20),(10,22), rho=243/128 and lambda=128/243. If each rational kernel has a full basis of integral rows c with 0<|c(rho)|<=||c||_1 lambda^m and maximum l1 norms respectively at most 40,47,58, then at least one of the corresponding leading (m+1)-square digit Hankel minors is zero."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# L8183: Selected near-basis rigidity

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8183_selected_near_basis_rigidity/_refutation|_refutation]]: Exact counterexample to the statement and its scope.

***

For every binary word of length at least 32, let Lambda_m(J) be the integer kernel of the m by J matrix (epsilon_(i+k))_(0<=k<m,0<=i<J), with (m,J)=(8,18),(9,20),(10,22), rho=243/128 and lambda=128/243. If each rational kernel has a full basis of integral rows c with 0<|c(rho)|<=||c||_1 lambda^m and maximum l1 norms respectively at most 40,47,58, then at least one of the corresponding leading (m+1)-square digit Hankel minors is zero.

## Standing and scope

The [exact counterexample](_refutation.md) records the counterexample.
This claim is tier 0, with no independent review or formal verification.
The stronger source-conditioned native repair remains open; this counterexample does not refute L529.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|exact finite evidence]] retains the required
inputs and checks every stated computational witness. Its finite domains do
not establish an infinite-orbit conclusion. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed
descent sketch]] states the operation enabled and the remaining target gap.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

The stated proposition is refuted at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|research sketch]] retains the stronger native and source-conditioned questions that the counterexample does not decide.
