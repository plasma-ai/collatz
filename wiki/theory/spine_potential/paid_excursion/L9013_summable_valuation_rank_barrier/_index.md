---
name: theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier
desc: "A finite logarithmic height moment does not make a countable rational valuation bank a primitive-rank charge."
tags: []
sources: []
id: L9013
statement: |
  Fix q>9/8. Let alpha_a,beta_b be nonnegative weights on countable
  rational centers excluding positive integers, with
  sum alpha_a(1+log H(a))+sum beta_b(1+log H(b)) finite, where
  H(r/s)=abs(r)+s in reduced form with s>0. For any real h(n)=o(log(n+1)),
  F(n)=log_q(n+1)+h(n)+sum alpha_a v3(n-a)-sum beta_b v2(n-b)
  cannot satisfy F(z)-F(n)>=1 on every positive literal primitive edge
  of L9003. Requiring only words 1 and 110 already gives a contradiction.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:08:13Z
---

# theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier/_proof|_proof]]: Proof of L9013.

***

The logarithmic height moment pays the entire infinite tail during
the atom-isolation limit. This extends the finite-bank obstruction without
assuming that a countable bank behaves like a finite truncation.

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the primitive-edge definition]].
Its words 1 and 110 are the only edge types needed in the proof.
Neither L9005 nor the absence of divergent orbits follows from this obstruction.

## Verification

Author-recorded proof; no independent verification tier is asserted.
Read [the argument](_proof.md). From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
states the finite coverage and retains every required witness. Computation
does not replace the general mathematical argument.

## Roadmap

Signed weights, non-atomic banks, banks without the height moment,
history dependence and source-dependent charges remain outside this result.
The [[research/spine_potential/paid_excursion/arithmetic/_index|arithmetic supplier analysis]]
places this result in the whole-target sketch.
