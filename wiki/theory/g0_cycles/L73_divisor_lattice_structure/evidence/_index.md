---
name: theory/g0_cycles/L73_divisor_lattice_structure/evidence
desc: |
  Machine evidence for L73: all six parts re-checked at every prime of
  every |D| on the grid n <= 40, k <= 25 (complete factorizations,
  exact arithmetic), with a fundamental-domain point count certifying
  the lattice index wherever ord_p(2) * ord_p(3) <= 2 * 10^5.
tags: []
sources: []
created: 2026-07-23T16:32:49Z
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L73_divisor_lattice_structure/evidence

[[theory/g0_cycles/L73_divisor_lattice_structure/_index|..]]

[[theory/g0_cycles/L73_divisor_lattice_structure/evidence/main.py|main.py]]: ...

***

Deterministic exact-integer checks of all six parts of L73 across every prime factor of |D| on 1 <= n <= 40, 1 <= k <= 25, with fundamental-domain point counts wherever ord_p(2) * ord_p(3) <= 2 * 10^5. From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L73_divisor_lattice_structure/evidence/main.py` (under a second; or `--quick`); exit 0 = green.
