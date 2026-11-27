---
name: theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence
desc: |
  Exact junction boxes, literal factor laws and rational cone certificates, with conditional support-universe completeness.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence

[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_index|..]]

[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence/main.py

Allow several minutes for the complete mixed-Pell and conditional-cone run. The declared
dependencies are gmpy2, SymPy, NumPy and SciPy, provided by the repository
environment; no separate installation or network input is used.

The full default run reconstructs the exact mixed-junction box through 1001,
both double-junction domains, planted inverse checks, formal sign tests and
literal Chebyshev identities. It also reconstructs the ten declared
product/deflation closures, checks integer generator-lattice membership and
all rational primal/dual or separating certificates, and checks the exact
shared-prime eight-row set. Output is regenerated under `evidence/output/`;
no cached output is read. Guards remain active under Python optimization.
The search is finite and does not exclude a cyclic realization at larger
indices. Support-list completeness is conditional on L7856 section 3.

**Owner and scope.** [[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_index|L7890 states the sign and junction theorem]].
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|The research analysis states every finite domain and cone interpretation]].
The specific primitive-prime overlap witness is independently rebuilt by the
L7892 shared entry point, whose literal factor checks also verify its bases.
No independent review or verification tier is conferred by these author checks.
