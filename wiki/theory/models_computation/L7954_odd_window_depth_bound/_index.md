---
name: theory/models_computation/L7954_odd_window_depth_bound
desc: |
  L7954: injective fixed-odd-count windows give a pointwise sublinear power bound on literal sub-record depth for every odd multiplier at least three and either sign.
tags: []
sources: []
id: L7954
statement: |
  For an odd integer a>=3 and c in {-1,1}, let T(x)=x/2 on even positive
  integers and T(x)=(a*x+c)/2 on odd ones. Let D_a^c(y) be the maximum m
  such that x_0,...,x_m=y is a T-orbit segment with 0<x_i<y for i<m.
  For y>=2 put L=log2(a), K=min{j>=1:a^j>=y}, ell=ceil(K*L),
  Q=ceil(log2(y)), B_k=K*(ell+1+Q)+(ell+1-K)*binomial(ell,K), and
  B_m=ceil(ell*B_k/K)+Q. Every such path has at most B_k odd inputs
  and at most B_m steps. In particular D_a^c(y) is
  O_a(y^h*sqrt(log(y+1))+log(y+1)^2), where h=H(1/log2(a))<1 and
  H(p)=-p*log2(p)-(1-p)*log2(1-p) is the binary entropy.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:36:33Z
---

# theory/models_computation/L7954_odd_window_depth_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7954_odd_window_depth_bound/_proof|_proof]]: Proof of L7954, with its hypotheses, controls and exact limitations.

***

The [proof](_proof.md) counts distinct codes at the actual endpoint
precision of one literal path. It assumes neither a large minimum
nor a narrow height strip.

**Standing.** Author-recorded complete proof, tier 0. No independent
review or Lean verification is claimed. The general sparsity method is
not asserted to be novel.

For context, [[../library/garcia_tal_1999_dossier/_index|Garcia--Tal's
power-saving transversal bound]] is a literature antecedent for
pointwise orbit sparsity at multiplier three. The proof here is
self-contained and does not import that theorem or its parameters.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py`.
The finite check exhausts literal inverse paths through endpoint 256 for
$3x+1$, $3x-1$ and $5x+1$, testing code injection and each finite
inequality. The infinite theorem follows from the proof, not the census.

## Roadmap

The power bound is proved. Improving its positive-entropy window count
to logarithmic depth remains open in
[[research/record_depth_duality/_index|the complete record-time sketch]].
At this proved power scale the complementary forward exclusion is
equivalent to boundedness, so this result does not produce a weaker
FAST supplier.
