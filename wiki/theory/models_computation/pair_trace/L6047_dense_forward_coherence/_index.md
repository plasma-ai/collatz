---
name: theory/models_computation/pair_trace/L6047_dense_forward_coherence
desc: "Aperiodic words built from 110 and 1110 can have integer real affine value without the same 2-adic value."
tags: []
sources: []
id: L6047
statement: |
  For every infinite concatenation of the blocks 110 and 1110, if its
  real affine series Phi_R is an ordinary integer, then its parity-realizing
  2-adic affine series Phi_2 equals that integer.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6047_dense_forward_coherence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6047_dense_forward_coherence/_refutation|_refutation]]: A bounded rational shadow with strictly growing dyadic denominator gives real value minus four and the wrong initial parity.

[[theory/models_computation/pair_trace/L6047_dense_forward_coherence/evidence/_index|evidence/]]: the dense real-coherence counterexample and exact repair tests.

***

For a binary word with successive one positions $s_0,s_1,\ldots$, put

\[
 \Phi_{\mathbb R}=-\sum_{j\geq0}\frac{2^{s_j}}{3^{j+1}},
 \qquad
 \Phi_2=-\sum_{j\geq0}\frac{2^{s_j}}{3^{j+1}},
\]

where the two series are evaluated in their respective completions.
Both converge for every concatenation of $110$ and $1110$.
The second is the unique $2$-adic starting point with that parity word.

The [explicit aperiodic construction](_refutation.md) has
$\Phi_{\mathbb R}=-4$ while $\Phi_2$ is odd. It refutes the displayed
forward implication even with bounded gaps between odd letters. It
does not show that $\Phi_2$ is rational or an ordinary integer.
The converse question, whether an ordinary positive integer $\Phi_2$
can have an infinite dense word without real coherence, remains open.

The [exact evidence](evidence/_index.md) checks the first 160 blocks,
the growing dyadic denominators and the real affine identity. The
infinite conclusion follows from the written invariant, not a prefix
census. All standing is author-recorded, tier 0.

## Roadmap

The refutation is complete. The converse question stated above remains
open.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/dense_diagonal|The source-selection analysis]]
explains why this refutation does not exclude a fixed positive integer.
