---
name: theory/g0_cycles/L2054_constant_height_rational_size_obstruction/evidence
desc: "Executable exact author evidence for L2054."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2054_constant_height_rational_size_obstruction/evidence

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_index|..]]

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/evidence/main.py|main.py]]: ...

***

The fixed witness has H=21,n=36,k=776043561,t=27937568196,
a=44279997952,g=43,p=1; the entry point pins all seven values.
The shared `L2053_balanced_block_source_exclusion/evidence/util/balanced.py`
uses exact rational series with a proved tail, interval-certified floors,
and modular exponentiation. It checks lower bounds >32 and >10^17 and
the independent nonintegrality comparison. No word-sized array, enormous
power 2^a or enumeration is used; memory and runtime are small (seconds).
The source phases are covered symbolically by the floor-discrepancy proof.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2054_constant_height_rational_size_obstruction/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
