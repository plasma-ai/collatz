---
name: theory/models_computation/L10899_quadratic_binary_recurrence_rigidity
title: "Quadratic binary recurrence rigidity"
desc: "The symmetric-square representation forces a sufficiently long binary recurrence prefix to extend as a binary eventually periodic sequence."
tags: []
sources: []
id: L10899
statement: |
  Let a binary prefix of length B satisfy a rational forward linear
  recurrence of order h>=1 with nonzero leading coefficient. If B>=h(h+3)/2,
  its unique rational forward extension from its first h values is binary
  at every index and eventually periodic. Its minimum primitive annihilator
  is a monomial times a squarefree product of cyclotomic polynomials,
  of degree at most h.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# Quadratic binary recurrence rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_proof|_proof]]: The symmetric-square representation forces a sufficiently long binary recurrence prefix to extend as a binary eventually periodic sequence.

***

**Statement.** Let a binary prefix of length B satisfy a rational forward linear recurrence of order h>=1 with nonzero leading coefficient. If B>=h(h+3)/2, its unique rational forward extension from its first h values is binary at every index and eventually periodic. Its minimum primitive annihilator is a monomial times a squarefree product of cyclotomic polynomials, of degree at most h.

The [proof](_proof.md) is algebraic and supplies [[theory/models_computation/L10898_uniform_cyclotomic_filter_price/_index|a cyclotomic filter]] under the stated quadratic length condition. [[theory/models_computation/L10897_linear_squarefree_rigidity/_index|The linear-threshold refutation]] does not contradict it.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|A research page reports rational followers of the two-block maps built from binary words with a short recurrence; they respect the quadratic length of this claim and refute a linear form for rationals]].
A second reader judged those reports and repaired them; the page has
the repaired statements.

**Verification.** Author-recorded, tier 0; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

The stated quadratic-length binary recurrence rigidity theorem is closed at author standing (tier 0; no independent review or Lean formalization). Closing the gap between quadratic length and linear-threshold filter separation in [[theory/models_computation/L10900_fourfold_binary_filter_separation/_index|L10900]] remains open.
