---
name: theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion
desc: "A three-term norm certificate excludes every admissible single carry defect of a coprime mechanical exponent word, with an effective finite remainder."
tags: []
sources: []
id: L1064
statement: |
  Let K>=2 and A be positive integers with gcd(A,K)=1 and 2^A>3^K.
  Put v_i=floor((i+1)A/K)-floor(iA/K) for 0<=i<K. Choose
  cyclically adjacent positions i and i+1 and sigma in {-1,1}.
  Form w by replacing v_i by v_i+sigma and v_(i+1) by
  v_(i+1)-sigma, leaving every other letter unchanged. Assume all
  resulting letters are positive. Then the rational odd 3x+1
  cycle of w is not integral: 2^A-3^K does not divide rho(w).
  The conclusion also holds for every cyclic rotation of w.
  For an interior changed prefix, the normalized word polynomial
  admits a nonzero multiple with at most three terms. In the first
  positive cell A=bitlength(3^K), its norm is at most (5/2)^K for
  K>=9. L328 gives an effective exclusion for K>=500. The exact
  finite remainder K<500 contains 44864 positive and 44559 negative
  interior carries in 305 coprime cells, none integral. The other
  positive cells and the cyclic boundary carry are excluded directly.
status: proved
tier: 0
depends_on: [L328, L1053]
created: 2026-10-24T18:20:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_proof|_proof]]: Admissible one-prefix compression, three-term norm bounds, an effective length cutoff, and the exact finite remainder.

[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence/_index|evidence/]]: Exact effective-tail comparisons, exhaustive finite one-carry remainder, sparse norm identities, and integer map controls.

***

The [proof](_proof.md) compresses one admissible prefix carry to three
terms in $\mathbb Z[2^{1/K}]$. Admissibility bounds the term positions;
this is what makes the norm small. An explicit logarithm estimate
closes the tail, and exact full-conductor divisibility closes the finite
remainder. No bound on the number of odd/even blocks is assumed.

**Standing.** Author-recorded proof, tier 0. The norm interface is
[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053]].
The only transcendence input is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
two-logarithm measure]], with its stated qualification: its normalization
is verified in the corpus, while Rhin's Proposition is consumed as
published and its proof is not re-derived here. This result imports no
unrefereed revision and claims no independent examination or Lean proof.

This provides a coprime-cell test beyond the repeated-base construction
in [[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|L1063]].
For example $(2,1,1,2,2)$ has $\Delta=13$, $\rho=373$, and every
rotation above one. Its three-term certificate has norm 3. The case is
excluded using one literal admissible word and its entire conductor.

By
[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|L15012 (tier 0, author-recorded)]],
at the cells with $K<A<2K$ two admissible carries per cell are rotations
of the mechanical word itself: the one at the boundary, and the positive
interior carry at the prefix $p$ with $pA\equiv-1\pmod K$. Every other
admissible carry is, up to rotation, a single-lift word. So at these
cells the exclusion here also follows from any one of
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]],
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723]]
or
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065]],
which exclude the single-lift words, together with
[[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_index|L10998's one-jump clause]],
which excludes the mechanical word.

The restriction to one carry is essential to the proof's compression
bound. No assertion is made for arbitrarily many modified prefixes, for
noncoprime $(A,K)$, or for unrestricted words. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|full-target
sketch]] retains those gaps. L526 is not resolved.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence/main.py
```

The exact finite remainder is part of this proof. The entry point also
checks the tail comparisons, direct-word numerator identities, sample
field norms, and all required integer control cycles. No open obligation
remains in the stated lemma, under the disclosed published input.

## Roadmap

The stated single-carry coprime mechanical exclusion is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Handling arbitrarily many modified prefixes, noncoprime $(A,K)$, and unrestricted words in [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|the full-target sketch]] remains open.
