---
name: g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/evidence
desc: |
  The DL-DOMAIN pricing check: certifies the prime/composite
  applicability seam at the listed rungs, verifies the (LOC)
  divisibility locus exhaustively over a stated box, and
  re-derives the ladder and off-ladder index censuses with graded
  primality labels. Exit 0 = green.
tags: []
sources: []
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/evidence

[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/evidence/main.py|main.py]]:
The applicability-seam and census check: parses the rung list from
L419's live evidence, certifies factorizations of the source rungs
by exhaustive trial division and prose-rung compositeness by checked
proper divisors, walks ord_D(2) for exact indices, verifies (LOC)
over the stated (A, K) box, and censuses prime-conductor indices on
and off the mediant ladder. Stdlib-only; deterministic; runtime a
few seconds.

***

Primality labelling is graded: a Miller-Rabin composite verdict is a
certificate at any size, a prime verdict only below the proved
Sorenson-Webster bound, and indices print NOT COMPUTED past the
order-walk cap rather than being guessed. The leg prices the domain
horn; it discharges no bridge obligation.
