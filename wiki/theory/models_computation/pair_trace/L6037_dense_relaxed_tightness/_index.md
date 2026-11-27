---
name: theory/models_computation/pair_trace/L6037_dense_relaxed_tightness
desc: "A periodic binary backbone with genuine even steps has a positive-measure all-head no-gain set in an independent ternary model, including unit original coordinates."
tags: []
sources: []
id: L6037
statement: |
  Prescribe the binary backbone (110)^infinity independently of a
  ternary original coordinate beta_0=b+3u, where u is Haar in Z_3
  and b is either 0 or 1. Evolve beta_t by the prescribed shortcut
  positive 3x+1 affine branches and set A_t=3^O_t/2^t. A finite
  incoming word of length M and odd count P is guarded when its
  entire backward path is in Z_3, with no real positivity restriction.
  Its relative clock is (3^P/2^M)/A_t. The conditional probability
  that any time t>=0 has any guarded head with relative clock >1
  is less than 131/500 for b=0 and less than 777/1000 for b=1.
  Thus the unit class b=1 has conditional measure >223/1000 with
  no gain at any time or incoming length. The coordinates are
  independent; this is not a positive-integer Collatz counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6037_dense_relaxed_tightness

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/_proof|_proof]]: First-hit weights for the negative 5,7,10 cycle and a prefix-free Haar flow bound all incoming gains on the independent 110 backbone.

[[theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/evidence/_index|evidence/]]: A fresh finite first-hit sum, analytic tail and separate direct full-guard enumeration test the dense relaxed theorem without scratch data.

***

The [proof](_proof.md) uses first entries into the negative periodic
cycle to avoid repeated-cycle overcount. A finite exact sum and a
uniform analytic tail control all times and all incoming words.
The unit original class rules out an explanation based only on
initial divisibility by three.

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_index|The all-ones relaxed example]]
is a comparison, not a premise. The present argument includes
periodic even steps and derives its boundary estimate independently.
Its formal real coordinate has finite completion and bounded shadow.
The same fixed positive integer cannot realize the infinite binary
word: a prefix $(110)^j$ requires $2^{3j}\mid n+5$.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/_index|The source-entry argument]]
uses this scope distinction to locate the missing coupling of the
binary, ternary and physical coordinates. The theorem does not
exclude a construction using that coupling.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) recomputes
every finite first-hit input and both rational sums, and separately
enumerates complete affine guards in a bounded window. The infinite
bound uses the written tail proof. No independent review is claimed.

## Roadmap

The relaxed assertion is closed at author standing. A fixed-positive-integer
source supplier remains open. Before substantial use of this barrier,
the first-hit indexing, pre-exposure clock inequality and boundary union
are the pivotal obligations for an independent adversarial reading.
