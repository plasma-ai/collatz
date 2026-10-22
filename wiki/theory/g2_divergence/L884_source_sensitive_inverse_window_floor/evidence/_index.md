---
name: theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence
desc: |
  Exact source quotient, signed physical transport, fixed-cell anchor and
  bilateral cover controls, including one large arithmetic certificate.
  The proof, not these finite controls, establishes the uniform theorem.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|..]]

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L884_source_sensitive_inverse_window_floor/evidence/main.py`
from the repository root. The entry point executes the maintained
functions and exact inputs in the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|source-window evidence]],
whose page states the domains, negative controls and limitations. All
dependencies resolve by in-tree paths. No cached verdict is read and
no file is written.

The original 64/76 signed collision test runs first. Full mode then
checks the 79 unimodular transport pairs with A_i<=12, the binary-cell
grid with A_i<=8, the independent and dependent valuation cases,
the finite growth controls, and the retained K=21372011 certificate.
Quick mode reduces the two grids to A_i<=8 and A_i<=5 and omits
the large certificate. It keeps the signs, shifts, negative indices,
physical relocation mutations and first-rung cover checks.

Typical full runtime is under a minute; the large leg is exact integer
certificate arithmetic, not a scan of its window. The cell constructor
uses no target inverse or digits; separate modular arithmetic checks
its outputs. The source theorem, irrationality measure and asymptotic
proof are not verified by finite agreement. Execution confers no tier.
