---
name: research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence
desc: |
  Exact integer row adapters and a reproducible 8437-case synthetic check;
  no source theorem, published census or Collatz bridge is verified.
tags: []
sources: []
created: 2026-09-15T01:40:56Z
updated: 2026-09-15T01:40:56Z
---

# research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/_index|..]]

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence/main.py|main.py]]: ...

***

[main.py](main.py) implements the exact integer row adapters described on the
[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/_index|parent
page]]: it admits individual finite rows to the literal domains of de Weger's
six-prime inequality and ordered-prime signed equation, with reversible value
and exponent representations and named hypothesis failures. Its default run
checks the fixed synthetic cases by two separately implemented arithmetic
routes; `--admit` reads one JSON row from standard input, and `admit(row)` is
the Python entry point. It needs Python 3.10 or later and the standard library
only, writes no files, and verifies no source theorem, published census or
Collatz bridge.
