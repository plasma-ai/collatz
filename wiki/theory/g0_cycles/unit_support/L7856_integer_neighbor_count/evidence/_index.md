---
name: theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence
desc: |
  Exact integer counts, source-only product lattices, literal completions, template exceptions and final bounded-arity closure checks.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence

[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|..]]

[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/main.py
```

The default run recomputes every retained finite domain, including the final full closure scans. It uses exact integers, rational numbers, polynomial arithmetic and valuation matrices. All checks remain active under `python -O`. Typical runtime is under a minute; there is no fast mode that silently omits a stated domain.

Mathematical inputs are explicit in the retained helpers. The literal control fixture is reused from `L7850_integral_completion/evidence/util/fixtures.py`; its own construction checks the equations. No scratch files or cached success output are read. Disposable certificates are written under ignored `output/` and are reproducible from a fresh checkout.

| Helper | Exact scope |
| --- | --- |
| `completion_tests.py` | Binary completions, source support, monotone fixed-point counterexample, actual ordinary paths and controls. |
| `pell_count.py` | Complete neighbor enumerations with finite Pell-index certificates; 7170 challenges to the least-unit lemma. |
| `ternary_tests.py` | Signed triples, dyadic eligibility, the contiguous ordinary witness and complete bounded domains. |
| `literal_closure.py` | Exhaustive eligible triple closure on defined sources, without rejected candidates in any reported fixed point. |
| `product_lattice.py` | Complete source-only integer-exponent ratio-group intersections and the primitive-gap counterexample. |
| `cyclic_transport.py` | Offset-47 conductor, complete rational division-saturation test, and all cyclic triple shifts on the controls. |
| `template_tests.py` | Entire seven-row word-class exception family, its ineligible pairs, and 372 polynomial challenge cases. |
| `quintic_tests.py` | Five-factor escapes beyond triple closures on ordinary sources. |
| `closure_repairs.py` | Complete triple/five-factor closures, fresh final scans and the seven-factor test. |

The finite facts in [[theory/g0_cycles/unit_support/L7861_finite_signed_product_comparisons/_index|L7861]] are checked by this entry point. The universal author proofs in [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]], [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]], [[theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_index|L7858]], [[theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction/_index|L7859]] and [[theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport/_index|L7860]] remain mathematical proofs with finite challenge tests, not theorems inferred from those tests. No independent verification tier, general algebraic S-unit bound, or cycle-forced growth statement is claimed.
