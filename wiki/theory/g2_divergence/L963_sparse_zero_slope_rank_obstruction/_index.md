---
name: theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction
desc: |
  Opposite triangular max-plus products cannot give a depth-two weak
  rank when zero diagonals are at most the persistent length slope.
  Positive multiplier permutations and powers of nine force the
  steady one slope down to one, contradicting actual long 110 runs.
tags: []
sources: []
id: L963
statement: |
  Fix finite integers K,d>=1. Read canonical positive binary words
  low bit first. The first bit b sets memory q=b and a finite real
  row u_b; each later bit e multiplies the row in max-plus arithmetic
  by A_(q,e) and updates q to (2q+e) mod 2^K; finish with a finite
  real column h_q. For each q, A_(q,0) has finite real entries exactly
  on and above the diagonal, and A_(q,1) exactly on and below it;
  all other entries are minus infinity. Suppose u_b[0]>=1, h_q[0]>=0,
  A_(q,e)[0,0]=1 and every diagonal entry of every A_(q,0) is at
  most one. Let R(n) be the resulting scalar word value, so R(n)
  is at least the binary length of n. No such R satisfies
  R(T(n))<=R(n) for every n>=2 with v_2(n+1)<=2. Hence the same
  coefficient class fails at every larger depth cap. Arbitrary finite
  memory, dimension, signed finite weights and one-digit diagonals
  are included. Zero-digit diagonals above one, other support patterns,
  and restrictions on one actual whole future are not covered.
  [map: shortcut T; arithmetic: max-plus]
status: proved
tier: 0
lean: Collatz.L963.claim
depends_on: []
created: 2026-10-21T16:02:37Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_proof|_proof]]: Actual multiplier loops equate periodic max-plus rates. The exact
order of nine modulo powers of two supplies arbitrary long one-runs;
their excess weight contradicts the uniform single-one-block bound.

[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence/_index|evidence/]]: Exact powers-of-nine subgroups, prescribed one-runs, rational periodic
path rates and a literal positive segment check the sparse obstruction.

***

This rejects the dominant-endpoint supplier in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|sparse
switching SAT construction]]. It also rejects its unit-diagonal
specialization. The argument preserves the entire positive word and
its order; it is not a finite-window count obstruction.

The [proof](_proof.md) compares periodic max-plus growth rates on
actual positive multiplier loops. Powers of nine realize arbitrarily
long prescribed low one-runs. A persistent length path can enter a
higher-slope state before such a run and leave it afterward, forcing
a rate increase inconsistent with the periodic permutation equalities.
If no one-state slope exceeds one, an actual long `110` segment gives
the contradiction directly.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The proof is elementary
integer arithmetic and finite weighted-path reasoning. It consumes no
outside theorem or project-claim premise. The local evidence supplies
finite exact controls, not an exhaustive coefficient search or an
independent warrant. No divergent positive orbit is excluded. The
declaration named in the `lean:` field, `Collatz.L963.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.

## How to verify

Read the proof, especially the complete positive loop realization and
the distinction between max-plus cycle rates and ordinary eigenvalues.
From the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence/main.py`.

## Roadmap

No gap remains in the stated obstruction. Raising a zero diagonal or
changing the support removes a hypothesis but constructs no rank.
The all-depth coefficient or actual-orbit link remains open in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]].
