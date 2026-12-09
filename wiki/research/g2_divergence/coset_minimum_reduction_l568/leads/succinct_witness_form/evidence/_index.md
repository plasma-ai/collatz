---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence
desc: |
  Exact obstruction-confirming probe for the succinct-witness
  costume at D = 5, 13, 7153: no-walk/walk agreement at every
  offset and cyclic window, witness-count correctness, run-closer
  census correctness, and refutation of the proposed equality
  between those two distinct counts.  Exit 0 confirms every check.
tags: []
sources: []
created: 2026-07-30T03:48:00Z
updated: 2026-12-09T06:13:26Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence/main.py` for the full battery or `uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/succinct_witness_form/evidence/main.py --quick` to omit
only the quadratic all-window enumeration.  Pass `--output-dir PATH` to keep a
verification rerun separate; the default is `output/` beside the driver.
Expected full runtime is below ten seconds.  The script uses only Python's
standard library and exact integers.

Exit 0 confirms every positive identity and the declared N3 obstruction.  It
does not test an asymptotic lower bound, recognize L568's unpinned
wall-relevant family, or decide the global emptiness fragment.
