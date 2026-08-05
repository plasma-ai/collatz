---
name: g2_divergence/L568_coset_minimum_reduction/evidence
desc: |
  Machine evidence for L568's identity clauses: the zero-run
  law, the z_max formula, the run census, twin negation, the
  sign-split criterion, and the sieve property verified over
  randomized conductors and the first ladder rungs. The
  nine-rung minima table and all windowed constants stay at
  recorded standing. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T12:22:14Z
updated: 2026-08-05T01:37:13Z
---

# g2_divergence/L568_coset_minimum_reduction/evidence

[[g2_divergence/L568_coset_minimum_reduction/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/evidence/main.py|main.py]]: The
identity-clause verifier: the digit recurrence's zero-run law (run length = v_2
of the opening state), the z_max formula against the coset minimum, the census
bijection with the run-closing odd elements, the twin/negation digit-stream
identity with the split criterion, and the sieve property -- over 300
(quick) / 1500 (full) randomized conductors and the S-unit ladder rungs D = 5,
13, 7153 (+ 5077565 full). Exact integer arithmetic in every verdict;
deterministic (seeded).

[[g2_divergence/L568_coset_minimum_reduction/evidence/verify/_index|verify/]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/_index|windowed_table_independent/]]: ...

***

This leg certifies exactly the elementary identity layer. Source
registry id L404 now exists separately as the tier-0 filing L545,
which this script does not re-prove or enlarge. The remaining composed
clauses -- the residual-geometry reduction, the transport law, the
nine-rung minima, and every windowed constant -- stay at recorded standing; their owed
verifications are the claim's doors, and this leg is NOT a
substitute for the windowed-table pass.

The elementary identity layer this leg certifies additionally carries two
independent re-derivations, recorded as author-side verification notes on the
claim page (tier unchanged): the pool2 steward's structurally disjoint
exact-arithmetic harness (committed with its report under the claim's
`evidence/verify/`), and a second author-side
re-derivation whose independent harness reproduced the same sweep totals
exactly and added the exactness identity S*D = b*(2^P - 1) and the
z_max >= 1 rider.
