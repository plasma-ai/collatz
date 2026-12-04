---
name: theory/models_computation/L9583_positive_unit_word_size_bounds
title: "L9583: size bounds for positive unit word cycles"
desc: "Effective separation of powers bounds every phase by 2^p and the minimum by both 2^k and 3^k/2, including rational fixed cycles."
tags: []
sources: []
id: L9583
statement: "Let a binary word of length p and odd count k>=1 have a positive fixed cycle under the affine branches x/2 and (3x+1)/2. Put Q=2^p, A=3^k, D=Q-A, and let X and M be the minimum and maximum of all its phases. Then D>0, M<Q, X<2^k and 2X<3^k. For k>=2, D>=(3/2)^k. For every k>=1, D>A/(540 k^14), and consequently M<540 k^14 2^(p-k). Labels may be rational. The effective infinite-range estimates consume L328 with its published-source qualification."
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# L9583: size bounds for positive unit word cycles

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9583_positive_unit_word_size_bounds/_proof|_proof]]: Word numerator bounds, effective power separation, and product closure give the complete size estimates.

[[theory/models_computation/L9583_positive_unit_word_size_bounds/evidence/_index|evidence/]]: Exact finite comparisons and integer tail bases for the qualified positive unit word size bounds.

***

**Standing.** Author-recorded proof, with exact finite checks. This is
neither an independent verification nor a cycle-exclusion theorem.
The [[theory/g1_tower/L328_rhin87_effective_measure/_index|effective measure L328]]
is used only as the inequality
|log_2(3)-p/k|>1/(360 k^(143/10)). Its derivation consumes Rhin's
published Proposition; its recorded tier does not certify Rhin's proof.
That source qualification remains a premise here.

The [proof](_proof.md) separates the finite integer comparisons from
the analytic tail. Its bounds apply to positive rational fixed cycles;
ordinary integrality enters the
[[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_index|single-seam exclusion]],
not the size estimate itself. At positive offset s, scaling gives M<sQ,
which does not imply M<Q for an ordinary integer source.

## Verification

Read the proof, including both monotonicity arguments, and run:

    uv run --no-sync python wiki/theory/models_computation/L9583_positive_unit_word_size_bounds/evidence/main.py

The program checks the complete finite ranges and the integer bases for
the infinite tails. It does not prove the imported effective measure.

## Roadmap

- [x] Complete label and minimum estimates, with rational scope explicit.
- [x] Exact finite ranges and tail bases retained as executable evidence.
- [ ] Independent examination if a later argument needs greater assurance.
