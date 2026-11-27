---
name: theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence
desc: |
  Exact signed-product, cyclic-arc, accepted-loop, prime-signature and rank-two evidence on declared finite domains.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:45:39Z
---

# theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence

[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_index|..]]

[[theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

The driver uses the repository Python environment and SymPy. The complete
default run ordinarily takes only a few seconds. It recreates every finite
result under ignored output/. No saved output, scratch file or external
service is an input. A module may read a result generated earlier in the
same run; the entry point always rebuilds these dependencies in order.
Checks fail explicitly, including under Python optimization.

## Checked mathematics and limits

The entry point recomputes every literal source and sign/multiplier
control; the full declared weight-one coefficient boxes; coprime-length
cyclic arc selectors; every accepted edge and simple loop in the stated
finite path graphs; the forward-chord search; exact valuation ranks and
the character separating new coordinates from the source group; the
compressed defect equations and height failures; every control row
permutation; the exact prime-signature reconstruction and pair-rank
budgets; coefficient-line tests; affine state ranks and the complete
two-row unit-$3$ word calculation; and all $94$ specified affine block
substitutions. Every literal output equation and claimed support
containment is tested with exact integers or rational arithmetic.

The complete domains and numerical conclusions appear in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|the accompanying research analysis]].
The ten modules in util/ hold their exact inputs and methods. The main
entry point has no quick option that silently replaces one of these
domains with a smaller test. Loop and orbit guard limits raise errors
if reached; they never certify a truncated enumeration as complete.

The universal results are the written proofs of L7867 through L7872.
The finite tests do not prove a source-forced supplier, a global
classification of signed products, or independent verification.
No result in this entry point consumes an S-unit counting theorem or
the author-recorded Pell enumeration.
