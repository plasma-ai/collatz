---
name: theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence
desc: |
  Exact chronological root-removal checks over 768 mixed-word rows,
  including odd content, weighted cost, coefficient height, contact,
  and a failing extra-factor-of-three mutation.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:58:03Z
---

# theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence

[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|..]]

[[theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/main.py
```

Default and `--quick` have identical bounded coverage and normally
finish within a few seconds. The runtime closure is `main.py`,
`tools.Checker`, `tools.evidence_parser` and the Python standard
library. Inputs are reconstructed from the formulas in the driver.
All mathematics uses exact integers and Fraction arithmetic, with
no parallel jobs or external inputs. Failed checks exit nonzero
under ordinary and optimized Python.

The driver checks 768 rows constructed from every seven-letter
binary prefix followed by five ones, the first two rational kernel
basis vectors, and root multiplicities one through three. Each
padded row is made primitive in its chronological weights before
the claimed power of three is removed. It checks reconstruction,
contact, the weighted inequality and coefficient height. The maximally
cancelled row is also checked against literal inverse transports with
endpoints 1, 2 and 5/7, including the exact error, 2-adic precision
and height of the same integer. The driver runs 2307 checks. An all-one
row rejects removing one additional factor of three. Exact integer
comparisons check the strict exponent bounds in the proof.

These are finite checks of the algebra, not a finite verification of
the limiting-growth theorem, a cutoff estimate, or literal escape.
