---
name: theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing
desc: "Every fixed high binary block of a nondegenerate biased parity measure becomes uniform."
tags: []
sources: []
id: L5354
statement: |
  For 0<p<1, let y_j be independent Bernoulli(p) bits and let r_M be the
  residue modulo 2^M given by -sum_(0<=j<M,y_j=1) 2^j 3^(-s_j), where
  s_j=sum_(0<=i<=j)y_i and the inverse is taken modulo 2^M. For every
  fixed integer b>=1, the law of floor(r_M/2^(M-b)) converges in total
  variation to the uniform law on {0,...,2^b-1} as M tends to infinity.
  The same conclusion holds after fixing any finite initial parity word.
status: proved
tier: 0
lean: Collatz.L5354.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_proof|_proof]]: Adjacent parity swaps, translation-invariant interval energy and finite cyclic-walk mixing.

[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/evidence/_index|evidence/]]: Exact inverse parity, swap and interval-smoothing checks at explicitly finite sizes.

***

The [proof](_proof.md) uses disjoint adjacent parity swaps and an
interval-overlap energy. The early odd count randomizes a multiplier,
while the interval energy removes a translation that can depend on that
multiplier. This dependence is retained throughout the argument.

This is a statement about deliberately randomized finite parity words.
It does not make a particular positive integer orbit typical, and it
does not say that the entire M-bit law approaches Haar measure. It
supplies the arithmetic input to
[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|the signed max-plus obstruction]].

The adjacent-swap smoothing mechanism is related to the arithmetic-window
argument in L1201. The proof here derives the Bernoulli version directly
and does not assume that claim or an unrefereed source.

## Verification

Author-recorded, tier 0. The infinite statement is supported by the
written proof, not by the finite checks. No independent review is
asserted. The declaration named in the `lean:` field,
`Collatz.L5354.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). It follows the adjacent swaps, the interval energy and
the multiplier mixing of the proof, states the block law as the finite
sum over the first M bits with the product Bernoulli(p) weight, reads
fixing an initial parity word as conditioning on it, and bounds the law
of the early multiplier pointwise rather than in total variation. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/evidence/main.py
```

The checker tests inverse parity coding against actual map iteration,
adjacent swaps through length 12, and four exact smoothing identities
with translated cell bounds.

## Roadmap

The stated pointwise block-mixing conclusion has no remaining gap in the
author argument. No effective rate uniform in the block length is claimed.
