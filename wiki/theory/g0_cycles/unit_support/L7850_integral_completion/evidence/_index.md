---
name: theory/g0_cycles/unit_support/L7850_integral_completion/evidence
desc: |
  Exact control rows, completion certificates, mixed-unit searches, Pell witnesses and necessary norm tests.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:01:49Z
---

# theory/g0_cycles/unit_support/L7850_integral_completion/evidence

[[theory/g0_cycles/unit_support/L7850_integral_completion/_index|..]]

[[theory/g0_cycles/unit_support/L7850_integral_completion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7850_integral_completion/evidence/main.py
```

The default run checks every retained finite domain. It takes about fifteen
seconds on the measured host; slower machines may take longer. Arithmetic is
integer or rational throughout, using SymPy for exact factorization, matrices
and a Pell solver. The Pell index-five witness also has a short independent
arithmetic certificate in L7855's proof. The checker uses the shared `Checker`
and explicit failure exceptions; all obligations remain active under `python -O`.

`assets/` contains exact mathematical data generated from the displayed input
equations and finite domains, not cached success transcripts. `main.py`
recomputes all seven data sets and compares the exact results. It separately
verifies completion ancestry and exhaustively checks every pair in every claimed
fixed set. It also computes the cycles of each completed set's marked literal
edge graph, preserving the control cycles and finding only the self-cycle at
one in the two ordinary path-based comparison sets. No output file is required
or written by the checker.

| Data file | Mathematical coverage |
| --- | --- |
| `completion.json` | All control closures, their supports and parent derivations; all 108 ordinary-path parameters; the thirteen-pair balanced witness; rational completions; cubic polynomial identity and Hesse products. |
| `mixed_units.json` | Exact exponent labels in the two-edge boxes, rational dependent circuit, 39366-element four-edge ratio box and nested 78246-element factor-union test. |
| `rank_pell_helix.json` | Exact valuation ranks and modular directions; ordinary index-five Pell witness and control inflations; odd inputs below 2000; phase/winding chord domain; primitive-word census. |
| `single_field.json` | Seven single-field exponent boxes of radius six, 1014 elements each, with eight solutions apiece. |
| `norm_generators.json` | Full-norm conjugate multiplicities and necessary tame congruences for displayed edge ratios. |
| `norm_products.json` | Literal and ordered residue characters, explicitly marked support primes, and the twelve ordinary mod-five potential witnesses. |
| `pell_matching.json` | Every original/inflated rematching choice on the integer controls, literal rows, support inclusions and formal sign assignments. |

Fixture names are mathematical abbreviations: R47 is the rational unit word
$(1,1,1,4)$; Q47 is its offset-$47$ integer clearing; T1 is the ordinary
fixed odd state; M5 and M17 are the $3x-1$ cycles through those states;
F13,F17,F1 are the $5x+1$ cycles through those states. The code constructs
and retains their literal adjacent equations. The two additional ordinary
sources are the path from $7$ and the selected product-balanced edges of
the path from $65$.

These experiments support the operation in L7850, the finite clauses of L7854
and the scope tests in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|the open generation sketch]].
The universal proofs of the other claims are written in their proof pages;
finite tests do not replace them. No test proves a source-forced growth law,
the proposed external counting theorem, a fundamental unit basis, the full
exceptional-unit set, or sufficient norm membership.
