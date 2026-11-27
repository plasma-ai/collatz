---
name: theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft
desc: "A finite guarded inverse code can add any given high-clock unit head while preserving every previously accepted head."
tags: []
sources: []
id: L6027
statement: |
  Let a finite partition of the positive ternary-unit endpoints
  into residue cells r modulo 3^d carry, in each cell, a finite
  nonempty set of nonempty prefix-free inverse codewords, legal
  with unit sources throughout their cells.
  Acceptance permits finite concatenation with a stop inside the last
  codeword. For a given actual unit head v at x with clock>1, there
  is a finite refinement accepting v and preserving every old accepted
  head at every positive unit endpoint. Unroll every old terminal b
  that is a prefix of v using all old children at I_b(x), then add v
  at its first exit. A sufficient target depth is
  max(d_original,P(v)+1,max_b(P(b)+d_b)), where d_b is the old selected
  cell depth at I_b(x). If old blocks have odd proportion at least 1/3
  and at least two alternatives per row, both properties are retained,
  with possibly more than two alternatives. Finite refinements are
  cofinal in kappa_U(x) at each fixed positive unit endpoint.
status: proved
tier: 0
depends_on: [L6008]
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_proof|_proof]]: Unrolling the old prefix tree along a supplied head preserves its language, and ternary refinement keeps every guard.

[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence/_index|evidence/]]: Full guards and exact partition checks for monotone and localized inverse-code grafts.

[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/examples|examples]]: A guarded 30-symbol internal graft preserves old heads and recovers the unequal-count gain from 1567 to 703.

***

The [construction](_proof.md) is conditional on an actual donor.
It preserves the whole incoming guard and all old accepted finite
heads, including those that stop inside a codeword. It does not
select a donor on every original forward orbit.

**Dependency role.** [[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies the positive-cycle and finite-source attainment argument]],
which restricts to unit sources for the cofinality corollary.

The [worked construction](examples.md) inserts a 30-symbol head at
2287 and thereby admits a 74-symbol head into 8930 from source 703,
with the original source 1567 and its entire conductor retained.
The source certificate is checked directly; no predecessor-density
theorem is an assumed premise.

## Roadmap

Finite monotone encoding is proved. A source-conditioned choice of a
strictly improving donor at some moving endpoint remains open.

## Verification

Author-recorded, tier 0. No independent review or Lean proof is asserted.
The [executable evidence](evidence/_index.md) states its finite scope;
universal conclusions use the written argument.
