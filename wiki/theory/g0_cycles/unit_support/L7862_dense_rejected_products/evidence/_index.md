---
name: theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence
desc: |
  Re-runnable exact witnesses and explicitly bounded comparisons for signed products, gcd contraction and offset homogenization.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:51Z
---

# theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence

[[theory/g0_cycles/unit_support/L7862_dense_rejected_products/_index|..]]

[[theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

The driver uses the repository Python environment and SymPy. It normally
finishes within a minute. It recomputes every stated finite domain and
writes disposable JSON only under this directory's ignored output/.
No cached JSON, private file or external service is an input. Failed
obligations raise exceptions or fail the shared Checker, including
under Python optimization.

## Checked mathematics

The modules check the exact ordinary source equations and required
sign/multiplier controls; conductor residue groups; all weight-one
vectors in the declared finite boxes; the complete rational twist
interval for each specified base and position; multiplier-seed products;
the dense rejected affine-lattice witnesses; the five-row balanced
noncycle; the missing-successor valuation character; supported and
escaping continuations; common denominators of homogenized words; and
both signs of the period-insertion identity.

The exact finite domains and results are specified in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation analysis]].
The closed-source orbit search and primitive-word search are separate
bounded diagnostics. The latter checks 1173488 candidate words before
rotation and primitivity filters. Neither search classifies cycles
outside its explicit domain.

Complete small-support and group-intersection calculations consume
[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856's
author-recorded Pell reduction]], loaded by a repository-relative path
without modifying its implementation. Those conclusions are conditional
on that premise. The dense congruence theorem, explicit contraction
counterexamples, character obstruction and denominator identities do
not depend on it.

The universal proofs are in L7862 through L7866. Finite executions
neither prove a cycle-specific supplier nor confer independent review.
